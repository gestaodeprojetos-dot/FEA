#!/usr/bin/env python3
"""Trava de envio do agente (hook PreToolUse do Claude Code).

Roda antes de toda mensagem do WhatsApp (enviar_texto, responder_mensagem,
editar_mensagem, enviar_midia). Se a mensagem quebra uma regra mecânica do
CLAUDE.md, o envio é bloqueado e o motivo volta para o agente corrigir.

Liberação pontual (ok da gestão, aviso geral sem @, urgência fora do horário):
    python3 trava_envio.py liberar <destino> "<motivo, ex.: ok 2314>" [minutos]
grava em .ok-envio (fora do git) e vale só para aquele destino, por 10 min.

Configuração (números, grupos): trava-config.json.
"""
import json
import os
import re
import sys
import time
from datetime import datetime, timedelta, timezone

BASE = os.path.dirname(os.path.abspath(__file__))
CONFIG = os.path.join(BASE, "trava-config.json")
OK_FILE = os.path.join(BASE, ".ok-envio")
LOG_FILE = os.path.join(BASE, ".trava-log.jsonl")
BRT = timezone(timedelta(hours=-3))

URL_RE = re.compile(r"https?://\S+")


def carregar_config():
    with open(CONFIG, encoding="utf-8") as f:
        return json.load(f)


def so_digitos(s):
    return re.sub(r"\D", "", s or "")


def liberado(destino):
    """True se há liberação válida em .ok-envio para este destino."""
    if not os.path.exists(OK_FILE):
        return None
    agora = time.time()
    with open(OK_FILE, encoding="utf-8") as f:
        for linha in f:
            partes = linha.rstrip("\n").split("|", 2)
            if len(partes) < 2:
                continue
            dest, expira = partes[0], partes[1]
            try:
                if dest == destino and float(expira) >= agora:
                    return partes[2] if len(partes) > 2 else "liberado"
            except ValueError:
                continue
    return None


def checar(tool, inp, cfg):
    erros = []
    texto = inp.get("texto") or inp.get("legenda") or ""
    destino = inp.get("destino", "")
    mencionar = [so_digitos(m) for m in (inp.get("mencionar") or [])]
    todos = bool(inp.get("mencionar_todos"))
    sem_url = URL_RE.sub("", texto)

    # 1. Escrita (vale para qualquer destino, inclusive edição)
    for palavra, troca in cfg.get("palavras_proibidas", {}).items():
        if re.search(rf"(?<![\wÀ-ÿ]){re.escape(palavra)}(?![\wÀ-ÿ])", sem_url, re.IGNORECASE):
            erros.append(f'Tem "{palavra}": use "{troca}".')
    if "—" in texto or "–" in texto:
        erros.append("Tem travessão (— ou –): use vírgula, ponto, dois pontos ou parênteses.")
    if "  " in sem_url:
        erros.append("Tem dois espaços seguidos.")

    if tool.endswith("editar_mensagem") or not destino:
        return erros

    eh_grupo = destino.endswith("@g.us")
    num = so_digitos(destino) if not eh_grupo else ""
    gestao = destino == cfg["grupo_gestao"]
    restritos = set(cfg["restritos"])
    recebido = len(texto) <= 220 and "recebid" in texto.lower()

    # 2. Pessoas que não recebem certos links (ex.: cliente não recebe link interno)
    for numero, dominios in cfg.get("links_proibidos_por_pessoa", {}).items():
        if num == numero and any(d in texto.lower() for d in dominios):
            erros.append(f"Mensagem para {numero} com link que essa pessoa não recebe ({', '.join(dominios)}).")

    # 3. Privado só para quem está na lista liberada
    if not eh_grupo and num not in cfg["privados_liberados"]:
        if not liberado(destino):
            erros.append(
                f"Privado para {num}, que não está na lista de privados liberados "
                "(trava-config.json). Número desconhecido não é com o agente."
            )

    # 4. Grupos em que o agente não escreve
    if eh_grupo and destino in cfg["grupos_so_leitura"] and not liberado(destino):
        erros.append(f"Grupo {cfg['grupos_so_leitura'][destino]} é só leitura para o agente.")

    # 5. Pessoas restritas: só o "recebido" sai sem ok da gestão
    fala_com_restrita = (num in restritos) or (eh_grupo and restritos.intersection(mencionar))
    if fala_com_restrita and not recebido and not gestao and not liberado(destino):
        erros.append(
            "Mensagem para pessoa restrita sem ok da gestão. Só o recebido sai direto; "
            'o resto precisa do "ok N" da gestão. Com o ok, rode: '
            f'python3 trava_envio.py liberar {destino} "ok N"'
        )

    # 6. Mensagem em grupo do time sai com o @ de alguém
    if eh_grupo and not gestao and destino not in cfg["grupos_sem_exigir_mencao"]:
        if not mencionar and not todos and not liberado(destino):
            erros.append(
                "Mensagem em grupo sem marcar ninguém (mencionar vazio). Toda mensagem a alguém "
                "sai com o @. Se for aviso geral sem destinatário, libere com: "
                f'python3 trava_envio.py liberar {destino} "aviso geral"'
            )

    # 7. Fora do horário: só o que é exceção
    hora = datetime.now(BRT).hour
    ini, fim = cfg.get("horario_silencio", [22, 8])
    if (hora >= ini or hora < fim) and not gestao:
        if num not in cfg["liberados_madrugada"] and not liberado(destino):
            erros.append(
                f"Entre {ini}h e {fim}h só sai mensagem ao time se for urgente. Se for, libere com: "
                f'python3 trava_envio.py liberar {destino} "urgente: motivo"'
            )
    return erros


def registrar(tool, inp, erros):
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(json.dumps({
                "quando": datetime.now(BRT).isoformat(timespec="seconds"),
                "ferramenta": tool,
                "destino": inp.get("destino"),
                "erros": erros,
                "inicio_texto": (inp.get("texto") or inp.get("legenda") or "")[:80],
            }, ensure_ascii=False) + "\n")
    except OSError:
        pass


def cmd_liberar(args):
    if len(args) < 2:
        print('uso: trava_envio.py liberar <destino> "<motivo>" [minutos]')
        sys.exit(1)
    destino, motivo = args[0], args[1]
    minutos = float(args[2]) if len(args) > 2 else 10
    with open(OK_FILE, "a", encoding="utf-8") as f:
        f.write(f"{destino}|{time.time() + minutos * 60:.0f}|{motivo}\n")
    print(f"Liberado {destino} por {minutos:.0f} min ({motivo}).")


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "liberar":
        cmd_liberar(sys.argv[2:])
        return
    try:
        dados = json.load(sys.stdin)
    except json.JSONDecodeError:
        return
    tool = dados.get("tool_name", "")
    inp = dados.get("tool_input") or {}
    try:
        cfg = carregar_config()
    except (OSError, json.JSONDecodeError) as e:
        print(f"Trava sem config ({e}); envio segue sem checagem.", file=sys.stderr)
        return
    erros = checar(tool, inp, cfg)
    if not erros:
        return
    registrar(tool, inp, erros)
    motivo = "🛑 Trava bloqueou o envio:\n- " + "\n- ".join(erros) + \
        "\nCorrija e envie de novo. Erro repetido entra em memoria/erros.md."
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": motivo,
        }
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()

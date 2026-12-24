#!/usr/bin/env python3
"""FEA · Trava de envio da Íris (hook PreToolUse do Claude Code).

Roda antes de toda mensagem do WhatsApp FEA (enviar_texto, responder_mensagem,
editar_mensagem, enviar_midia). Se a mensagem quebra uma regra mecânica do
CLAUDE.md, o envio é bloqueado e o motivo volta para a Íris corrigir.

Liberação pontual (ok da gestão, aviso geral sem @, urgência de madrugada):
    python3 fea_trava_envio.py liberar <destino> "<motivo, ex.: ok 2314>" [minutos]
grava em .ok-envio (fora do git) e vale só para aquele destino, por 10 min.

Configuração (números, grupos): FEA-trava-config.json.
"""
import json
import os
import re
import sys
import time
from datetime import datetime, timedelta, timezone

BASE = os.path.dirname(os.path.abspath(__file__))
CONFIG = os.path.join(BASE, "FEA-trava-config.json")
OK_FILE = os.path.join(BASE, ".ok-envio")
LOG_FILE = os.path.join(BASE, ".trava-log.jsonl")
BRT = timezone(timedelta(hours=-3))

URL_RE = re.compile(r"https?://\S+")
PRA_RE = re.compile(r"(?<![\wÀ-ÿ])pra(?![\wÀ-ÿ])", re.IGNORECASE)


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
    sem_url = URL_RE.sub("URL", texto)

    # 1. Escrita FEA (vale para qualquer destino, inclusive edição)
    if PRA_RE.search(sem_url):
        erros.append('Tem "pra": a regra FEA é sempre "para" por extenso.')
    if "—" in texto or "–" in texto:
        erros.append("Tem travessão (— ou –): use vírgula, ponto, dois pontos ou parênteses.")
    if "  " in sem_url:
        erros.append("Tem dois espaços seguidos.")

    if tool.endswith("editar_mensagem") or not destino:
        return erros

    eh_grupo = destino.endswith("@g.us")
    num = so_digitos(destino) if not eh_grupo else ""
    gestao = destino == cfg["gestao_fea"]
    restritos = set(cfg["restritos_grazi_carol"])
    recebido = len(texto) <= 220 and "recebid" in texto.lower()

    # 2. Luca nunca recebe link do ClickUp
    if num in cfg["luca"] and "clickup.com" in texto.lower():
        erros.append("Mensagem ao Luca com link do ClickUp: para ele, só link de doc ou página.")

    # 3. Privado só para quem está na lista liberada
    if not eh_grupo and num not in cfg["privados_liberados"]:
        if not liberado(destino):
            erros.append(
                f"Privado para {num}, que não está na lista de privados liberados "
                "(FEA-trava-config.json). Aluno, lead ou número desconhecido não é com a Íris."
            )

    # 4. Grupos em que a Íris não escreve
    if eh_grupo and destino in cfg["grupos_so_leitura"] and not liberado(destino):
        erros.append(f"Grupo {cfg['grupos_so_leitura'][destino]} é só leitura para a Íris.")

    # 5. Grazi e Carol: só o recebido sai sem ok da gestão
    fala_com_restrita = (num in restritos) or (eh_grupo and restritos.intersection(mencionar))
    if fala_com_restrita and not recebido and not gestao and not liberado(destino):
        erros.append(
            "Mensagem para a Grazi ou a Carol sem ok da gestão. Só o recebido sai direto; "
            'o resto precisa do "ok N" da Keila ou da Gabi. Com o ok, rode: '
            f'python3 fea_trava_envio.py liberar {destino} "ok N"'
        )

    # 5b. Número no mencionar precisa estar confirmado em FEA-pessoas-e-numeros.md (erros 81 e 84)
    try:
        with open(os.path.join(BASE, "FEA-memoria", "FEA-pessoas-e-numeros.md"), encoding="utf-8") as f:
            pessoas_txt = f.read()
    except OSError:
        pessoas_txt = ""
    if pessoas_txt:
        for m in mencionar:
            if m and m not in pessoas_txt:
                erros.append(
                    f"Número {m} no mencionar não está em FEA-memoria/FEA-pessoas-e-numeros.md. "
                    "Confirme no info_grupo + detalhes_contato e registre antes de marcar (número só confirmado)."
                )

    # 6. Mensagem em grupo do time sai com o @ de alguém
    if eh_grupo and not gestao and destino not in cfg["grupos_sem_exigir_mencao"]:
        if not mencionar and not todos and not liberado(destino):
            erros.append(
                "Mensagem em grupo sem marcar ninguém (mencionar vazio). Toda mensagem a alguém "
                "sai com o @. Se for aviso geral sem destinatário, libere com: "
                f'python3 fea_trava_envio.py liberar {destino} "aviso geral"'
            )

    # 7. Madrugada (22h às 8h, Brasília): só o que é exceção
    hora = datetime.now(BRT).hour
    if (hora >= 22 or hora < 8) and not gestao:
        if num not in cfg["liberados_madrugada"] and not liberado(destino):
            erros.append(
                "Entre 22h e 8h só sai mensagem ao time se for urgente. Se for, libere com: "
                f'python3 fea_trava_envio.py liberar {destino} "urgente: motivo"'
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
        print('uso: fea_trava_envio.py liberar <destino> "<motivo>" [minutos]')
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
        print(f"Trava FEA sem config ({e}); envio segue sem checagem.", file=sys.stderr)
        return
    erros = checar(tool, inp, cfg)
    if not erros:
        return
    registrar(tool, inp, erros)
    motivo = "🛑 Trava FEA bloqueou o envio:\n- " + "\n- ".join(erros) + \
        "\nCorrija e envie de novo. Erro repetido entra em FEA-memoria/FEA-erros.md."
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": motivo,
        }
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()

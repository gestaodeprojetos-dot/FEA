#!/usr/bin/env python3
"""FEA · Checklist de início de captação.

Cria no ClickUp a tarefa "Checklist de início de captação · <evento>" com as
18 etapas padrão (checklist), na lista indicada.

Uso:
  python3 fea_checklist_captacao.py <list_id> "<nome do evento>" <inicio AAAA-MM-DD> <vencimento AAAA-MM-DD>

O token do ClickUp é injetado pelo proxy (Authorization: x).
Report diário: fea_checklist_report.py (lê todas as tarefas com a tag
checklist-captacao e monta a mensagem para o Gestão FEA).
"""
import json
import sys
import urllib.request
from datetime import datetime, timedelta, timezone

API = "https://api.clickup.com/api/v2"
TAG = "checklist-captacao"

ETAPAS = [
    "1. Briefing preenchido (planejamento anual + evento anterior; o que faltar como [A CONFIRMAR]) · Íris",
    "2. Doc de captação para a Automação (grupo, capa, descrição, boas-vindas, listboss, número da FEA no grupo) · Íris",
    "3. Drive na estrutura padrão do evento · Íris",
    "4. Brutos do evento anterior copiados (artes, vídeos, depoimentos, logo) · Íris",
    "5. ClickUp: backlog, sprints e mães com datas calculadas a partir do evento · Gabi + Íris",
    "6. Planilha de Links úteis do evento · Íris",
    "7. Bloco do evento na planilha Criativos para Tráfego · Íris",
    "8. Criativos estáticos com troca de data a partir do evento anterior · Íris",
    "9. Criativos estáticos novos · Leo",
    "10. Criativos em vídeo: edição e corte · Gabriela",
    "11. Copys de captação (página, e-mail, API, WhatsApp, criativos) · Adri e Matheus",
    "12. Página de captura e página do Zoom · Claude Design ou André",
    "13. Sala do Zoom criada · Íris",
    "14. UTMs · Saar",
    "15. VK e GTM nas páginas · André",
    "16. Pacote Enviar ao Luca (antes da captação) · Íris",
    "17. Teste do caminho do lead (só com tudo pronto) · Gabi",
    "18. Tarefa para desabilitar os fluxos da aula depois do evento · Automação",
]


def req(method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(
        API + path,
        data=data,
        method=method,
        headers={"Authorization": "x", "Content-Type": "application/json"},
    )
    return json.load(urllib.request.urlopen(r))


def ms(date_str, hour):
    # horário de Brasília (UTC-3)
    d = datetime.strptime(date_str, "%Y-%m-%d").replace(hour=hour, tzinfo=timezone(timedelta(hours=-3)))
    return int(d.timestamp() * 1000)


def descricao(evento):
    return f"""> 🗓️ **{evento}**
> Checklist de início de captação

⠀

* * *

⠀

### 🎯 O que é

Todas as etapas do início de captação do evento, com responsável.

Cada etapa concluída é marcada aqui, com o link da entrega comentado na tarefa.

O andamento é reportado todo dia útil às 8h no grupo Gestão FEA.

⠀

* * *

⠀

### 📤 Como entregar

Quando finalizar a sua etapa, comentar aqui na tarefa com o link, marcando a Íris.
"""


def criar(list_id, evento, inicio, venc):
    t = req("POST", f"/list/{list_id}/task", {
        "name": f"Checklist de início de captação · {evento}",
        "markdown_content": descricao(evento),
        "start_date": ms(inicio, 8), "start_date_time": True,
        "due_date": ms(venc, 18), "due_date_time": True,
        "tags": [TAG],
        "status": "a fazer",
    })
    tid = t["id"]
    cl = req("POST", f"/task/{tid}/checklist", {"name": "✅ Etapas do início de captação"})["checklist"]
    for e in ETAPAS:
        req("POST", f"/checklist/{cl['id']}/checklist_item", {"name": e})
    return t


if __name__ == "__main__":
    if len(sys.argv) != 5:
        print(__doc__)
        sys.exit(1)
    t = criar(*sys.argv[1:])
    print(t["id"], t["url"])

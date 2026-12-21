#!/usr/bin/env python3
"""FEA · Report dos checklists de início de captação.

Lê no ClickUp todas as tarefas abertas com a tag checklist-captacao e imprime,
para cada evento, a mensagem pronta para o grupo Gestão FEA:
✅ etapas feitas (o nome do item traz o link da entrega depois de "→"),
⏳ etapas abertas, ❌ etapas travadas (nome do item começa com "❌").

Uso: python3 fea_checklist_report.py            (uma mensagem por evento, separadas por linha "=====")
O token do ClickUp é injetado pelo proxy (Authorization: x).
"""
import json
import re
import urllib.request
from datetime import datetime, timedelta, timezone

API = "https://api.clickup.com/api/v2"
TEAM = "9013080622"
TAG = "checklist-captacao"
BRT = timezone(timedelta(hours=-3))


def get(path):
    r = urllib.request.Request(API + path, headers={"Authorization": "x"})
    return json.load(urllib.request.urlopen(r))


def tarefas():
    out, page = [], 0
    while True:
        d = get(f"/team/{TEAM}/task?tags[]={TAG}&subtasks=true&page={page}")
        out += d["tasks"]
        if d.get("last_page", True) or not d["tasks"]:
            return out
        page += 1


def mensagem(t):
    evento = t["name"].split("·", 1)[-1].strip()
    itens = []
    for c in get(f"/task/{t['id']}")["checklists"]:
        itens += sorted(c["items"], key=lambda i: int((re.search(r"(\d+)\.", i["name"]) or [0, 999])[1]))
    feitos = [i["name"] for i in itens if i["resolved"]]
    travados = [i["name"] for i in itens if not i["resolved"] and i["name"].startswith("❌")]
    abertos = [i["name"] for i in itens if not i["resolved"] and not i["name"].startswith("❌")]
    prazo = ""
    if t.get("due_date"):
        due = datetime.fromtimestamp(int(t["due_date"]) / 1000, BRT)
        dias = (due.date() - datetime.now(BRT).date()).days
        prazo = f"📅 Prazo do checklist: *{due:%d/%m}* (faltam {dias} dias)\n\n"
    linhas = [f"📋 *Checklist de início de captação · {evento}*", "",
              f"*{len(feitos)} de {len(itens)} etapas prontas*", "", prazo.rstrip(), ""]
    if feitos:
        linhas += ["✅ *Prontas:*", ""] + [f"{n}\n" for n in feitos]
    if abertos:
        linhas += ["⏳ *Em aberto:*", ""] + [f"{n}\n" for n in abertos]
    if travados:
        linhas += ["❌ *Travadas:*", ""] + [f"{n}\n" for n in travados]
    return "\n".join(l for l in linhas if l is not None).strip()


if __name__ == "__main__":
    ts = [t for t in tarefas() if t["status"]["status"] not in ("feito", "pausado")]
    print("\n=====\n".join(mensagem(t) for t in ts) if ts else "(nenhum checklist aberto)")

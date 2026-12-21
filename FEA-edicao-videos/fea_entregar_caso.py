#!/usr/bin/env python3
"""FEA: entrega de um caso clínico no Drive + planilha + bruto renomeado com "OK.".

Uso:
    python3 fea_entregar_caso.py entrega.json

entrega.json:
{
  "mes_id": "1_tO8l1Nm9_TmmjcJ2WNeBGpNzP8dBlnz", "mes_nome": "12- Dezembro",
  "pasta": "32- Reavaliação de toxina estética",      # criada se não existir
  "bruto_id": "...", "bruto_nome": "Reavaliação toxina estética",
  "videos": [{"arquivo": "out/1- X.mp4", "obs": "texto"}, ...],
  "status": "Entregue", "renomear_bruto": true
}
Sobe cada vídeo (substitui o de mesmo nome), confere MD5, acrescenta uma linha por vídeo na aba
"🔴 EDIÇÕES" (HYPERLINK no bruto e no vídeo) e renomeia o bruto para "OK. <nome>".
"""
import datetime, hashlib, json, os, sys, urllib.parse as u
sys.argv, _args = ["x"], sys.argv
import fea_drive as d

SID = "1RYzwrbbCFZCTVZ-pJosMhDpwNdSDLoFEZVHpIQjWzNQ"
ABA = "🔴 EDIÇÕES"


def j(r):
    return json.loads(r.read())


def main(cfg_path):
    cfg = json.load(open(cfg_path))
    base = os.path.dirname(os.path.abspath(cfg_path))
    tk, _ = d.token()
    q = f"'{cfg['mes_id']}' in parents and trashed=false and name='{cfg['pasta']}'"
    fs = j(d.chamar(tk, "GET", "https://www.googleapis.com/drive/v3/files?q=" + u.quote(q)
                    + "&fields=files(id)&supportsAllDrives=true&includeItemsFromAllDrives=true"))["files"]
    if fs:
        pid = fs[0]["id"]
    else:
        pid = j(d.chamar(tk, "POST", "https://www.googleapis.com/drive/v3/files?supportsAllDrives=true",
                         corpo={"name": cfg["pasta"], "mimeType": "application/vnd.google-apps.folder",
                                "parents": [cfg["mes_id"]]}))["id"]
    print("pasta", cfg["pasta"], pid)
    hoje = (datetime.date.today() - datetime.date(1899, 12, 30)).days
    linhas = []
    for v in cfg["videos"]:
        arq = os.path.join(base, v["arquivo"])
        nome = os.path.basename(arq)
        # substitui o de mesmo nome
        q = f"'{pid}' in parents and trashed=false and name='{nome.replace(chr(39), chr(92) + chr(39))}'"
        velhos = j(d.chamar(tk, "GET", "https://www.googleapis.com/drive/v3/files?q=" + u.quote(q)
                            + "&fields=files(id)&supportsAllDrives=true&includeItemsFromAllDrives=true"))["files"]
        for f in velhos:
            d.chamar(tk, "PATCH", f"https://www.googleapis.com/drive/v3/files/{f['id']}?supportsAllDrives=true",
                     corpo={"trashed": True})
        fid = d.subir(tk, pid, arq)
        if isinstance(fid, dict):
            fid = fid.get("id")
        md5 = j(d.chamar(tk, "GET", f"https://www.googleapis.com/drive/v3/files/{fid}?fields=md5Checksum&supportsAllDrives=true"))["md5Checksum"]
        h = hashlib.md5(open(arq, "rb").read()).hexdigest()
        print(("OK " if md5 == h else "MD5 DIFERENTE ") + nome, fid)
        if md5 != h:
            sys.exit(1)
        tit = nome[:-4]
        bruto = (f'=HYPERLINK("https://drive.google.com/drive/folders/{cfg["bruto_id"]}";"OK. {cfg["bruto_nome"]}")'
                 if cfg.get("bruto_id") else cfg.get("bruto_nome", ""))
        linhas.append(["Instagram", bruto,
                       hoje, hoje, 1,
                       f'=HYPERLINK("https://drive.google.com/file/d/{fid}/view";"{cfg["mes_nome"]} / {cfg["pasta"]} / {tit}")',
                       cfg.get("status", "Entregue"), v.get("obs", "")])
    rng = u.quote(f"'{ABA}'!A1:H1")
    d.chamar(tk, "POST", f"https://sheets.googleapis.com/v4/spreadsheets/{SID}/values/{rng}:append"
             "?valueInputOption=USER_ENTERED&insertDataOption=INSERT_ROWS", corpo={"values": linhas})
    print("planilha:", len(linhas), "linhas")
    if cfg.get("renomear_bruto", True) and cfg.get("bruto_id"):
        nb = "OK. " + cfg["bruto_nome"]
        d.chamar(tk, "PATCH", f"https://www.googleapis.com/drive/v3/files/{cfg['bruto_id']}?supportsAllDrives=true",
                 corpo={"name": nb})
        print("bruto renomeado:", nb)
    print("PASTA", f"https://drive.google.com/drive/folders/{pid}")


if __name__ == "__main__":
    main(_args[1])

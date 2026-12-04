#!/usr/bin/env python3
"""FEA: criativo de caso clínico + chamada direta (formato aprovado 03/12/2026).

Junta um reel de caso clínico já editado (headline e legenda queimadas) com um
criativo inteiro de chamada para a Masterclass, com fade de 0,5 s entre os dois.

Uso:
    python3 fea_vid_caso_cta.py jobs.json

jobs.json: lista de objetos
    {"caso": "caso.mp4", "ini": 0.0, "fim": 97.6, "cta": "cta.mp4", "saida": "out.mp4"}

"fim" é o ponto de corte do caso (fim da última palavra mantida + respiro de
~0,5 s, que é consumido pelo fade). Limite total do criativo: 180 s.
"""
import json
import subprocess
import sys

FADE = 0.5
LIMITE = 180.0


def dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
        capture_output=True, text=True, check=True).stdout
    return float(out)


def montar(job):
    d = job["fim"] - job.get("ini", 0.0)
    total = d + dur(job["cta"]) - FADE
    if total > LIMITE:
        raise SystemExit(f"{job['saida']}: {total:.1f}s passa do limite de {LIMITE}s")
    fc = (
        "[0:v]fps=30,scale=1080:1920,setsar=1,format=yuv420p[v0];"
        "[1:v]fps=30,scale=1080:1920,setsar=1,format=yuv420p[v1];"
        f"[v0][v1]xfade=transition=fade:duration={FADE}:offset={d - FADE:.3f}[v];"
        "[0:a]aresample=48000,aformat=channel_layouts=stereo[a0];"
        "[1:a]aresample=48000,aformat=channel_layouts=stereo[a1];"
        f"[a0][a1]acrossfade=d={FADE}[a]"
    )
    cmd = ["ffmpeg", "-loglevel", "error", "-y",
           "-ss", f"{job.get('ini', 0.0):.3f}", "-t", f"{d:.3f}", "-i", job["caso"],
           "-i", job["cta"], "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
           "-c:v", "libx264", "-crf", "19", "-preset", "medium",
           "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", job["saida"]]
    subprocess.run(cmd, check=True)
    print(f"{job['saida']}: {dur(job['saida']):.1f}s", flush=True)


if __name__ == "__main__":
    for j in json.load(open(sys.argv[1])):
        montar(j)

"""Imagens de API de bônus (1080x1080) em HTML renderizado pelo Chromium: título BÔNUS EXCLUSIVO, capa real do
produto em destaque (card 3D com brilho), card com nome do bônus, condição e selo de prazo. Nunca IA generativa.
Uso: python3 fea_api_bonus_html.py config.json   (lista de {capa, crop?, altura, nome, sub, prazo, saida})
Cores e logo da campanha vêm de CAMP (padrão FEB: verde #00D360 sobre quase preto)."""
import sys, json, base64, os, io
from PIL import Image
import subprocess
MF = '/tmp/claude-0/-home-user-FEA/f6894fde-2d52-509f-b7f2-a41d4e7cfe5c/scratchpad/trab/fonts/Montserrat.ttf'
def b64(path, crop=None):
    im = Image.open(path).convert('RGBA')
    if crop: im = im.crop(tuple(crop))
    bio = io.BytesIO(); im.save(bio, 'PNG'); return 'data:image/png;base64,' + base64.b64encode(bio.getvalue()).decode()
GIFT = '<svg viewBox="0 0 24 24" width="38" height="38" fill="none" stroke="#00D360" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13M19 12v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7"/><path d="M7.5 8a2.5 2.5 0 0 1 0-5C11 3 12 8 12 8s1-5 4.5-5a2.5 2.5 0 0 1 0 5"/></svg>'
CLOCK = '<svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="#04140B" stroke-width="2.6" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
def html(c, logo):
    return f"""<html><head><style>
@font-face{{font-family:M;src:url(file://{MF});font-weight:100 900}}
*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1080px;overflow:hidden;font-family:M;color:#F2F3F2;
background:radial-gradient(ellipse 620px 520px at 50% 47%,rgba(0,211,96,.30),rgba(0,211,96,0) 70%),radial-gradient(ellipse at 50% 0%,#0B1A12,#050807 60%);position:relative}}
.corner{{position:absolute;right:0;bottom:0;width:100px;height:200px;background:#00D360;clip-path:polygon(100% 0,100% 100%,0 100%)}}
.logo{{position:absolute;top:42px;left:50%;transform:translateX(-50%);height:66px}}
.kick{{position:absolute;top:138px;width:100%;text-align:center;font-size:22px;font-weight:600;letter-spacing:7px;color:#9DB4A7}}
h1{{position:absolute;top:168px;width:100%;text-align:center;font-size:80px;font-weight:800;letter-spacing:-1px}}
h1 span{{color:#00D360}}
.stage{{position:absolute;top:262px;left:0;width:100%;height:{c['altura']+30}px;display:flex;justify-content:center;align-items:center;perspective:1600px}}
.capa{{height:{c['altura']}px;border-radius:18px;border:1.5px solid rgba(255,255,255,.18);
transform:rotateY(-13deg) rotateX(3deg);box-shadow:0 50px 90px rgba(0,0,0,.75),0 0 140px rgba(0,211,96,.35)}}
.card{{position:absolute;left:140px;right:140px;bottom:112px;text-align:center;border-radius:24px;padding:26px 34px 30px;
background:linear-gradient(180deg,rgba(255,255,255,.09),rgba(255,255,255,.04));border:1.5px solid rgba(255,255,255,.14);backdrop-filter:blur(6px)}}
.nome{{display:flex;gap:14px;align-items:center;justify-content:center;font-size:{c.get('fs',34)}px;font-weight:800;line-height:1.15}}
.sub{{margin:10px 0 20px;line-height:1.35;font-size:21px;font-weight:500;color:#B9C6BF}}
.sub b{{color:#00D360;font-weight:700}}
.pill{{display:flex;gap:12px;justify-content:center;align-items:center;height:62px;border-radius:40px;background:#00D360;color:#04140B;
font-size:25px;font-weight:800;letter-spacing:1px;box-shadow:0 0 40px rgba(0,211,96,.45)}}
.cta{{position:absolute;bottom:52px;width:100%;text-align:center;font-size:23px;font-weight:600;color:#DDE5E0}}
.cta span{{color:#00D360}}
</style></head><body><div class="corner"></div><img class="logo" src="{logo}">
<div class="kick">INSCRIÇÕES ABERTAS</div><h1>BÔNUS <span>EXCLUSIVO</span></h1>
<div class="stage"><img class="capa" src="{b64(c['capa'], c.get('crop'))}"></div>
<div class="card"><div class="nome"><span style="flex:none;display:flex">{GIFT}</span><div>{c['nome']}</div></div>
<div class="sub">Na sua inscrição na <b>Formação Especialista em Botox</b>,<br>com 1 ano de acesso.</div>
<div class="pill">{CLOCK}{c['prazo']}</div></div>
<div class="cta"><span>↓</span> Garanta sua vaga e libere esse bônus</div></body></html>"""
if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1]))
    logo = b64(cfg['logo'])
    jobs = []
    for c in cfg['itens']:
        h = c['saida'][:-4] + '.html'; open(h, 'w').write(html(c, logo)); jobs.append([h, c['saida']])
    js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1080}});for(const [h,o] of %s){await p.goto('file://'+h);await p.waitForTimeout(400);await p.screenshot({path:o});console.log(o)}await b.close()})()" % json.dumps(jobs)
    subprocess.run(['node', '-e', js], check=True)

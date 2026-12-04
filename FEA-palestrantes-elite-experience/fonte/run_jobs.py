import subprocess
from concurrent.futures import ThreadPoolExecutor

D = '/tmp/claude-0/-home-user-FEA/570307b6-bb2f-5ff2-b02a-3f6fff2d3202/scratchpad/palestrantes'
TAM = {'C': 'Telão LED central - 3840x960', 'L': 'Telão LED lateral - 1152x1080'}
jobs = []
for line in open(f'{D}/jobs.txt', encoding='utf-8'):
    f, n, nome = line.strip().split(' ', 2)
    tipo = 'Apresentação dos palestrantes (animado)' if n == 'todos' else f'Identificação - {nome} (animado)'
    jobs.append(['python3', f'{D}/fea_animar_palestrantes.py', f'{D}/camadas', f'{D}/out/{TAM[f]} - {tipo}.mp4', f, n])


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, cwd='/tmp')
    return cmd[3].split('/')[-1], r.returncode, r.stderr[-300:]


with ThreadPoolExecutor(4) as ex:
    for name, code, err in ex.map(run, jobs):
        print('OK ' if code == 0 else 'ERRO', name, err if code else '', flush=True)
print('FIM')

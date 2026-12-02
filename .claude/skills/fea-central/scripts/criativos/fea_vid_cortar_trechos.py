import subprocess,json,sys
CUTS={ # trechos a REMOVER (s)
'Ads 14':[(0,3.95)],
'Ads 15':[(0,4.80),(9.30,11.10)],
'Ads 16':[(0,4.95)],
'Ads 17':[(0,11.45)],
'Ads 18':[(0,6.45),(16.0,18.70)],
'Ads 19':[(0,3.65)],
'Ads 20':[(0,6.22)],
}
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
for k,rm in CUTS.items():
  if len(sys.argv)>1 and k not in sys.argv[1:]: continue
  f=f'src/{k} - MTB.mp4'; D=dur(f)
  keep=[];s=0
  for a,b in rm:
    if a>s: keep.append((s,a))
    s=b
  if s<D: keep.append((s,D))
  fc=[];n=len(keep)
  for i,(a,b) in enumerate(keep):
    fc.append(f'[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}]')
    fc.append(f'[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b-a-0.03}:d=0.03[a{i}]')
  fc.append(''.join(f'[v{i}][a{i}]' for i in range(n))+f'concat=n={n}:v=1:a=1[v][a]')
  out=f'out/{k}.mp4'
  subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out],check=True)
  print(k,keep,round(dur(out),2))

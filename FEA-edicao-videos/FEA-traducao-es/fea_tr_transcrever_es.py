import sys, json, os, subprocess
from faster_whisper import WhisperModel
FF="/usr/local/lib/python3.13/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2"
m=WhisperModel("large-v3-turbo",device="cpu",compute_type="int8",download_root="/tmp/claude-0/s/633295769654/scratchpad/models",cpu_threads=int(os.environ.get("TH","2")))
P="Curso de relleno de labios exprés PLX. Ácido hialurónico, cánula, aguja, G', tan delta, reología, Restylane Kysse, Belotero, bolo, arterias labiales, anatomía, complicaciones."
for n in sys.argv[1:]:
    wav=f"tr/{n}.wav"
    import numpy as np
    a=np.frombuffer(subprocess.run([FF,"-v","error","-i",f"es/{n}.mp4","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
    segs,_=m.transcribe(a,language="es",word_timestamps=True,initial_prompt=P,vad_filter=False,condition_on_previous_text=False)
    W=[]
    for s in segs:
        for w in s.words: W.append({"w":w.word,"s":round(w.start,3),"e":round(w.end,3)})
    json.dump(W,open(f"tr/{n}.json","w"),ensure_ascii=False)
    print(n,"".join(x["w"] for x in W),flush=True)

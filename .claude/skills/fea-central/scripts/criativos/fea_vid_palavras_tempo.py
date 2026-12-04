import subprocess,sys,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('small',compute_type='int8')
for f in sys.argv[1:]:
  raw=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-t','40','-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout
  segs,_=m.transcribe(np.frombuffer(raw,np.int16).astype(np.float32)/32768,language='pt',word_timestamps=True)
  print('##',f)
  for s in segs:
    print(' '.join(f'{w.word.strip()}[{w.start:.2f}-{w.end:.2f}]' for w in s.words))

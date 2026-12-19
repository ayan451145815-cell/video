import numpy as np,wave
from faster_whisper import WhisperModel
import json,sys
m=WhisperModel("small",compute_type="int8",cpu_threads=4)
s,i=m.transcribe(np.frombuffer(wave.open('ref.wav').readframes(9999999),dtype='int16').astype('float32')[16*16000:]/32768,beam_size=1,condition_on_previous_text=False,repetition_penalty=1.2,language=sys.argv[1] if len(sys.argv)>1 else None,word_timestamps=True)
print(i.language,flush=True)
w=[a._asdict() for b in s for a in b.words]
json.dump(w,open("ending"+i.language+'.json','w'),ensure_ascii=False,indent=2)
print(' '.join(f"{a['start']}:{a['word']}" for a in w))

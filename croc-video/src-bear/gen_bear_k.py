import sys,numpy as np,soundfile as sf
sys.path.insert(0,'/tmp/claude-0/s/181962202635/scratchpad/bear_ru/kok')
from lines import LINES
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
mix=eval(sys.argv[1]); out=sys.argv[2]; speed=float(sys.argv[3])
v=sum(w*k.get_voice_style(n) for n,w in mix.items())
import os; os.makedirs(out,exist_ok=True)
import json
GAP={'l02':0.22,'l15':0.45,'l17':0.2,'l19':0.5}
splits={}
for lid,cap,ph in LINES:
    sp = speed*(1.05 if lid=='l20' else 1)
    parts=[]
    for i,p in enumerate(ph.split('|')):
        a,sr=k.create(p,voice=v,speed=sp,is_phonemes=True)
        if i: 
            splits[lid]=sum(len(x) for x in parts)/sr + GAP[lid]
            parts.append(np.zeros(int(GAP[lid]*sr),dtype=a.dtype))
        parts.append(a)
    a=np.concatenate(parts)
    sf.write(f'{out}/{lid}.wav',a,sr)
    print(lid,round(len(a)/sr,2))
json.dump(splits,open(f'{out}/splits.json','w'))

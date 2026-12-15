import sys,wave,io,json,os,numpy as np,soundfile as sf
sys.path.insert(0,'/tmp/claude-0/s/181962202635/scratchpad/bear_ru')
from lines import LINES
from piper import PiperVoice, SynthesisConfig
v=sys.argv[1]; out=sys.argv[2]; ls=float(sys.argv[3]); NW=float(sys.argv[4]) if len(sys.argv)>4 else 0.5
d=f'/tmp/claude-0/s/181962202635/scratchpad/sherpa/vits-piper-ru_RU-{v}-medium'
pv=PiperVoice.load(f'{d}/ru_RU-{v}-medium.onnx',config_path=f'{d}/ru_RU-{v}-medium.onnx.json')
def syn(t,l):
    ids=pv.phonemes_to_ids(list(t))
    a=pv.phoneme_ids_to_audio(ids,SynthesisConfig(length_scale=l,noise_scale=0.55,noise_w_scale=NW)); sr=pv.config.sample_rate
    a=np.asarray(a,dtype=np.float64).ravel(); a=a/max(1e-9,np.abs(a).max())*0.9
    # trim silence
    nz=np.where(np.abs(a)>0.01)[0]; a=a[max(0,nz[0]-200):nz[-1]+400]; return a,sr
os.makedirs(out,exist_ok=True)
GAP={'l02':0.22,'l15':0.45,'l17':0.2,'l19':0.5}
splits={}
for lid,cap,tx in LINES:
    parts=[]
    for i,p in enumerate(tx.split('|')):
        a,sr=syn(p, ls*(1.3 if lid=='l20' else 1))
        if i:
            splits[lid]=sum(len(x) for x in parts)/sr+GAP[lid]
            parts.append(np.zeros(int(GAP[lid]*sr)))
        parts.append(a)
    a=np.concatenate(parts); sf.write(f'{out}/{lid}.wav',a,sr); print(lid,round(len(a)/sr,2))
json.dump(splits,open(f'{out}/splits.json','w'))

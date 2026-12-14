# Eigener düsterer Techno-Track, 144 BPM, 44.1 kHz Stereo -> build/music.wav
import numpy as np, wave, sys
SR=44100; BPM=144; beat=60/BPM; dur=float(sys.argv[1]) if len(sys.argv)>1 else 110
n=int(SR*dur); L=np.zeros(n); R=np.zeros(n); rng=np.random.default_rng(7)
def add(buf,sig,t):
    i=int(t*SR); j=min(n,i+len(sig))
    if i<n: buf[i:j]+=sig[:j-i]
def kick():
    t=np.arange(int(.45*SR))/SR; f=45+110*np.exp(-t*28)
    s=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*7.5); s+=0.25*np.sin(2*np.pi*np.cumsum(f)/SR*2)*np.exp(-t*40)
    return np.tanh(s*2.2)*0.9
def hat(open_=False):
    m=int((.18 if open_ else .04)*SR); s=rng.standard_normal(m); s=np.diff(np.concatenate([[0],s]))
    return s*np.exp(-np.arange(m)/SR*(18 if open_ else 90))*0.12
def clap():
    m=int(.25*SR); s=rng.standard_normal(m); e=np.exp(-np.arange(m)/SR*22)
    for k in (0.008,0.016): e+=np.roll(np.exp(-np.arange(m)/SR*120),int(k*SR))*.6
    return np.convolve(s,[1,-0.9],'same')*e*0.16
def bass(freq,length):
    t=np.arange(int(length*SR))/SR; saw=2*((t*freq)%1)-1
    env=np.exp(-t*9); s=np.tanh(saw*3*env)*0.32
    return s
K=kick(); notes=[36.71,36.71,36.71,43.65]  # D1 / F1 Figur
bars=int(dur/(beat*4))+1
for b in range(bars):
    for q in range(4):
        t=(b*4+q)*beat
        intro = b<2
        if not intro: add(L,K,t); add(R,K,t)
        add(L,hat(True),t+beat/2); add(R,hat(True)*.8,t+beat/2)
        for s16 in range(4):
            h=hat()*(1 if s16%2 else .5); add(L,h*.9,t+s16*beat/4); add(R,h,t+s16*beat/4+0.004)
        if q in (1,3) and not intro: c=clap(); add(L,c,t); add(R,c,t+0.006)
        # rollender Bass auf den Off-16teln
        if b>=1:
            f=notes[(b//2)%4]
            for s16 in (1,2,3):
                bb=bass(f*2,beat/4*.95); add(L,bb,t+s16*beat/4); add(R,bb,t+s16*beat/4)
# dunkler Pad-Drone
t=np.arange(n)/SR
pad=sum(np.sin(2*np.pi*f*t+np.sin(2*np.pi*.1*t)*k) for k,f in enumerate([73.42,110.0,146.83,174.61]))*0.035
pad*=np.minimum(1,t/4)
L+=pad; R+=np.roll(pad,300)
fade=np.minimum(1,(dur-t)/2.5).clip(0,1); L*=fade; R*=fade
mx=max(abs(L).max(),abs(R).max()); L/=mx*1.12; R/=mx*1.12
out=(np.stack([L,R],1)*32767).astype(np.int16)
w=wave.open(sys.argv[2] if len(sys.argv)>2 else 'build/music.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes()); w.close()
print('ok',dur)

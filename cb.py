from fix import FIX
import sys,os,time,torch,torchaudio,json
from hype import H,Q; from hype2 import H2,Q2,G,INTRO; from script import lines,key,COUNT
_l=torch.load
def _p(*a,**k):
    k['map_location']='cpu'; return _l(*a,**k)
torch.load=_p
torch.manual_seed(7); mode=sys.argv[1]; os.makedirs('out',exist_ok=True); t0=time.time()
def sv(n,w,sr): torchaudio.save(f'out/{n}.wav',w,sr); print(n,round(w.shape[-1]/sr,2),round(time.time()-t0),flush=True)
from chatterbox.tts import ChatterboxTTS
if mode=='test':
    m=ChatterboxTTS.from_pretrained('cpu'); T=[lines()[0],lines()[7],"Get up, get up, get up!","Take the prayers with you. Take the joy with you. And take the fresh oil with you."]
    for e,c in((.5,.5),(.7,.35),(.9,.3)):
        for i,t in enumerate(T): sv(f't_e{int(e*10)}_{i}',m.generate(t,audio_prompt_path='her.wav',exaggeration=e,cfg_weight=c,temperature=.75),m.sr)
    del m
if mode in('test','greet'):
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    m=ChatterboxMultilingualTTS.from_pretrained(device=torch.device('cpu'))
    for i,(n,l,s,p) in enumerate(G):
        for k in range(2):
            torch.manual_seed(20+k); sv(f'g{i:02d}_{k}',m.generate(p or s,language_id=l,audio_prompt_path='her.wav',exaggeration=.6,cfg_weight=.4 if k else .5),m.sr)
if mode=='all':
    i,n=int(sys.argv[2]),int(sys.argv[3]); L=lines()+H+H2+INTRO+[x for q in Q+Q2 for x in q]; L=[x for x in dict.fromkeys(L) if x in FIX]; m=ChatterboxTTS.from_pretrained('cpu')
    E,C=float(os.environ.get('EX','.6')),float(os.environ.get('CF','.4'))
    for t in L[i::n]:
        for k in range(4,8):
            torch.manual_seed(50+k); sv(f'{key(t)}_{k}',m.generate(t,audio_prompt_path='her.wav',exaggeration=E,cfg_weight=C,temperature=.75),m.sr)
    if 0:
        for j,c in enumerate(COUNT): sv(f'count{j}',m.generate(c,audio_prompt_path='her.wav',exaggeration=.8,cfg_weight=.4),m.sr)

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
    i=int(sys.argv[2]); m=ChatterboxTTS.from_pretrained('cpu')
    T=["Ten! Nine! Eight! Seven! Six! Five! Four! Three! Two! One!","Ten!... Nine!... Eight!... Seven!... Six!... Five!... Four!... Three!... Two!... One!... Happy New Year!","Here we go! Ten, nine, eight, seven, six, five, four, three, two, one! Happy New Year!"]
    for k in range(9): torch.manual_seed(90+k+100*i); sv(f'cd{i}_{k}',m.generate(T[k%3],audio_prompt_path='her.wav',exaggeration=.6,cfg_weight=.3 if k<6 else .5,temperature=.7),m.sr)

import os,sys,time
from script import lines,key
REF="I know that room. I sat in it at seventeen. Nobody asked me what happened, not the police, not the prosecutor, not even the lawyer I paid."
i,n=int(sys.argv[1]),int(sys.argv[2]); os.makedirs('out/f5',exist_ok=True)
from f5_tts.api import F5TTS
t=F5TTS(model='F5TTS_v1_Base')
for l in lines()[i::n]:
    try: t.infer(ref_file='her.wav',ref_text=REF,gen_text=l,speed=1.0,nfe_step=24,cfg_strength=2.2,seed=1234,remove_silence=False,file_wave='out/f5/%s.wav'%key(l)); print(l[:40],flush=True)
    except Exception as e: print('FAIL',l,e,flush=True)

import os,json,traceback
L=json.load(open('ep/ffk/lines3.json')); P=int(os.environ['P']);NP=int(os.environ['NP']); L=[x for x in L if x[1]=='caleb'][P::NP]
from f5_tts.api import F5TTS
tts=F5TTS(model='F5TTS_v1_Base'); os.makedirs('out',exist_ok=True)
REF="I know that room. I sat in it at seventeen. Nobody asked me what happened, not the police, not the prosecutor, not even the lawyer I paid."
for k,w,t in L:
    try:
        if w=='mom': tts.infer(ref_file='ep/her.wav',ref_text=REF,gen_text=t,speed=0.92,nfe_step=48,cfg_strength=2.2,seed=1234,remove_silence=False,file_wave=f'out/en_{k}.wav')
        else: tts.infer(ref_file='/tmp/cr/in/caleb_ref.wav',ref_text='Demons definitely understand sarcasm. They understand a lot more than we do. Then why do you keep talking to that game?',gen_text=t,speed=1.0,nfe_step=48,cfg_strength=2.2,seed=1234,remove_silence=False,file_wave=f'out/en_{k}.wav')
        print(k,'ok',flush=True)
    except Exception: print(k,'FAIL',traceback.format_exc()[-800:],flush=True)

import os,json,traceback,subprocess
P=int(os.environ['P'])
L=[x for x in json.load(open('ep/fk2/lines3.json')) if x[1]=='caleb'][P::3]
T='Demons definitely understand sarcasm. They understand a lot more than we do. Then why do you keep talking to that game?'
from f5_tts.api import F5TTS
tts=F5TTS(model='F5TTS_v1_Base'); os.makedirs('out',exist_ok=True)
for k,w,t in L:
    for sd in (1234,77):
        try: tts.infer(ref_file='/tmp/ph.wav',ref_text=T,gen_text=t,speed=1.0,nfe_step=48,cfg_strength=2.2,seed=sd,remove_silence=False,file_wave=f'out/chg{sd}_{k}.wav'); print(k,'ok',flush=True)
        except Exception: print(k,'FAIL',traceback.format_exc()[-800:],flush=True)

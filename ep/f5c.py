import os,json,traceback,subprocess
V=os.environ['V'];P=int(os.environ['P'])
L=[x for x in json.load(open('ep/fk2/lines3.json')) if x[1]=='caleb'][P::3]
s='/tmp/cr/in/charles_ref.wav'; r='/tmp/ref.wav'
if V=='a': subprocess.run(['ffmpeg','-y','-v','error','-ss','1.62','-to','5.0','-i',s,'-af','highpass=f=70,afftdn=nr=10,loudnorm=I=-20:TP=-3,apad=pad_dur=0.3','-ar','24000','-ac','1',r]); T='If you estimate the width and the length, then that gives you.'
else: subprocess.run(['ffmpeg','-y','-v','error','-i',s,'-af','highpass=f=70,afftdn=nr=10,loudnorm=I=-20:TP=-3','-ar','24000','-ac','1',r]); T=''
from f5_tts.api import F5TTS
tts=F5TTS(model='F5TTS_v1_Base'); os.makedirs('out',exist_ok=True)
for k,w,t in L:
    for sd in (1234,77):
        try: tts.infer(ref_file=r,ref_text=T,gen_text=t,speed=0.95,nfe_step=48,cfg_strength=2.2,seed=sd,remove_silence=False,file_wave=f'out/ch{V}{sd}_{k}.wav'); print(k,'ok',flush=True)
        except Exception: print(k,'FAIL',traceback.format_exc()[-800:],flush=True)

import sys,json; from auto import *
f,l=sys.argv[1:3]; B='/home/claude/ml/v/'
W=json.load(open(f'{B}{f}-{l}/words.json')); W['cta']=json.load(open(f'{B}cta-{l}/words.json'))['cta']
wv={q:f'{B}{f}-{l}/'+(('' if q[0]=='d' else 'vc_')+q)+'.wav' for q in W}; wv['cta']=f'{B}cta-{l}/vc_cta.wav'
import subprocess,os
os.makedirs('pcm',exist_ok=True)
for q,p in list(wv.items()):
    o=f'pcm/{f}_{l}_{q}.wav'; subprocess.run(['ffmpeg','-y','-v','error','-i',p,'-ac','1','-ar','48000','-c:a','pcm_s16le',o],check=True); wv[q]=o
wv['cta']=f'cta_{l}.wav'
make(f'{f}{l}',f,l,SECS[f],f'{OUT[f]}_{l.upper()}_v1.mp4',wv,W)

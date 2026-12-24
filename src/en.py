import sys,json,subprocess,os; from auto import *
f=sys.argv[1]; ep={'f4':'hf1','f5':'nl1'}[f]; A=json.load(open('/home/claude/asr45.json')); W={};wv={}
for q in [k for k in TX[f]['en'] if k not in('title','ref')]+['cta']:
    s='/home/claude/ydv/en_n6.wav' if q=='cta' else f'/home/claude/yd/v_{ep}/en_{q}.wav'
    o=f'pcm/{f}_en_{q}.wav';subprocess.run(['ffmpeg','-y','-v','error','-i',s,'-ac','1','-ar','48000','-c:a','pcm_s16le',o],check=True);wv[q]=o;W[q]=A['cta' if q=='cta' else f'{ep}_{q}']
make(f+'en',f,'en',SECS[f],OUT[f]+'_v1.mp4',wv,W)

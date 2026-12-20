import json,subprocess,os,io
from PIL import Image
L=[tuple(x) for x in json.load(open('/tmp/fallback.json'))]+[('com15','c15_c')]
R='/tmp/b4'; kind=os.sys.argv[1]; got=miss=0
for e,s in L:
    if kind=='mot' and not e.startswith('uw'): continue
    r=subprocess.run(['git','-C',R,'fetch','-q','--depth','1','origin',f'+b2-{e}-{kind}-{s}:refs/tmp/r'],capture_output=True)
    ext='webp' if kind=='img' else 'mp4'
    d=subprocess.run(['git','-C',R,'show',f'refs/tmp/r:out/{s}.{ext}'],capture_output=True).stdout
    if kind=='img':
        log=subprocess.run(['git','-C',R,'show',f'refs/tmp/r:out/log_img_{s}.txt'],capture_output=True,text=True).stdout
        if not d or 'pollinations' in log or Image.open(io.BytesIO(d)).size not in {(1344,768),(768,1344)}: miss+=1; print('miss',e,s); continue
    else:
        if len(d)<50000: miss+=1; print('miss',e,s); continue
    open(f'/tmp/uwo/{e}/{kind}/{s}.{ext}','wb').write(d); got+=1
print(kind,'got',got,'miss',miss)

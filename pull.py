import sys, os, subprocess
REPO='/tmp/b4'
for ep in sys.argv[1:]:
    B=f'/tmp/uwo/{ep}'
    for d in ('img','mot','voice'): os.makedirs(f'{B}/{d}',exist_ok=True)
    heads=subprocess.run(['git','-C',REPO,'ls-remote','origin',f'refs/heads/b2-{ep}-*'],capture_output=True,text=True).stdout.split()
    for h in [x.replace('refs/heads/','') for x in heads if x.startswith('refs/')]:
        kind='img' if '-img-' in h else 'mot' if '-mot-' in h else 'voice'
        if subprocess.run(['git','-C',REPO,'fetch','-q','--depth','1','origin',f'+{h}:refs/tmp/{h}']).returncode: continue
        for f in subprocess.run(['git','-C',REPO,'ls-tree','-r','--name-only',f'refs/tmp/{h}','out/'],capture_output=True,text=True).stdout.split():
            if f.endswith(('.wav','.webp','.mp4')):
                open(f'{B}/{kind}/{os.path.basename(f)}','wb').write(subprocess.run(['git','-C',REPO,'show',f'refs/tmp/{h}:{f}'],capture_output=True).stdout)
    print(ep,'pulled',{k:len(os.listdir(f'{B}/{k}')) for k in ('img','mot','voice')},flush=True)

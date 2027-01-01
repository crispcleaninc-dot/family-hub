import os
LK=os.environ.get('LOOK','M')
import json,subprocess,random,os,sys,glob,math
P=json.load(open('plan.json')); V=P['V']; sys.path.insert(0,'b'); from script import ET,CT,MT
walls=sorted(glob.glob(f'L{LK}/wall??.mp4')); fws=sorted(glob.glob(f'L{LK}/fwwall?.mp4')); os.makedirs('S2',exist_ok=True); FC=lambda t:round(t*30)
INK='0x2C2016' if LK=='B' else '0xFAF6EC'
ENC='-c:v libx264 -preset veryfast -crf 26 -maxrate 1150k -bufsize 4600k -pix_fmt yuv420p -r 30 -g 60 -video_track_timescale 30000'
def job(i,test=None):
    v=V[i]; n=FC(v['t1'])-FC(v['t0']); o=f'S2/{i:03d}.mp4'
    if os.path.exists(o) and not test: return
    if n<=0: return
    D=n/30; R=random.Random(i*7+1); b=v['bg']
    if b in('wall','fwwall'):
        src=walls if b=='wall' else fws; q=[]
        while len(q)*12<D+1: s=src[:]; R.shuffle(s); q+=s
        q=q[:math.ceil(D/12)+1]
    else: f=f'L{LK}/{b}.mp4'; q=[f]*(math.ceil(D/8)+1)
    open(f'S2/{i}.bg','w').write(''.join(f"file '{os.path.abspath(x)}'\n" for x in q))
    # caption states on whole frames
    T=0;last=0;L=''
    for p,d in v['st']:
        T+=d; e=min(n,FC(T)); k=e-last
        if k<=0: continue
        L+=f"file '{os.path.abspath(p)}'\nduration {k/30:.6f}\n"; last=e; lp=p
    if last<n: L+=f"file '{os.path.abspath(lp)}'\nduration {(n-last)/30:.6f}\n"
    L+=f"file '{os.path.abspath(lp)}'\n"; open(f'S2/{i}.ov','w').write(L)
    vf='[0:v]setsar=1,fps=30[b];[1:v]fps=30,format=rgba[o];[b][o]overlay=eof_action=repeat:format=auto'
    if v['hud']:
        for A,nm in((ET,'Eastern'),(CT,'Central'),(MT,'Mountain')):
            if v['t0']<A-1: break
        else: A=None
        if A:
            r=A-v['t0']; open(f'S2/{i}.txt','w').write(f"Midnight {nm} in  %{{eif:floor(({r}-t+0.001)/60):d:2}}:%{{eif:mod(floor({r}-t+0.001),60):d:2}}"); vf+=f",drawtext=fontfile=fonts/PMedium.ttf:textfile=S2/{i}.txt:x=w-tw-44:y=38:fontsize=21:fontcolor={INK}"
        else: vf+=f",drawtext=fontfile=fonts/PMedium.ttf:text='Hello, 2027!':x=w-tw-44:y=38:fontsize=21:fontcolor={INK}"
    fr=f'-frames:v {n if not test else test}'
    c=f'ffmpeg -y -v error -f concat -safe 0 -i S2/{i}.bg -f concat -safe 0 -i S2/{i}.ov -filter_complex "{vf},format=yuv420p" {fr} {ENC} S2/t{i}.mp4'
    subprocess.run(c,shell=True,check=True); os.rename(f'S2/t{i}.mp4',o if not test else f'S2/test{i}.mp4')
if __name__=='__main__':
    a=sys.argv; 
    if a[1]=='part':
        k,n=int(a[2]),int(a[3]); ids=sorted(range(len(V)),key=lambda i:-(V[i]['t1']-V[i]['t0'])); load=[0]*n; mine=[]
        for i in ids:
            j=load.index(min(load)); load[j]+=V[i]['t1']-V[i]['t0']+5
            if j==k: mine.append(i)
        from concurrent.futures import ThreadPoolExecutor
        list(ThreadPoolExecutor(2).map(job,mine)); print('DONE',mine)
    elif a[1]=='all':
        w=int(a[2]); ids=sorted(range(len(V)),key=lambda i:-(V[i]['t1']-V[i]['t0']))
        from concurrent.futures import ThreadPoolExecutor
        def g(i): job(i); print(i,V[i]['bg'],round(V[i]['t1']-V[i]['t0']),flush=True)
        list(ThreadPoolExecutor(w).map(g,ids)); print('DONE')
    else: job(int(a[1]),int(a[2]) if len(a)>2 else None)

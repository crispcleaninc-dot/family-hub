import cards as C, subprocess as S, json, os, sys, re
from PIL import Image, ImageFont, ImageDraw
W,H=1080,1920; FPS=24; CL='../c/'; VO='../out/en_'
P=lambda s:ImageFont.truetype(C.POPM,s); PB=lambda s:ImageFont.truetype(C.POP,s)
def run(c): S.run(c,check=True)
def dur(f): return float(S.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
SPEC={'h':(1280,720)}
def seg(k,a,L,cx0,cx1,out,z=1.0):
    """9:16 cut; square and wide clips get a slow pan from cx0 to cx1"""
    n=round(L*FPS)
    if k[0]=='n': vf=f'fps=24,scale=1080:1920:flags=lanczos'
    elif k=='h': w=405;x=430;vf=f'fps=24,crop={w}:720:{x}:0,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6'
    else:
        w=540;m=960-w;x0=min(max(cx0*960-w/2,0),m);x1=min(max(cx1*960-w/2,0),m)
        vf=f"fps=24,crop={w}:960:'{x0:.1f}+({x1-x0:.1f})*min(n/{n}\\,1)':0,scale=1080:1920:flags=lanczos,unsharp=5:5:0.4"
    run(['ffmpeg','-v','error','-y','-ss',str(a),'-i',CL+k+'.mp4','-an','-vf',vf+',setsar=1,eq=contrast=1.03:saturation=1.04,tpad=stop_mode=clone:stop_duration=3,format=yuv420p','-frames:v',str(n),'-c:v','libx264','-preset','veryfast','-crf','16',out]); return n/FPS
def wrap(t,f,mw=900):
    d=ImageDraw.Draw(Image.new('L',(1,1)));L=[];c=''
    for w in t.split():
        if d.textlength((c+' '+w).strip(),font=f)<=mw:c=(c+' '+w).strip()
        else:L.append(c);c=w
    return L+[c]
def cap(t,ital=False,ref=None):
    im=Image.new('RGBA',(W,H),(0,0,0,0));f=C.lora(62) if ital else PB(54);L=wrap(t,f);y=1285-len(L)*76
    C.haze(im,y-90,1420,120)
    for l in L:y=C.plain_line(im,l,f,y,C.CREAM,shadow=255)-6
    if ref:C.plain_line(im,ref,P(32),y+10,C.GOLD,track=5,shadow=255)
    return im
def title(top,big,y0=930,sz=118):
    im=Image.new('RGBA',(W,H),(0,0,0,0));C.haze(im,y0-80,1420,130);y=C.plain_line(im,top,P(34),y0,C.CREAM,track=8);C.rule(im,y+22);y+=46
    for l in big:y=C.gold_line(im,l,C.lora(sz),y)-12
    return im
def end(top,big,lines,sz=118,y0=300):
    im=Image.new('RGBA',(W,H),(0,0,0,0));C.haze(im,y0-90,1400,110);y=C.plain_line(im,top,P(34),y0,C.CREAM,track=7);C.rule(im,y+22);y+=48
    for l in big:y=C.gold_line(im,l,C.lora(sz),y)-12
    y+=30
    for l in lines:
        if l=='SUB':
            d=ImageDraw.Draw(im);d.rounded_rectangle([295,y,785,y+104],52,fill=(214,0,0,255));f=PB(48);d.text(((W-d.textlength('SUBSCRIBE',font=f))/2,y+18),'SUBSCRIBE',font=f,fill='white');y+=130
        else:y=C.plain_line(im,l,P(38),y,C.CREAM)+8
    return im
def chunks(t):
    parts=re.split(r'(?<=[.?!:;,])\s+',t);o=[];c=''
    for p in parts:
        if len(c)+len(p)<62:c=(c+' '+p).strip()
        else:
            if c:o.append(c)
            c=p
    return [x for x in o+[c] if x]
def film(name,lines,music,ttl,endc,endshot,endlen,tail=None):
    """lines: (vo id, caption text, italic/ref, gap before, [(clip,start,cx0,cx1,weight)])"""
    D=f'tmp_{name}';os.makedirs(D,exist_ok=True);t=0;segs=[];ov=[];nar=[]
    for i,(v,txt,ref,gap,shots) in enumerate(lines):
        L=dur(VO+v+'.wav');tot=gap+L+(.25 if i<len(lines)-1 else .6);tw=sum(s[4] for s in shots);s0=t
        for j,s in enumerate(shots):
            f=f'{D}/{len(segs):02d}.mp4';t+=seg(s[0],s[1],tot*s[4]/tw,s[2],s[3],f);segs.append(f)
        st=s0+gap;nar.append((VO+v+'.wav',st))
        if isinstance(txt,list):
            for c,a,b in txt:p=f'{D}/c{len(ov):02d}.png';cap(c).save(p);ov.append((p,st+a,st+b,0))
            continue
        cs=chunks(txt);n=sum(len(c) for c in cs);a=st
        for c in cs:
            b=a+L*len(c)/n;p=f'{D}/c{len(ov):02d}.png';cap(c,bool(ref),ref).save(p);ov.append((p,a,b+(.12 if c is cs[-1] else 0),0));a=b
    if ttl:
        p=f'{D}/title.png';title(*ttl[0]).save(p);ov.append((p,ttl[1],ttl[2],.4))
    f=f'{D}/{len(segs):02d}.mp4';e0=t;t+=seg(endshot[0],endshot[1],endlen,endshot[2],endshot[3],f);segs.append(f)
    if endc: p=f'{D}/end.png';endc.save(p);ov.append((p,e0+.15,t+1,.5))
    vis=t
    open(f'{D}/l.txt','w').write(''.join(f"file '{os.path.basename(s)}'\n" for s in segs))
    run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{D}/l.txt','-c','copy',f'{D}/v.mp4'])
    cmd=['ffmpeg','-v','error','-y','-i',f'{D}/v.mp4'];g=[];c='0:v';j=1
    for i,(p,a,b,fd) in enumerate(ov):
        cmd+=['-loop','1','-framerate','24','-t',f'{b-a:.3f}','-i',p];fd=fd or .12
        g.append(f'[{j}:v]format=rgba,fade=in:d={fd}:alpha=1,setpts=PTS+{a:.3f}/TB[o{i}];[{c}][o{i}]overlay=eof_action=pass:enable=\'between(t,{a:.3f},{b:.3f})\'[x{i}]');c=f'x{i}';j+=1
    g.append(f'[{c}]fade=in:d=0.3,fade=out:st={vis-.5:.3f}:d=0.5,format=yuv420p[vo]')
    for i,(f,a) in enumerate(nar):
        cmd+=['-i',f];g.append(f'[{j}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={int(a*1000)}:all=1[n{i}]');j+=1
    g.append(''.join(f'[n{i}]' for i in range(len(nar)))+f'amix=inputs={len(nar)}:normalize=0:duration=longest,loudnorm=I=-16.5:TP=-2:LRA=9,aresample=48000,apad=whole_dur={vis}[nar];[nar]asplit[na][nk]')
    pr=None
    for i,m in enumerate(music):
        cmd+=['-i',f'../{m}.wav'];g.append(f'[{j}:a]aresample=48000,aformat=channel_layouts=stereo[m{i}]');j+=1
        if pr is None:pr=f'm{i}'
        else:g.append(f'[{pr}][m{i}]acrossfade=d=3[k{i}]');pr=f'k{i}'
    g.append(f'[{pr}]atrim=0:{vis},volume=-4dB,afade=t=in:d=0.6,afade=t=out:st={vis-2.5}:d=2.5[mu];[mu][nk]sidechaincompress=threshold=0.03:ratio=5:attack=40:release=700[md];[na][md]amix=inputs=2:normalize=0:duration=first,atrim=0:{vis},alimiter=limit=0.89:level=0[ao]')
    open(f'{D}/g.txt','w').write(';\n'.join(g))
    out=f'../{name}.mp4'
    run(cmd+['-filter_complex_script',f'{D}/g.txt','-map','[vo]','-map','[ao]','-t',f'{vis}','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','160k','-movflags','+faststart',out]);print(name,round(vis,1),os.path.getsize(out)>>20,'MB',flush=True)

import cards as C, subprocess, json, sys, re
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920; P=lambda s:ImageFont.truetype(C.POPM,s); new=lambda:Image.new('RGBA',(W,H),(0,0,0,0))
import os; AO=os.environ.get('AO')
class Film:
    def __init__(s,k,E):
        s.k,s.E=k,E; s.T=[0]
        for e in E: s.T.append(round(s.T[-1]+round((e[2]-e[1])*24)/24,4))
        s.END=s.T[-1]; s.ov=[]; s.NAR=[]; s.AUD=[]
    def add(s,im,a,b,f=0): p=f'o{s.k}/{len(s.ov):02d}.png'; im.save(p); s.ov.append((p,a,b,f))
    def cap(s,lines,a,b,ital=False,ref=None):
        im=new(); f=C.lora(60) if ital else ImageFont.truetype(C.POP,54); y=1250-len(lines)*76; C.haze(im,y-90,1400,95)
        for l in lines:y=C.plain_line(im,l,f,y,C.CREAM,shadow=255)-6
        if ref:C.plain_line(im,ref,P(32),y+8,C.GOLD,track=6,shadow=255)
        s.add(im,a,b)
    def title(s,top,big,a,b,sz=128,y0=950):
        im=new();C.haze(im,y0-70,1420,120);y=C.plain_line(im,top,P(34),y0,C.CREAM,track=9);C.rule(im,y+22);y+=46
        for l in big:y=C.gold_line(im,l,C.lora(sz),y)-12
        s.add(im,a,b,.5)
    def end(s,name,a):
        im=new();C.haze(im,250,1360,60);y=C.plain_line(im,name,P(34),330,C.CREAM,track=8);C.rule(im,y+22);y+=48
        for l in ['Community','Covenant']:y=C.gold_line(im,l,C.lora(128),y)-12
        C.plain_line(im,'Read the Bible with us every day',P(38),y+20,C.CREAM);d=ImageDraw.Draw(im);f=ImageFont.truetype(C.POP,50)
        for x0,x1,t,c in [(130,430,'LIKE',(70,70,78,255)),(460,950,'SUBSCRIBE',(214,0,0,255))]:
            d.rounded_rectangle([x0,960,x1,1072],56,fill=c);w=d.textlength(t,font=f);d.text(((x0+x1-w)/2,982),t,font=f,fill='white')
        C.plain_line(im,'@CommunityCovenantApp',P(42),1112,C.CREAM);C.plain_line(im,'covenant.crispusmundo.com',P(36),1176,C.CREAM);s.add(im,a,s.END+1,.5)
    def render(s,music,out):
        cl=sorted({e[0] for e in s.E}|{a[0] for a in s.AUD}); cmd=['ffmpeg','-y','-v','error']; g=[]
        uses={}
        for e in s.E: uses[e[0]]=uses.get(e[0],0)+1
        for k in cl: cmd+=['-i',f'/home/claude/ydc/{k}.mp4']
        for k in cl:
            if uses.get(k): g.append(f'[{cl.index(k)}:v]split={uses[k]}'+''.join(f'[s{k}{i}]' for i in range(uses[k])))
        cnt={}
        for i,e in enumerate(s.E):
            k,a,b=e[:3]; L=s.T[i+1]-s.T[i]; c=cnt.get(k,0); cnt[k]=c+1; cr=''
            if len(e)>3: z,cx,cy=e[3]; w,h=int(720/z/2)*2,int(1280/z/2)*2; x=int(min(max(cx*720-w/2,0),720-w)); y=int(min(max(cy*1280-h/2,0),1280-h)); cr=f',crop={w}:{h}:{x}:{y}'
            g.append(f'[s{k}{c}]trim={a}:{a+L+.03},setpts=PTS-STARTPTS,fps=24,trim=end_frame={round(L*24)}{cr},scale=1080:1920:flags=lanczos,setsar=1[v{i}]')
        n=len(s.E); g.append(''.join(f'[v{i}]' for i in range(n))+f'concat=n={n}:v=1:a=0,unsharp=5:5:0.45:5:5:0,eq=contrast=1.04:saturation=1.07,colorbalance=rs=-0.02:bs=0.03:rh=0.03:bh=-0.02,format=yuv420p[c0]')
        au={}
        for a in s.AUD: au[a[0]]=au.get(a[0],0)+1
        for k in au: g.append(f'[{cl.index(k)}:a]asplit={au[k]}'+''.join(f'[q{k}{i}]' for i in range(au[k])))
        cnt={}
        for i,(k,a,b,at,v) in enumerate(s.AUD):
            c=cnt.get(k,0);cnt[k]=c+1
            g.append(f'[q{k}{c}]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.08,afade=t=out:st={b-a-.12}:d=0.12,volume={v},adelay={int(at*1000)}:all=1[z{i}]')
        g.append(''.join(f'[z{i}]' for i in range(len(s.AUD)))+f'amix=inputs={len(s.AUD)}:normalize=0:duration=longest,highpass=f=90,volume=7dB,alimiter=limit=0.8:level=0,apad=whole_dur={s.END}[amb]')
        j=len(cl)
        for i,(p,a,b,f) in enumerate(s.ov):
            if f: cmd+=['-loop','1','-framerate','24','-t',str(b-a),'-i',p]; g.append(f'[{j}:v]format=rgba,fade=in:d={f}:alpha=1'+('' if b>s.END else f',fade=out:st={b-a-f}:d={f}:alpha=1')+f',setpts=PTS+{a}/TB[o{i}]')
            else: cmd+=['-i',p]; g.append(f'[{j}:v]format=rgba[o{i}]')
            g.append(f"[c{i}][o{i}]overlay=0:0:enable='between(t,{a},{b})'"+(':eof_action=pass' if f else '')+f'[c{i+1}]'); j+=1
        g.append(f'[c{len(s.ov)}]fade=in:d=0.35,fade=out:st={s.END-.6}:d=0.6[vout]')
        for i,(f,t) in enumerate(s.NAR): cmd+=['-i',f]; g.append(f'[{j}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={int(t*1000)}:all=1[n{i}]'); j+=1
        g.append(''.join(f'[n{i}]' for i in range(len(s.NAR)))+f'amix=inputs={len(s.NAR)}:normalize=0:duration=longest,loudnorm=I=-17:TP=-2:LRA=9,aresample=48000,apad=whole_dur={s.END}[nar]')
        for i,(f,L,at,v,splice) in enumerate(music):
            cmd+=['-i',f'/home/claude/ydm/{f}.wav']; h=f'[{j}:a]aresample=48000,aformat=channel_layouts=stereo'
            if splice: g.append(h+f',asplit[p{i}][r{i}];[p{i}]atrim=0:15.8[pp{i}];[r{i}]atrim=19.6:29.9,asetpts=PTS-STARTPTS[rr{i}];[pp{i}][rr{i}]acrossfade=d=1.6[ms{i}]'); h=f'[ms{i}]anull'
            g.append(h+f',atrim=0:{L},volume={v}dB,afade=t=in:d={0.8 if at==0 else 2.5},afade=t=out:st={L-3}:d=3,adelay={int(at*1000)}:all=1[m{i}]'); j+=1
        g.append(''.join(f'[m{i}]' for i in range(len(music)))+f'amix=inputs={len(music)}:normalize=0:duration=longest,apad=whole_dur={s.END},atrim=0:{s.END}[mus]')
        g.append('[amb]asplit[am1][am2];[nar]asplit[na1][na2];[am2]highpass=f=200[k1];[na2][k1]amix=inputs=2:normalize=0[key];[mus][key]sidechaincompress=threshold=0.03:ratio=5:attack=40:release=600[mud]')
        g.append(f'[na1][am1][mud]amix=inputs=3:normalize=0:duration=first,atrim=0:{s.END},afade=t=out:st={s.END-1.5}:d=1.5,alimiter=limit=0.89:level=0[aout]')
        if AO:
            g=[x for x in g if not re.match(r'\[(\d+:v|s|v|c|o)',x)]
        open(f'g{s.k}.txt','w').write(re.sub(r'(?<![0-9])\.(?=[0-9])','0.',';\n'.join(g)))
        cmd+=['-filter_complex_script',f'g{s.k}.txt','-map','[vout]','-map','[aout]','-t',str(s.END),'-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',f'tmp{s.k}.mp4']
        if AO:
            i=cmd.index('-map'); cmd=cmd[:i]+['-map','[aout]','-t',str(s.END),'-c:a','pcm_s16le',f'ao{s.k}.wav']
            subprocess.run(cmd,check=True); subprocess.run(['ffmpeg','-y','-v','error','-i',out,'-i',f'ao{s.k}.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',f'tmp{s.k}.mp4'],check=True); subprocess.run(['mv',f'tmp{s.k}.mp4',out],check=True); return
        subprocess.run(cmd,check=True); subprocess.run(['mv',f'tmp{s.k}.mp4',out],check=True)
CTA='/home/claude/ydv/en_n6.wav'

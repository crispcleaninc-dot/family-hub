import cards as C, subprocess, json, sys
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920; new=lambda:Image.new('RGBA',(W,H),(0,0,0,0))
P=lambda s:ImageFont.truetype(C.POPM,s)
# ---- picture edit: clip, in, out
E=[('a',0,11.6),('b',.4,4.6),('b',5.5,9.8),('b',10.05,14.95),('c',10.9,19.8),('d',9.8,13.58),('d',13.68,16.03),
   ('a',9.95,11.75),('b',8.0,9.8),('b',13.15,14.95),('d',16.03,19.8),('e',0.1,3.08),('e',3.2,6.25),('e',6.34,9.9),('d',14.4,19.8)]
T=[0]
for _,i,o in E:T.append(round(T[-1]+round((o-i)*24)/24,4))
END=T[-1]; print([round(t,2) for t in T])
V='/home/claude/ydv/en_'; A=json.load(open('/home/claude/asr.json'))
# ---- narration: file, from, to, at
n2=T[5]-2.15; n3=n2+3.4; n4=n3+12.25; n5=T[11]+.7; n6=T[13]+1.1
NAR=[('n1',0,1.72,T[1]+1.5),('n1',1.72,2.52,T[2]+1.6),('n1',2.52,7.05,T[3]+.35),('n2',0,3.15,n2),('n3',0,12.05,n3),('n4',0,2.41,n4),('n5',0,4.92,n5),('n6',0,6.9,n6)]
print('nar',[(n,round(t,2)) for n,_,_,t in NAR],'end',END)
ov=[]  # (png,start,end,fade)
def add(im,s,e,f=0):
    p=f'o/{len(ov):02d}.png'; im.save(p); ov.append((p,s,e,f))
def cap(lines,s,e,ital=False,ref=None):
    im=new(); f=C.lora(60) if ital else ImageFont.truetype(C.POP,54); y=1250-len(lines)*76
    C.haze(im,y-90,1400,95)
    for l in lines:y=C.plain_line(im,l,f,y,C.CREAM,shadow=255)-6
    if ref:C.plain_line(im,ref,P(32),y+8,C.GOLD,track=6,shadow=255)
    add(im,s,e)
# title
im=new();C.haze(im,880,1420,120)
y=C.plain_line(im,'A WISDOM REEL FILM',P(34),950,C.CREAM,track=9);C.rule(im,y+22);y+=46
for l in ['You Did It','Unto Him']:y=C.gold_line(im,l,C.lora(140),y)-14
add(im,.5,4.4,.6)
cap(["You don't have to do that."],5.25,6.75); cap(["Eat while it's hot."],7.2,8.4)
a,b,c=NAR[0][3],NAR[1][3],NAR[2][3]
cap(['Jesus said every meal,'],a,a+1.9);cap(['every visit,'],b,b+1.3)
cap(['every coat given to the','least person'],c,c+2.4);cap(['counts as done for Him.'],c+2.4,c+4.6)
d=T[4]-10.9; cap(["You're the first person","who looked me in the face","all day."],d+14.8,d+17.65)
cap(['Charity is how we serve','Jesus face to face.'],n2,n2+3.25)
R='MATTHEW 25:40  KJV'
for s,e,l in [(0,3.6,['And the King shall answer','and say unto them,']),(3.6,5.5,['Verily I say unto you,']),(5.5,7.95,['Inasmuch as ye have done it']),(7.95,10.5,['unto one of the least','of these my brethren,']),(10.5,14.6,['ye have done it unto me.'])]:cap(l,n3+s,n3+e,True,R)
im=new();C.haze(im,820,1420,125);y=C.plain_line(im,'THINK ON THIS',P(36),900,C.CREAM,track=12);C.rule(im,y+20);y+=42
for l in ['Who is the least of','these that God has','put near you?']:y=C.gold_line(im,l,C.lora(84),y)-6
add(im,n5+.1,T[13]+.9,.4)
cap(['Tell me in the comments.'],n6,n6+2.3)
# end card
im=new();C.haze(im,250,1360,60)
y=C.plain_line(im,'YOU DID IT UNTO HIM',P(36),330,C.CREAM,track=10);C.rule(im,y+22);y+=48
for l in ['Community','Covenant']:y=C.gold_line(im,l,C.lora(128),y)-12
C.plain_line(im,'Read the Bible with us every day',P(38),y+20,C.CREAM)
dr=ImageDraw.Draw(im);f=ImageFont.truetype(C.POP,50)
for x0,x1,t,col in [(130,430,'LIKE',(70,70,78,255)),(460,950,'SUBSCRIBE',(214,0,0,255))]:
    dr.rounded_rectangle([x0,960,x1,1072],56,fill=col);w=dr.textlength(t,font=f);dr.text(((x0+x1-w)/2,982),t,font=f,fill='white')
C.plain_line(im,'@CommunityCovenantApp',P(42),1112,C.CREAM);C.plain_line(im,'covenant.crispusmundo.com',P(36),1176,C.CREAM)
add(im,T[14]+.15,END+1,.5)
# ---- graph
cl='abcde'; cmd=['ffmpeg','-y','-v','error']
for k in cl:cmd+=['-i',f'/home/claude/ydc/{k}.mp4']
g=[]; n=len(E)
for i,(k,s,e) in enumerate(E):
    k=cl.index(k); L=T[i+1]-T[i]
    g.append(f'[{k}:v]trim={s}:{s+L+.03},setpts=PTS-STARTPTS,fps=24,trim=end_frame={round(L*24)}[v{i}]')
    vol=0 if i in(7,8,9) or i==14 else {'a':1.0,'c':1.0}.get(E[i][0],.5)
    g.append(f'[{k}:a]atrim={s}:{s+L},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={L},afade=t=in:d=0.06,afade=t=out:st={L-.08}:d=0.08,volume={vol}[a{i}]')
g.append(''.join(f'[v{i}]' for i in range(n))+f'concat=n={n}:v=1:a=0,scale=1080:1920:flags=lanczos,unsharp=5:5:0.45:5:5:0,eq=contrast=1.04:saturation=1.07,colorbalance=rs=-0.02:bs=0.03:rh=0.03:bh=-0.02,format=yuv420p[c0]')
g.append(''.join(f'[a{i}]' for i in range(n))+f'concat=n={n}:v=0:a=1,highpass=f=90[amb]')
j=len(cl)
for i,(p,s,e,f) in enumerate(ov):
    if f: cmd+=['-loop','1','-framerate','24','-t',str(e-s),'-i',p]; g.append(f'[{j}:v]format=rgba,fade=in:d={f}:alpha=1'+('' if e>END else f',fade=out:st={e-s-f}:d={f}:alpha=1')+f',setpts=PTS+{s}/TB[o{i}]')
    else: cmd+=['-i',p]; g.append(f'[{j}:v]format=rgba[o{i}]')
    g.append(f"[c{i}][o{i}]overlay=0:0:enable='between(t,{s},{e})'"+(':eof_action=pass' if f else '')+f'[c{i+1}]'); j+=1
g.append(f'[c{len(ov)}]fade=in:d=0.35,fade=out:st={END-.6}:d=0.6[vout]')
ns=[]
for i,(f,s,e,t) in enumerate(NAR):
    cmd+=['-i',V+f+'.wav']; g.append(f'[{j}:a]atrim={s}:{e},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.012,afade=t=out:st={e-s-.03}:d=0.03,adelay={int(t*1000)}:all=1[n{i}]'); ns.append(f'[n{i}]'); j+=1
g.append(''.join(ns)+f'amix=inputs={len(ns)}:normalize=0:duration=longest,loudnorm=I=-17:TP=-2:LRA=9,aresample=48000,apad=whole_dur={END}[nar]')
m='/home/claude/ydm/'; cmd+=['-i',m+'cs6.wav','-i',m+'cs3.wav','-i',m+'cs6.wav']
g.append(f'[{j}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:17,volume=6dB,afade=t=in:d=0.8,afade=t=out:st=14:d=3[m0]')
g.append(f'[{j+1}:a]aresample=48000,aformat=channel_layouts=stereo,volume=7dB,afade=t=in:d=2,afade=t=out:st=26:d=3.5,adelay=13800:all=1[m1]')
g.append(f'[{j+2}:a]aresample=48000,aformat=channel_layouts=stereo,asplit[p][q];[p]atrim=0:15.8[p1];[q]atrim=19.6:29.9,asetpts=PTS-STARTPTS[q1];[p1][q1]acrossfade=d=1.6,volume=6dB,afade=t=in:d=2.5,adelay=40300:all=1[m2]')
g.append(f'[m0][m1][m2]amix=inputs=3:normalize=0:duration=longest,apad=whole_dur={END},atrim=0:{END}[mus]')
g.append('[amb]volume=7dB,alimiter=limit=0.8:level=0,asplit[am1][am2];[nar]asplit[na1][na2];[am2]highpass=f=200[k1];[na2][k1]amix=inputs=2:normalize=0[key];[mus][key]sidechaincompress=threshold=0.03:ratio=5:attack=40:release=600[mud]')
g.append(f'[na1][am1][mud]amix=inputs=3:normalize=0:duration=first,atrim=0:{END},afade=t=out:st={END-1.5}:d=1.5,alimiter=limit=0.89:level=0[aout]')
json.dump({'T':T,'END':END,'NAR':NAR},open('tl.json','w'))
import re
open('g.txt','w').write(re.sub(r'(?<![0-9])\.(?=[0-9])','0.',';\n'.join(g)))
if sys.argv[1:]==['a']: cmd+=['-filter_complex',';'.join(g),'-map','[aout]','-map','[vout]','-frames:v','1','x.jpg']
cmd+=['-filter_complex_script','g.txt','-map','[vout]','-map','[aout]','-t',str(END),'-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','tmp.mp4']
json.dump(cmd,open('cmd.json','w'))

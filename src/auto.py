import sys,json,os,wave,re,unicodedata; sys.path.insert(0,'/home/claude/ml')
from fb import *; import fb
from text import T as TX,CTA as CTX
LBL={'en':('A WISDOM REEL FILM','THINK ON THIS','Read the Bible with us every day','LIKE','SUBSCRIBE'),
'es':('UNA PELÍCULA WISDOM REEL','PIENSA EN ESTO','Lee la Biblia con nosotros cada día','ME GUSTA','SUSCRÍBETE'),
'fr':('UN FILM WISDOM REEL','PENSEZ-Y','Lisez la Bible avec nous chaque jour',"J'AIME","S'ABONNER"),
'sw':('FILAMU YA WISDOM REEL','FIKIRI JUU YA HILI','Soma Biblia pamoja nasi kila siku','PENDA','JISAJILI')}
CTXT=dict(CTX,en=['Tell me in the comments.','Then like, subscribe, and read with us in the Community Covenant app.'])
def dur(f): w=wave.open(f); return w.getnframes()/w.getframerate()
nz=lambda s:len(re.sub(r'[\W_]','',s))
def chunks(txt,words,L):
    tot=sum(nz(c) for c in txt); W=[(a,b,nz(w)) for a,b,w in words] or [(0,L,1)]; tw=sum(w for *_,w in W) or 1; out=[]; c=0
    def at(fr,start):
        x=0
        for a,b,w in W:
            f0,f1=x/tw,(x+w)/tw
            if fr<f1-1e-6 or (not start and fr<=f1+1e-6):
                if start: return a if fr-f0<(f1-f0)*.6 else b
                return b
            x+=w
        return W[-1][1]
    st=[]
    for t in txt: st.append(at(c/tot,True)); c+=nz(t)
    return st+[W[-1][1]]
class Auto(Film):
    def fitcap(s,lines,a,b,ital=False,ref=None):
        fp,sz=(None,60) if ital else (C.POP,54); d=ImageDraw.Draw(new())
        full=C.lora(60) if ital else ImageFont.truetype(C.POP,54); LL=[]
        for l in lines:
            if d.textlength(l,font=full)>1010 and len(lines)<3:
                sp=[m.start() for m in re.finditer(' ',l)]; m=min(sp,key=lambda q:abs(q-len(l)/2)-(9 if l[q-1] in ',;:' else 0)); LL+=[l[:m],l[m+1:]]
            else: LL.append(l)
        lines=LL
        mk=lambda z:C.lora(z) if ital else ImageFont.truetype(fp,z)
        while max(d.textlength(l,font=mk(sz)) for l in lines)>940: sz-=2
        im=new();y=1250-len(lines)*76;C.haze(im,y-90,1400,95)
        for l in lines:y=C.plain_line(im,l,mk(sz),y,C.CREAM,shadow=255)-6
        if ref:C.plain_line(im,ref,P(32),y+8,C.GOLD,track=6,shadow=255)
        s.add(im,a,b)
    def fittitle(s,top,big,a,b,sz):
        d=ImageDraw.Draw(new())
        while max(d.textlength(l,font=C.lora(sz)) for l in big)>940: sz-=2
        s.title(top,big,a,b,sz,950 if len(big)<3 else 1330-len(big)*int(sz*1.35)-60)
    def endcard(s,name,a,lab):
        im=new();C.haze(im,250,1360,60);y=C.plain_line(im,name,P(34 if len(name)<30 else 28),330,C.CREAM,track=6);C.rule(im,y+22);y+=48
        for l in ['Community','Covenant']:y=C.gold_line(im,l,C.lora(128),y)-12
        C.plain_line(im,lab[2],P(38),y+20,C.CREAM);d=ImageDraw.Draw(im)
        for x0,x1,t,c in [(120,450,lab[3],(70,70,78,255)),(480,960,lab[4],(214,0,0,255))]:
            z=50
            while d.textlength(t,font=ImageFont.truetype(C.POP,z))>x1-x0-60:z-=2
            f=ImageFont.truetype(C.POP,z);d.rounded_rectangle([x0,960,x1,1072],56,fill=c);w=d.textlength(t,font=f);d.text(((x0+x1-w)/2,1016-z*.68),t,font=f,fill='white')
        C.plain_line(im,'@CommunityCovenantApp',P(42),1112,C.CREAM);C.plain_line(im,'covenant.crispusmundo.com',P(36),1176,C.CREAM);s.add(im,a,s.END+1,.5)
def make(k,film,lang,secs,out,wavs,words,amb=()):
    """secs: dict(shots,say=[(key,gap or '@abs')],fixed,tail,min,title,cuts)"""
    X=dict(TX[film][lang]);X['cta']=CTXT[lang];lab=LBL[lang];E=[];say={};t=0;prev=0;marks=[]
    for S in secs:
        t0=t;marks.append(t0);endt=0
        for key,g in S.get('say',[]):
            at=t0+float(g[1:]) if isinstance(g,str) else max(prev+g,t0+.25); at=max(at,prev+.2) if say else at
            say[key]=at; prev=at+words[key][-1][1] if words.get(key) else at+dur(wavs[key]); endt=prev
        sh=[list(x) for x in S['shots']]
        if S.get('fixed'): sel=sh
        else:
            need=max(endt+S.get('tail',.35)-t0,S.get('min',0))
            if S.get('cuts'):
                q=S['cuts'];c=[say[q]+x for x in chunks(X[q],words[q],0)];b=[t0]+c[1:-1]+[t0+need]
                sel=[]
                for i,x in enumerate(sh[:len(b)-1]):
                    d=b[i+1]-b[i]
                    if d>x[2]-x[1]+.05: print('  SHORT cut',film,lang,i,round(d,2),x[2]-x[1])
                    x[2]=x[1]+d; sel.append(x)
            else:
                sel=[];tot=0
                for x in sh:
                    if tot>=need-.02:break
                    sel.append(x);tot+=x[2]-x[1]
                if tot<need-.02: print('  SHORT',film,lang,'need',round(need,2),'have',round(tot,2))
                elif tot>need:
                    f=need/tot
                    for x in sel: x[2]=x[1]+(x[2]-x[1])*f
        for x in sel: E.append(tuple(x)); t+=round((x[2]-x[1])*24)/24
    F=Auto(k,E);os.makedirs(f'o{k}',exist_ok=True)
    F.NAR=[(wavs[q],a) for q,a in say.items()]
    for q,a in say.items():
        L=X[q];c=[a+x for x in chunks(L,words[q],dur(wavs[q]))]
        if q=='q':
            i=marks[[('q' in [z[0] for z in S.get('say',[])]) for S in secs].index(True)]
            F.fittitle(lab[1],[l for l in L[1:]],max(i+.05,a-.1),say['cta']-.15,86)
        elif q=='r': pass
        elif q=='cta': F.fitcap([L[0]],c[0],c[1])
        else:
            ver=q[0]=='v'; j=0
            while j<len(L):
                n=2 if j+1<len(L) and (len(L[j])+len(L[j+1])<62) and c[min(j+2,len(L))]-c[j]<5.2 and (film,q) not in {('f4','n1'),('f4','n2'),('f5','n3'),('f5','n4')} else 1
                e=c[j+n] if j+n<len(L) else c[-1]+(.35 if not ver else .3)
                if ver and j+n>=len(L) and q in('v','v2'): e=say['r']+words['r'][-1][1]+.05
                F.fitcap(L[j:j+n],c[j],e,ver,X['ref'] if ver else None); j+=n
    F.fittitle(lab[0],X['title'],*secs[0]['title'])
    ce=say['cta']+chunks(X['cta'],words['cta'],0)[1]
    F.endcard(' '.join(X['title']).upper(),ce+.1,lab)
    # sound of the scene under the voice
    for i,e in enumerate(E):
        if e[0][0]=='L':continue
        a0=F.T[i]; seg=[(e[1],e[2])]
        for (c,x,y) in SPEECH:
            if c==e[0] and not(lang=='en' and film!='f4' and film!='f5'):
                seg=[z for (p,q_) in seg for z in ((p,min(q_,x)),(max(p,y),q_)) if z[1]-z[0]>.4]
        for p,q_ in seg: F.AUD.append((e[0],p,q_,a0+p-e[1],.35))
    m=[];p=0;i=0;cy=[('cs6',17,0),('cs3',26,0),('cs6',24.4,1),('cs3',26,0),('cs6',17,0)]
    while p<F.END-6 and i<5:
        f,L,sp=cy[i];m.append((f,min(L,F.END-p+.2),p,6,sp));p+=L-3;i+=1
    print(film,lang,'END',round(F.END,2),{q:round(a,2) for q,a in say.items()},'shots',len(E))
    F.render(m,out);return F
SPEECH=[('a',5.1,8.4),('c',0,3.4),('c',14.7,17.7),('f2a',3.0,5.1),('f2a',6.9,9.2),('f2b',0,4.2),('f2b',12.0,14.8),('b',5.2,7.0)]
Z=lambda c,a,b,z,x,y:(c,a,b,(z,x,y))
SECS={
'f1':[dict(shots=[('a',0,11.6)],fixed=1,say=[('d1','@5.25'),('d2','@7.2')],title=(.5,4.4,132)),
 dict(shots=[('b',.4,4.6)],say=[('n1a','@1.0')],tail=.3),dict(shots=[('b',5.5,9.8)],say=[('n1b','@.9')],min=3.4),dict(shots=[('b',10.05,14.95),Z('b',.4,3,1.4,.6,.4)],say=[('n1c','@.3')]),
 dict(shots=[('c',10.9,19.8)],fixed=1,say=[('d3','@3.9')]),
 dict(shots=[('d',9.8,13.58),('d',13.68,16.03),('a',9.95,11.75),('b',8.0,9.8),('b',13.15,14.95),('d',16.03,19.8),Z('c',15,19.6,1.4,.7,.4),Z('b',.5,4.5,1.35,.5,.45)],say=[('n2',.2),('v',.7),('r',.35)]),
 dict(shots=[('e',.1,3.08),('e',3.2,6.25),('e',6.34,9.9)],say=[('q',.6)],tail=.5),
 dict(shots=[Z('b',.4,4.4,1.3,.5,.45),('d',13.7,19.8)],say=[('cta',.5)],tail=1.3)],
'f2':[dict(shots=[('f2a',0,9.7)],fixed=1,say=[('d1','@3.1'),('d2','@7.0')],title=(.25,2.95,112)),
 dict(shots=[('f2a',9.7,14.9),Z('f2a',12.3,14.9,1.5,.8,.66)],say=[('n1',.3)],tail=.5),
 dict(shots=[('f2b',10,13.88)],fixed=1,say=[('d3','@1.9')]),
 dict(shots=[('f2b',16.1,19.8),Z('f2a',12.3,14.9,1.5,.8,.66),Z('f2a',4.8,7.2,1.5,.28,.4),Z('f2a',7.0,9.7,1.5,.75,.35),Z('f2a',9.7,13.2,1.3,.7,.45),('b',.4,3.6),('b',10.05,13.6),Z('f2b',16.1,19.8,1.45,.3,.55),('a',8.6,11.6)],say=[('n2',.4),('v1',.7),('v2',.1),('r',.3)]),
 dict(shots=[('b',5.5,9.8),('e',.1,3.08)],say=[('q',.6)],tail=.5),
 dict(shots=[('d',9.8,13.58),('d',13.68,19.8)],say=[('cta',.5)],tail=1.3)],
'f3':[dict(shots=[('f3b',0,15.3),('f3c',12.05,14.8),('f3c',9.85,11.9)],say=[('n1','@6.2'),('n2',.35),('n3',.35)],tail=.5,title=(.4,4.3,128)),
 dict(shots=[('f3b',15.42,19.8),Z('f3b',7,9.9,1.5,.45,.35),('f3c',9.85,11.9),Z('f3b',1.4,5.1,1.4,.6,.4),Z('f3b',17.5,19.8,1.45,.3,.42),('f3c',12.05,14.8)],say=[('v',.3),('r',.35)]),
 dict(shots=[('a',8.6,11.6),('b',10.05,14.0)],say=[('q',.6)],tail=.5),
 dict(shots=[Z('f3c',12.05,14.8,1.35,.55,.45),('f3b',9.9,15.3),('f3c',2.0,5.5)],say=[('cta',.5)],tail=1.3)],
'f4':[dict(shots=[('c',10.7,14.6),('e',3.2,6.25),('e',6.34,9.9)],say=[('n1','@4.2')],tail=.4,title=(.3,4.0,112)),
 dict(shots=[('b',.4,4.9),('e',3.4,6.25),('e',.1,3.1),('b',5.4,9.9)],cuts='n2',say=[('n2',.4)],tail=.6),
 dict(shots=[('f2b',16.1,19.8),('b',10.05,14.95),('d',10.6,13.58),('a',9.95,11.75),Z('e',7.9,9.9,1.35,.45,.45),Z('b',7.5,9.9,1.4,.6,.45)],say=[('v',.3),('r',.35)]),
 dict(shots=[('c',16.4,19.8),('a',3.0,5.0),Z('f2b',16.1,19.8,1.4,.7,.5)],say=[('q',.6)],tail=.5),
 dict(shots=[('b',.4,4.6),('d',13.68,19.8)],say=[('cta',.5)],tail=1.3)],
'f5':[dict(shots=[('L03',0,4.4),('L09',0,4.4)],say=[('n1','@3.4')],tail=.3,title=(.3,3.3,132)),
 dict(shots=[('L08',0,4.4),('L02',0,1.6)],say=[('n2',.4)],tail=.3),
 dict(shots=[('L02',.0,4.4),Z('L08',1.6,4.4,1.45,.5,.4),Z('L09',.3,4.3,1.35,.65,.65),('L11',0,4.4)],say=[('v',.3),('r',.35)]),
 dict(shots=[('e',6.34,8.6),('a',0,3.4),('a',8.6,11.6)],say=[('n3',.4)],tail=.4),
 dict(shots=[('e',3.2,6.25),('e',.1,3.08),('c',12.2,14.6),('c',17.8,19.8)],say=[('n4',.3)],tail=.5),
 dict(shots=[Z('f2a',12.3,14.9,1.3,.6,.55),('b',5.5,9.8),('f2b',11.5,12.0)],say=[('q',.5)],tail=.5),
 dict(shots=[('f2b',16.1,19.8),('d',13.68,19.8)],say=[('cta',.5)],tail=1.3)]}
OUT={'f1':'You_Did_It_Unto_Him','f2':'Dont_Just_Say_Be_Blessed','f3':'The_Widows_Two_Coins','f4':'Charity_Has_Hands_And_Feet','f5':'That_Nothing_Be_Lost'}

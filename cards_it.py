from PIL import Image, ImageDraw, ImageFont
GOLD=(212,170,84); CREAM=(248,236,210)
SB="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"; SR="/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"; SI="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf"
logo=Image.open("/tmp/cc/icons/icon-512.png").convert("RGBA")
def circ(im,d):
    im=im.resize((d,d),Image.LANCZOS); m=Image.new("L",(d,d),0); ImageDraw.Draw(m).ellipse((4,4,d-4,d-4),fill=255)
    o=Image.new("RGBA",(d,d),(0,0,0,0)); o.paste(im,(0,0),m); return o
def wrap(d,t,f,maxw):
    out=[];cur=""
    for w in t.split():
        s=(cur+" "+w).strip()
        if d.textlength(s,font=f)<=maxw: cur=s
        else: out.append(cur); cur=w
    out.append(cur); return out
def overlay(W,H,name,sub):
    ov=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    for i in range(170): d.line([(0,i),(W,i)],fill=(8,6,16,int(150*(1-i/170))))
    for i in range(140): d.line([(0,H-i),(W,H-i)],fill=(8,6,16,int(140*(1-i/140))))
    s=1 if W>H else 1.0
    ov.alpha_composite(circ(logo,90),(40,36))
    d.text((146,40),"IN TRANSITION",font=ImageFont.truetype(SB,44),fill=GOLD+(255,))
    d.text((148,94),sub,font=ImageFont.truetype(SI,25),fill=CREAM+(255,))
    ov.save(name)
def card(name,W,H,head,body,ref=None,fb=44,bw=None,low=False):
    bw=bw or int(W*0.74)
    c=Image.new("RGBA",(W,H),(0,0,0,0)); cd=ImageDraw.Draw(c)
    fh=ImageFont.truetype(SB,32); fbd=ImageFont.truetype(SI,fb); fr=ImageFont.truetype(SR,30)
    lines=[]
    for para in body.split("\n"): lines+=wrap(cd,para,fbd,bw-110)
    h=56+(fh.size+22 if head else 0)+len(lines)*(fbd.size+14)+(fr.size+20 if ref else 0)+26
    y=(H-h-170) if low else (H-h)//2+40
    x0=(W-bw)//2
    cd.rounded_rectangle((x0,y,x0+bw,y+h),radius=28,fill=(18,12,32,190),outline=GOLD+(230,),width=3)
    yy=y+38
    if head: cd.text(((W-cd.textlength(head,font=fh))/2,yy),head,font=fh,fill=GOLD+(255,)); yy+=fh.size+22
    for l in lines: cd.text(((W-cd.textlength(l,font=fbd))/2,yy),l,font=fbd,fill=CREAM+(255,)); yy+=fbd.size+14
    if ref: cd.text(((W-cd.textlength(ref,font=fr))/2,yy+4),ref,font=fr,fill=GOLD+(255,))
    c.save(name)

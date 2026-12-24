import cv2,numpy as np,subprocess,sys,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
sys.path.insert(0,'/home/claude/build'); import cards
S=720;W,H=1080,1920;FPS=30
def hmap(back=False):
    k=2;n=S*k;im=Image.new('L',(n,n),0);d=ImageDraw.Draw(im);c=n/2;u=n/200
    def ring(r,w,v): d.ellipse([c-r*u-w*u/2,c-r*u-w*u/2,c+r*u+w*u/2,c+r*u+w*u/2],outline=v,width=int(w*u))
    d.ellipse([0,0,n,n],fill=70); ring(95.5,8,230)
    for i in range(72):
        a=i*math.pi/36;x,y=c+85*u*math.cos(a),c+85*u*math.sin(a);r=1.7*u;d.ellipse([x-r,y-r,x+r,y+r],fill=200)
    ring(77,1.2,150)
    f=ImageFont.truetype('cz7.ttf',int(11.5*u)); txt='CRISPUS MUNDO  ·  GIVE TO CAESAR  ·  ' if not back else 'WHAT BELONGS TO CAESAR  ·  MARK 12:17  ·  '
    R=69*u; tot=sum(d.textlength(ch,font=f)+1.2*u for ch in txt); sc=2*math.pi*R/tot; a=-math.pi/2-math.pi*.62
    for ch in txt:
        w=(d.textlength(ch,font=f)+1.2*u)*sc; a+=w/2/R; t=Image.new('L',(int(24*u),int(24*u)),0); ImageDraw.Draw(t).text((12*u,12*u),ch,font=f,fill=215,anchor='mm')
        t=t.rotate(-math.degrees(a)-90,resample=Image.BICUBIC); im.paste(215,(int(c+R*math.cos(a)-12*u),int(c+R*math.sin(a)-12*u)),t); a+=w/2/R
    ring(60,1.6,170)
    for rx,ry in((56,56),(40,56),(21,56)): d.ellipse([c-rx*u,c-ry*u,c+rx*u,c+ry*u],outline=125,width=int(1.3*u))
    for yy in(-34,-17,0,17,34):
        hw=math.sqrt(56**2-yy**2); d.line([c-hw*u,c+yy*u,c+hw*u,c+yy*u],fill=125,width=int(1.2*u))
    d.line([c,c-56*u,c,c+56*u],fill=125,width=int(1.2*u))
    f=ImageFont.truetype('cz9.ttf',int(46*u))
    m=Image.new('L',(n,n),0);md=ImageDraw.Draw(m); md.text((c,c-6*u),'CM',font=f,fill=255,anchor='mm',stroke_width=int(1.1*u),stroke_fill=255)
    md.rectangle([c-1.7*u,c+17*u,c+1.7*u,c+43*u],fill=255); md.rectangle([c-9*u,c+24*u,c+9*u,c+27.4*u],fill=255)
    halo=m.filter(ImageFilter.MaxFilter(25)); im.paste(72,(0,0),halo); im.paste(240,(0,0),m)
    a=np.asarray(im.resize((S,S),Image.LANCZOS)).astype(np.float32)
    a=.55*cv2.GaussianBlur(a,(0,0),1.3)+.45*cv2.GaussianBlur(a,(0,0),3.2)
    rng=np.random.default_rng(3); a+=cv2.GaussianBlur(rng.normal(0,1,(S,S)).astype(np.float32),(0,0),5)*14
    return a
def nm(h):
    gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8;k=.16
    nx,ny=-gx*k,-gy*k;l=np.sqrt(nx*nx+ny*ny+1);return nx/l,ny/l,1/l
F=[(nm(h),h) for h in(hmap(),hmap(True))]
yy,xx=np.mgrid[0:S,0:S].astype(np.float32);rr=np.hypot(xx-S/2+.5,yy-S/2+.5);disk=np.clip(S/2-1-rr,0,1)
dark,mid,hi=np.array([58,34,8.]),np.array([201,150,58.]),np.array([255,240,196.])
def ramp(v):
    v=np.clip(v,0,1)[...,None]; return np.where(v<.55,dark+(mid-dark)*(v/.55),mid+(hi-mid)*((v-.55)/.45)).astype(np.float32)
def shade(th,sweep):
    side=0 if math.cos(th)>=0 else 1; (nx,ny,nz),h=F[side]; s=math.sin(th);c=abs(math.cos(th)); s=s if side==0 else -s
    wx=nx*c+nz*s; wz=-nx*s+nz*c; wy=ny
    rx,ry,rz=2*wz*wx,2*wz*wy,2*wz*wz-1
    v=.30+.42*np.clip(-.45*rx-.62*ry+.55*rz,0,1)+.55*np.exp(-((rx+.42)**2+(ry+.50)**2)/.10)+.28*np.exp(-((rx-.55)**2+(ry-.1)**2)/.05)
    v+=(h-125)/255*.46
    v+=.05*np.sin(xx/S*5+yy/S*3+th*2)
    if sweep is not None: v+=.55*np.exp(-(((xx+.45*yy)/S-sweep)**2)/.006)
    return ramp(v)
def draw(fr,cx,cy,R,th,sweep=None):
    img=shade(th,sweep);cs=math.cos(th);sn=math.sin(th);w=max(abs(cs),.012);T=.085*R
    # edge: stack of ellipses from back to front
    off=T*abs(sn);dr=1 if sn>0 else -1
    if math.cos(th)<0: dr=-dr
    M=lambda ox:np.float32([[2*R*w/S,0,cx+ox-R*w],[0,2*R/S,cy-R]])
    if off>.6:
        el=np.zeros(fr.shape[:2],np.uint8);cv2.rectangle(el,(int(cx-off/2),int(cy-R)),(int(cx+off/2),int(cy+R)),0,-1)
        for o in np.linspace(-off/2,off/2,max(2,int(off/2)+2)): cv2.ellipse(el,(int((cx+o)*16),int(cy*16)),(int(R*w*16),int(R*16)),0,0,360,255,-1,cv2.LINE_AA,4)
        ys=np.arange(fr.shape[0],dtype=np.float32);q=np.clip((ys-cy)/R,-1,1);ph=np.arcsin(q);reed=.5+.5*np.sin(ph*170);v=.20+.45*reed*np.cos(ph)+.25*np.exp(-((q+.45)**2)/.05)
        ed=ramp(np.repeat(v[:,None],fr.shape[1],1).astype(np.float32)); a=el[...,None]/255.; fr[:]=fr*(1-a)+ed*a
    m=M(dr*off/2);kw=dict(flags=cv2.INTER_AREA if w<.5 else cv2.INTER_LINEAR)
    p=cv2.warpAffine(img,m,(W,H),**kw);a=cv2.warpAffine(disk.astype(np.float32),m,(W,H),**kw)[...,None]; fr[:]=fr*(1-a)+p*a
def txt(fn):
    im=Image.new('RGBA',(W,H),(0,0,0,0));fn(im);return np.asarray(im).astype(np.float32)
CZ=lambda s,f='cz9':ImageFont.truetype(f'/home/claude/coin/{f}.ttf',s)
def main(bg,dur,t_line2,out,only=None):
    N=round(dur*FPS); cap=[]
    raw=subprocess.run(['ffmpeg','-v','error','-ss','0.2','-i',bg,'-vf',f"setpts=2.2*PTS,minterpolate=fps=30:mi_mode=blend,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=9,colorbalance=rm=.10:bm=-.12:rh=.06:bh=-.10,eq=gamma=1.25:saturation=1.15",'-frames:v',str(N),'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    B=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3); print('bg',len(B),N)
    g=np.exp(-(((np.mgrid[0:H,0:W][1]-540)/430.)**2+((np.mgrid[0:H,0:W][0]-560)/430.)**2)).astype(np.float32)[...,None]
    sh=np.clip(np.interp(np.arange(H),[840,980,1300,1450],[0,1,1,0]),0,1).astype(np.float32)[:,None,None]*.55
    def l1(im): y=cards.gold_line(im,'GIVE TO CAESAR',CZ(104),965); cards.gold_line(im,'WHAT BELONGS TO CAESAR',CZ(62),y+6)
    def l2(im): cards.plain_line(im,'And give to God what belongs to God.',ImageFont.truetype('/home/claude/coin/cgi.ttf',56),1205,(255,248,226))
    def l3(im): cards.plain_line(im,'FAITH AND FINANCE  ·  CRISPUS MUNDO',CZ(30,'cz7'),1296,(255,240,205))
    Tx=[(txt(l1),.95),(txt(l2),t_line2),(txt(l3),t_line2+.5)]
    enc=['-c:v','libx264','-crf','18','-preset','fast','-maxrate','14M','-bufsize','28M','-profile:v','high','-level','4.0','-pix_fmt','yuv420p','-r','30','-video_track_timescale','15360']
    p=None if only else subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-',*enc,out],stdin=subprocess.PIPE)
    for i in range(N):
        if only and i not in only: continue
        t=i/FPS; fr=B[min(i,len(B)-1)].astype(np.float32); fr+=(255-fr)*g*.35*np.float32([1,.86,.55]); fr*=1-sh
        e=min(1,t/1.55);k=1-(1-e)**3; th=(1-k)*(-6*math.pi)+ (0.16*math.sin((t-1.55)*1.5) if t>1.55 else 0)
        cy=560-(1-min(1,t/.7))**2*1000 - (abs(math.sin((t-.7)*math.pi/.45))*46*math.exp(-(t-.7)*3.2) if t>.7 else 0)
        R=322*(.92+.08*k)
        s=np.zeros((H//8,W//8),np.float32); cv2.ellipse(s,(int(540/8),int((cy+R*.12)/8)),(int(R*max(abs(math.cos(th)),.1)/8),int(R/8)),0,0,360,1,-1); s=cv2.resize(cv2.GaussianBlur(s,(0,0),6),(W,H))[...,None]; fr*=1-.5*s
        sw=(t-1.75)/.8*2.0-.3 if 1.75<t<2.7 else None
        draw(fr,540,cy,R,th,sw)
        for a,t0 in Tx:
            o=np.clip((t-t0)/.3,0,1)
            if o>0: al=a[...,3:]/255*o; fr=fr*(1-al)+a[...,:3]*al
        f8=np.clip(fr,0,255).astype(np.uint8)
        if only: Image.fromarray(f8).resize((360,640),Image.LANCZOS).save(f'/tmp/k_{i}.png')
        else: p.stdin.write(f8.tobytes())
    if p: p.stdin.close();p.wait()
if __name__=='__main__':
    bg='/home/claude/ffo/f1_%s.mp4'%sys.argv[1]
    if sys.argv[2]=='test': main(bg,5.6,3.0,'x',[6,18,27,34,66,150]); subprocess.run('cd /tmp; python3 -c "\nfrom PIL import Image\nS=Image.new(\'RGB\',(2160,640))\nfor j,i in enumerate([6,18,27,34,66,150]): S.paste(Image.open(f\'/tmp/k_{i}.png\'),(j*360,0))\nS.save(\'/tmp/k.jpg\')"',shell=True)
    else: main(bg,float(sys.argv[3]),float(sys.argv[4]),'tag_v.mp4')

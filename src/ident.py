from bld import *; import numpy as np, cv2
NAME=sys.argv[1:] or ['Community','Covenant']
cap_=cv2.VideoCapture('../c/w2.mp4');n=0;os.makedirs('id',exist_ok=True)
pr=S.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','960x960','-r','24','-i','-','-c:v','libx264','-crf','12','-pix_fmt','yuv420p','../c/w2g.mp4'],stdin=S.PIPE)
while 1:
    ok,f=cap_.read()
    if not ok:break
    r=f[330:560,250:600].astype(np.int16);b,g,rr=r[...,0],r[...,1],r[...,2]
    m=((rr>120)&(rr-g>55)&(rr-b>60)&(rr>g*1.55)).astype(np.uint8)
    nl,lb,st,ct=cv2.connectedComponentsWithStats(m);k=np.zeros(m.shape,np.uint8)
    for i in range(1,nl):
        if 6<st[i,4]<420 and st[i,2]<32 and st[i,3]<32:k[lb==i]=255
    k=cv2.GaussianBlur(cv2.dilate(k,np.ones((5,5),np.uint8)),(0,0),1.6)[...,None]/255.
    lum=r.max(-1,keepdims=True);gold=np.concatenate([lum*.16,lum*.42,lum*.66],-1)
    f[330:560,250:600]=np.clip(r*(1-k)+gold*k,0,255).astype(np.uint8);pr.stdin.write(f.tobytes());n+=1
pr.stdin.close();pr.wait();print(n)

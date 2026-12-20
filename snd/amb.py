import numpy as np, soundfile as sf
SR=48000; T=90; t=np.arange(SR*T)/SR; rng=np.random.default_rng(7)
def lp(x,a):  # one-pole lowpass
    y=np.empty_like(x); s=0.0
    for i in range(0,len(x),4800):
        seg=x[i:i+4800]; out=np.empty_like(seg)
        for j,v in enumerate(seg): s+=a*(v-s); out[j]=s
        y[i:i+4800]=out
    return y
# drone: A1 + E2 + slight detune, slow swell
sw=0.55+0.45*np.sin(2*np.pi*t/23)
dr=(np.sin(2*np.pi*55*t)+0.6*np.sin(2*np.pi*55.4*t)+0.45*np.sin(2*np.pi*82.4*t)+0.2*np.sin(2*np.pi*110.2*t))*sw*0.22
# airy pad shimmer (high, quiet)
pad=0.04*np.sin(2*np.pi*440*t+0.8*np.sin(2*np.pi*0.1*t))*(0.5+0.5*np.sin(2*np.pi*t/31))
# wind: filtered noise with gusts
n=rng.standard_normal(len(t)).astype(np.float32)
wind=lp(n,0.02)*(0.6+0.4*np.sin(2*np.pi*t/13+1))*0.35
# heartbeat every ~1.1s (lub-dub), fades in and out
hb=np.zeros_like(t)
for k in np.arange(2,T,1.1):
    for off,amp in ((0,1),(0.22,0.7)):
        i=int((k+off)*SR); L=int(0.12*SR); e=np.exp(-np.arange(L)/(0.025*SR))
        hb[i:i+L]+=amp*np.sin(2*np.pi*48*np.arange(L)/SR)*e
hb*=0.35*(0.5-0.5*np.cos(2*np.pi*t/45))
# sub booms every 15s
bm=np.zeros_like(t)
for k in range(6,T,15):
    i=k*SR; L=3*SR; e=np.exp(-np.arange(L)/(0.7*SR)); bm[i:i+L]+=0.5*np.sin(2*np.pi*(38*np.exp(-np.arange(L)/SR*0.3))*np.arange(L)/SR)*e
x=dr+pad+wind+hb+bm
x=x/np.max(np.abs(x))*0.8
fade=np.minimum(1,np.minimum(t/3,(T-t)/3)); x*=fade
st=np.stack([x, np.roll(x,int(0.012*SR))],1)
sf.write('amb_unseen.wav',st,SR)

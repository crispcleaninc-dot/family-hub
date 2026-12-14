import subprocess, sys, json, os
def dur(f): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]).decode())
def render(segs, W, H, ov, bed, out, intro=1.5, gap=1.2, outro=3.0):
    # segs: list of (wav, img, cardpng)
    tl=[]; t=intro
    for w,i,c in segs: d=dur(w); tl.append((w,i,c,t,d)); t+=d+gap
    T=t-gap+outro
    # per-image ken burns clips
    parts=[]
    for n,(w,i,c,st,d) in enumerate(tl):
        a = 0 if n==0 else st-gap/2
        b = T if n==len(tl)-1 else st+d+gap/2
        L=b-a+ (0.8 if n<len(tl)-1 else 0)
        fr=int(L*30)+1; z=['min(zoom+0.0006,1.12)','if(eq(on,1),1.12,max(zoom-0.0006,1.0))'][n%2]
        p=f"kb{n}.mp4"
        subprocess.run(["ffmpeg","-y","-v","error","-loop","1","-i",i,"-vf",f"scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={fr}:s={W}x{H}:fps=30,eq=brightness=-0.03","-t",str(L),"-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p",p],check=True)
        parts.append((p,L))
    inp=[];fl=[];prev="0:v";acc=parts[0][1]
    for p,L in parts: inp+=["-i",p]
    for k in range(1,len(parts)):
        lab=f"x{k}"; fl.append(f"[{prev}][{k}:v]xfade=transition=fade:duration=0.8:offset={acc-0.8:.3f}[{lab}]"); prev=lab; acc+=parts[k][1]-0.8
    subprocess.run(["ffmpeg","-y","-v","error"]+inp+["-filter_complex",";".join(fl) if fl else "[0:v]null[x0]","-map",f"[{prev if fl else 'x0'}]","-t",str(T),"-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","bgv.mp4"],check=True)
    for p,_ in parts: os.remove(p)
    # voice track
    inp=[];fl=[]
    for k,(w,i,c,st,d) in enumerate(tl): inp+=["-i",w]; fl.append(f"[{k}:a]aresample=48000,adelay={int(st*1000)}|{int(st*1000)}[v{k}]")
    fl.append("".join(f"[v{k}]" for k in range(len(tl)))+f"amix=inputs={len(tl)}:normalize=0,apad,atrim=0:{T}[vo]")
    subprocess.run(["ffmpeg","-y","-v","error"]+inp+["-filter_complex",";".join(fl),"-map","[vo]","-ac","2","vo.wav"],check=True)
    inp=["-i","bgv.mp4","-loop","1","-i",ov]; fl=["[0:v][1:v]overlay[b0]"]; prev="b0"
    for k,(w,i,c,st,d) in enumerate(tl):
        if not c: continue
        inp+=["-loop","1","-i",c]; idx=len(inp)//2-1
        a=max(0,st-0.3); b=st+d+0.5
        fl.append(f"[{idx}:v]format=rgba,fade=t=in:st={a}:d=0.6:alpha=1,fade=t=out:st={b-0.6}:d=0.6:alpha=1[c{k}]")
        fl.append(f"[{prev}][c{k}]overlay=enable='between(t,{a},{b})'[b{k+1}]"); prev=f"b{k+1}"
    fl.append(f"[{prev}]fade=t=in:d=1,fade=t=out:st={T-1.5}:d=1.5[vout]")
    n=len(inp)//2
    inp+=["-i","vo.wav","-stream_loop","-1","-i",bed]
    fl.append(f"[{n+1}:a]aresample=48000,volume=0.30,atrim=0:{T},afade=t=in:d=2,afade=t=out:st={T-3}:d=3[bed]")
    fl.append(f"[{n}:a]asplit[vk][vm]")
    fl.append("[bed][vk]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=600[duck]")
    fl.append("[duck][vm]amix=inputs=2:normalize=0,loudnorm=I=-15:TP=-1.5[aout]")
    subprocess.run(["ffmpeg","-y","-v","error"]+inp+["-filter_complex",";".join(fl),"-map","[vout]","-map","[aout]","-t",str(T),"-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart",out],check=True)
    os.remove("bgv.mp4"); return T

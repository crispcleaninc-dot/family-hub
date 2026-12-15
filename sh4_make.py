import json, subprocess, os, re, sys, asyncio
import numpy as np, soundfile as sf
n = int(os.environ['DAY']); J = json.load(open('dub4.json')); DD = J['days'][str(n)]; META = J['meta']
W = '/tmp/w'; OUT = 'out'; os.makedirs(W, exist_ok=True); os.makedirs(OUT, exist_ok=True)
def run(c): subprocess.run(c, shell=True, check=True)
def dur(f): return float(subprocess.run(f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{f}"', shell=True, capture_output=True, text=True).stdout)
br = f'vids-b4-d{n}' if n <= 30 else f'vids-b5-d{n}'
R = f'https://raw.githubusercontent.com/crispcleaninc-dot/family-hub/{br}/'
run(f'curl -sfL -o {W}/tl.json {R}tl.json')
TLJ = json.load(open(f'{W}/tl.json')); TL = TLJ['tl'][0]
vname = subprocess.run(f'git ls-remote --exit-code origin {br} >/dev/null && git fetch -q --depth 1 origin {br} && git ls-tree --name-only FETCH_HEAD | grep mp4', shell=True, capture_output=True, text=True).stdout.split()[0]
run(f'git show FETCH_HEAD:{vname} > {W}/day.mp4')
VID = f'{W}/day.mp4'
ORDER = ['qa3', 'soft2', 'qa5', 'hymn3', 'qa2', 'soft3']
def bed(sec, seed):
    a, sr = sf.read(f'mus/{ORDER[seed % len(ORDER)]}.wav'); a = a.mean(1) if a.ndim > 1 else a
    k = int(sec * sr); a = np.tile(a, k // len(a) + 1)[:k]; a = a / (np.abs(a).max() + 1e-9) * 0.5
    sf.write(f'{W}/bed.wav', a.astype(np.float32), sr)
def T(t): return '%d:%02d:%05.2f' % (t // 3600, t % 3600 // 60, t % 60)
def chunks(text):
    out = []
    for p in re.split(r'(?<=[.?!:;…])\s+', text.strip()):
        while len(p) > 70:
            c = p.rfind(',', 0, 70)
            if c < 25: c = p.rfind(' ', 0, 60)
            out.append(p[:c + 1].strip()); p = p[c + 1:].strip()
        if p: out.append(p)
    return out
async def tts(L):
    import edge_tts
    await edge_tts.Communicate(DD['hook'][L], META[L]['voice'], rate='-4%').save(f'{W}/{L}.mp3')
FL = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
def make(L):
    m = META[L]
    if L == 'en':
        run(f'ffmpeg -nostdin -v error -y -ss {TL["st"]-0.05:.2f} -t {TL["d"]+0.3:.2f} -i {VID} -vn -af "loudnorm=I=-16:TP=-1.5" -ar 44100 -ac 1 {W}/v.wav'); text = TL['text']
    else:
        for i in range(4):
            try: asyncio.run(tts(L)); break
            except Exception as e: print('tts retry', e)
        run(f'ffmpeg -nostdin -v error -y -i {W}/{L}.mp3 -af "loudnorm=I=-16:TP=-1.5" -ar 44100 -ac 1 {W}/v.wav'); text = DD['hook'][L]
    d = dur(f'{W}/v.wav'); lead = 0.6; cut = lead + d + 0.7; tot = cut + 3.5
    bed(tot, n)
    run(f'ffmpeg -nostdin -v error -y -i {W}/v.wav -i {W}/bed.wav -filter_complex "[0]adelay={int(lead*1000)}|{int(lead*1000)},apad=pad_dur=5,asplit[vo][vsc];[1]volume={"-60" if L=="en" else "-16"}dB,aformat=channel_layouts=mono[b];[b][vsc]sidechaincompress=threshold=0.03:ratio=6:release=400[bd];[vo][bd]amix=inputs=2:duration=first:normalize=0,afade=t=out:st={cut-0.6:.2f}:d=1.5,atrim=0:{tot:.2f},alimiter=limit=0.95" -ar 44100 -ac 2 {W}/mix.wav')
    t1, t2 = DD['top'][L].split('|'); sub = m['sub'] % n; low = f"{DD['rd'][L]} - {m['low']}"
    fs = 88 if max(len(t1), len(t2)) <= 16 else 72
    cs = chunks(text); tc = sum(len(c) for c in cs); t = lead; ev = []
    for c in cs:
        dd = d * len(c) / tc; ev.append(f'Dialogue: 0,{T(t)},{T(t+dd)},C,,0,0,0,,{c}'); t += dd
    T0, T1 = T(0), T(tot + 1)
    fixed = [f'Dialogue: 1,{T0},{T1},T,,0,0,0,,{{\\pos(540,250)}}{t1}', f'Dialogue: 1,{T0},{T1},T,,0,0,0,,{{\\pos(540,370)}}{t2}',
             f'Dialogue: 1,{T0},{T1},S,,0,0,0,,{{\\pos(540,540)}}{sub}', f'Dialogue: 1,{T0},{T1},S2,,0,0,0,,{{\\pos(540,620)}}{low}',
             f'Dialogue: 1,{T(cut-0.1)},{T1},E,,0,0,0,,{{\\pos(540,1500)}}{m["end"]}']
    open(f'{W}/cap.ass', 'w').write(f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: C,DejaVu Sans,52,&H00FFFFFF,&H00FFFFFF,&H00401040,&HAA401040,1,0,0,0,100,100,0,0,3,14,0,8,70,70,1230,1
Style: T,DejaVu Serif,{fs},&H0080D8F5,&H0080D8F5,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,2,3,8,20,20,0,1
Style: S,DejaVu Sans,40,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,2,1,8,20,20,0,1
Style: S2,DejaVu Sans,36,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,2,1,8,20,20,0,1
Style: E,DejaVu Sans,50,&H0080D8F5,&H0080D8F5,&H00401040,&H26401040,1,0,0,0,100,100,0,0,3,24,0,8,20,20,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + '\n'.join(fixed + ev) + '\n')
    vf = (f"[0:v]trim={TL['st']:.2f}:{TL['st']+cut:.2f},setpts=PTS-STARTPTS,crop=iw:ih*0.72:0:ih*0.06,split[a][b];"
          f"[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:2,eq=brightness=-0.25[bg];"
          f"[b]scale=1080:-2[fg];[bg][fg]overlay=0:700,tpad=stop_mode=clone:stop_duration=3.5,ass={W}/cap.ass,fps=30,format=yuv420p[v]")
    run(f'ffmpeg -nostdin -v error -y -i "{VID}" -i {W}/mix.wav -filter_complex "{vf}" -map "[v]" -map 1:a -c:v libx264 -preset veryfast -crf 21 -c:a aac -b:a 160k -t {tot:.2f} -movflags +faststart {OUT}/Short_{L}_Day{n:02d}.mp4')
    print(L, n, round(tot, 1), flush=True)
for L in ['en', 'fr', 'es', 'sw']:
    try: make(L)
    except Exception as e: print('FAIL', L, e)

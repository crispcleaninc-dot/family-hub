# 16:9 (1920x1080) film renderer for "As Ye Have Spoken". Inputs in /tmp/mv: clips/cXX.mp4, voice/out, mus/, img fallbacks.
import sys, os, subprocess, json, re, numpy as np
sys.path.insert(0, '/home/claude/v2'); import importlib; spoken = importlib.import_module(os.environ.get('EPMOD', 'spoken'))
W, H, FPS, SR = 1920, 1080, 24, 48000
R = '/tmp/mv'; SEG = os.environ.get('SEG', f'{R}/seg'); VOICE = os.environ.get('VOICE', f'{R}/voice/out'); os.makedirs(SEG, exist_ok=True)
V = {'D': 'en-US-ChristopherNeural', 'G': 'en-US-AndrewMultilingualNeural', 'M': 'en-GB-ThomasNeural', 'C': 'en-US-BrianNeural',
     'J': 'en-US-EricNeural', 'S': 'en-GB-RyanNeural', 'P': 'en-US-SteffanNeural'}
NAME = {'M': 'Moses', 'C': 'Caleb', 'J': 'Joshua', 'S': 'The ten spies', 'P': 'The people', 'G': 'The Lord'}
SUB = {'c02': ('c01', True), 'c11': ('c10', True)}           # shots whose motion clip failed -> reuse neighbour, mirrored
STILL = {'c08': f'{R}/i08/out/c08.webp'}                       # shots with only a still -> slow zoom
BREATH = {'c07': 1.5, 'c09': 1.0, 'c15': 1.0, 'c21': 1.2, 'c22': 1.5, 'c23': 2.0, 'c26': 1.5, 'c27': 1.5}
LABEL = "Dramatization · AI-made images and voice"
V = getattr(spoken, 'V', V); NAME = getattr(spoken, 'NAME', NAME); LABEL = getattr(spoken, 'LABEL', LABEL)
ENDT = getattr(spoken, 'END', ['Free Bible app  ·  covenant.crispusmundo.com', 'Subscribe for the next story', 'Scripture — King James Version   ·   Music — Kevin MacLeod (incompetech.com), CC BY 4.0'])
FONT = '/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-Bold.ttf'
FONTR = '/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-Regular.ttf'

def sh(*a): subprocess.run(a, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
def pcm(f, af=None):
    cmd = ['ffmpeg', '-v', 'error', '-i', f] + (['-af', af] if af else []) + ['-f', 'f32le', '-ac', '2', '-ar', str(SR), '-']
    return np.frombuffer(subprocess.check_output(cmd), np.float32).reshape(-1, 2)

# ---------- timeline ----------
groups = []   # [shot, start, end, [(start,end,role,text)]]
t = 0.0; voice = []
for lid, role, shot, text in spoken.L:
    if role == 'T':
        groups.append(['TITLE', t, t + text + 1.0, []]); t += text + 1.0; continue
    f = f'{VOICE}/{lid}__{V[role]}.mp3'
    af = 'aecho=0.8:0.7:70|140:0.25|0.12,volume=1.1' if role == 'G' else None
    a = pcm(f, af); d = len(a) / SR
    if not groups or groups[-1][0] != shot:
        if groups and groups[-1][0] in BREATH:
            t += BREATH[groups[-1][0]]; groups[-1][2] = t
        groups.append([shot, t, t, []]); t += 0.35
    voice.append((t, a)); groups[-1][3].append((t, t + d, role, text))
    t += d + (0.9 if role == 'D' else 0.6)
    groups[-1][2] = t
END = 10.0; total = groups[-1][2] + END
groups.append(['END', groups[-1][2], total, []])
print('total', round(total, 1), 's')

# ---------- captions ----------
def chunks(text, n=62):
    words, cur, res = text.split(), '', []
    for w in words:
        if len(cur) + len(w) + 1 > n and cur: res.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
        if cur and cur[-1] in '.;:!?' and len(cur) > 25: res.append(cur); cur = ''
    if cur: res.append(cur)
    return res
def ts(x): h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60; return f'{h}:{m:02d}:{s:05.2f}'
def ass(path, lines, seg_start):
    head = ("[Script Info]\nScriptType: v4.00+\nPlayResX: 1920\nPlayResY: 1080\n\n[V4+ Styles]\n"
            "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
            "Style: Cap,DejaVu Sans,46,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,2.6,1.5,2,160,160,70,1\n"
            "Style: Who,Cardo,34,&H0060C8E8,&H00FFFFFF,&H00000000,&H80000000,1,1,0,0,100,100,1,0,1,2,1,2,160,160,128,1\n"
            "Style: Lab,DejaVu Sans,24,&H50FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,1.2,0,1,40,40,28,1\n\n"
            "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    ev = []
    for a, b, role, text in lines:
        cs = chunks(text); tot = sum(len(c) for c in cs); x = a - seg_start
        if role in NAME: ev.append(f'Dialogue: 0,{ts(x)},{ts(b - seg_start)},Who,,0,0,0,,{NAME[role]}')
        for c in cs:
            d = (b - a) * len(c) / tot
            ev.append(f'Dialogue: 0,{ts(x)},{ts(x + d)},Cap,,0,0,0,,{c}'); x += d
    ev.append(f'Dialogue: 0,{ts(0)},{ts(9999)},Lab,,0,0,0,,{LABEL}')
    open(path, 'w').write(head + '\n'.join(ev) + '\n')

# ---------- video segments ----------
def bounce(shot):
    src, flip = SUB.get(shot, (shot, False))
    o = f'{SEG}/b_{shot}.mp4'
    if not os.path.exists(o):
        hf = ',hflip' if flip else ''
        sh('ffmpeg', '-y', '-i', f'{R}/clips/{src}.mp4', '-filter_complex',
           f'[0:v]fps=16{hf},split[a][b];[b]reverse[r];[a][r]concat=n=2:v=1[v]', '-map', '[v]', '-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', o)
    return o
segs = []
for i, (shot, s, e, lines) in enumerate(groups):
    D = round((e - s) * FPS) / FPS; o = f'{SEG}/s{i:02d}.mp4'; segs.append(o)
    if os.path.exists(o): continue
    if shot == 'TITLE':
        T1, T2 = spoken.TITLE['en']
        vf = (f"drawtext=fontfile={FONT}:text='{T1}':fontcolor=0xE8C860:fontsize=118:x=(w-tw)/2:y=h/2-110:alpha='min(1,t/0.8)*min(1,({D}-t)/0.6)',"
              f"drawtext=fontfile={FONTR}:text='{T2}':fontcolor=0xEDE3CC:fontsize=40:x=(w-tw)/2:y=h/2+40:alpha='min(1,max(0,(t-0.5)/0.8))*min(1,({D}-t)/0.6)'")
        sh('ffmpeg', '-y', '-f', 'lavfi', '-i', f'color=c=0x0B0806:s={W}x{H}:r={FPS}:d={D}', '-vf', vf, '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', o)
        continue
    if shot == 'END':
        lines_ = [("COMMUNITY COVENANT", 96, FONT, 0xE8C860, -170), (ENDT[0], 44, FONTR, 0xEDE3CC, -40),
                  (ENDT[1], 44, FONTR, 0xEDE3CC, 30),
                  (ENDT[2], 26, FONTR, 0xA89F8C, 200),
                  (LABEL, 26, FONTR, 0xA89F8C, 245)]
        vf = ','.join(f"drawtext=fontfile={f}:text='{x}':fontcolor=0x{c:06X}:fontsize={z}:x=(w-tw)/2:y=h/2+{y}:alpha='min(1,t/1.0)*min(1,({D}-t)/1.5)'" for x, z, f, c, y in lines_)
        sh('ffmpeg', '-y', '-f', 'lavfi', '-i', f'color=c=0x0B0806:s={W}x{H}:r={FPS}:d={D}', '-vf', vf, '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', o)
        continue
    a = f'{SEG}/s{i:02d}.ass'; ass(a, lines, s)
    drift = 'x=\'(iw-1920)*(0.5+0.5*sin(t/%.2f*1.5-0.75))\':y=\'(ih-1080)/2\'' % D
    grade = 'eq=contrast=1.06:saturation=1.08,unsharp=5:5:0.6,vignette=PI/5'
    fade = f"fade=t=in:st=0:d=0.25,fade=t=out:st={D-0.25:.3f}:d=0.25"
    if shot in STILL:
        n = int(D * FPS)
        vf = (f"scale=2304:-2:flags=lanczos,zoompan=z='1+0.12*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={FPS},"
              f"{grade},ass={a},{fade}")
        sh('ffmpeg', '-y', '-loop', '1', '-i', STILL[shot], '-t', f'{D}', '-vf', vf, '-r', str(FPS), '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', o)
    else:
        b = bounce(shot)
        vf = (f"setpts=1.35*PTS,fps={FPS},scale=2112:1188:flags=lanczos,crop=1920:1080:{drift},{grade},ass={a},{fade}")
        sh('ffmpeg', '-y', '-stream_loop', '-1', '-i', b, '-t', f'{D}', '-vf', vf, '-r', str(FPS), '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', o)
    print('seg', i, shot, round(D, 1), flush=True)
open(f'{SEG}/list.txt', 'w').write(''.join(f"file '{x}'\n" for x in segs))
vlen = sum(dur(x) for x in segs)

# ---------- audio ----------
N = int(vlen * SR) + SR; vo = np.zeros((N, 2), np.float32)
for vt, a in voice:
    k = int(vt * SR); vo[k:k + len(a)] += a[:max(0, N - k)]
# music acts: by line id boundaries
def tline(lid):
    i = [l[0] for l in spoken.L if l[1] != 'T'].index(lid); return voice[i][0]
acts = [(0.0, 'Lord_of_the_Land', 0), (tline('s01') - 1.0, 'Dark_Times', 0), (tline('d17') - 1.0, 'Ossuary_6_-_Air', 0),
        (tline('d20') - 1.0, 'Heroic_Age', 0)]
mu = np.zeros((N, 2), np.float32); XF = int(2.5 * SR)
for j, (st, name, off) in enumerate(acts):
    en = acts[j + 1][0] + 2.5 if j + 1 < len(acts) else N / SR
    m = pcm(f'{R}/mus/{name}.mp3')
    need = int((en - st) * SR)
    while len(m) < need: m = np.concatenate([m, m])
    m = m[:need].copy(); ramp = np.linspace(0, 1, XF)[:, None]
    if j > 0: m[:XF] *= ramp
    if j + 1 < len(acts): m[-XF:] *= ramp[::-1]
    k = int(st * SR); mu[k:k + len(m)] += m[:N - k]
env = np.abs(vo).max(1); win = int(0.25 * SR)
env = np.convolve(env, np.ones(win) / win, 'same'); env = np.minimum(1, env / 0.02)
# smooth gain: 0.42 in gaps, 0.16 under voice
g = 0.42 - 0.26 * env; g = np.convolve(g, np.ones(int(0.4 * SR)) / int(0.4 * SR), 'same')
mix = vo * 1.0 + mu * g[:, None]
# fade out end
fo = int(3 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
peak = np.abs(mix).max(); mix = mix / max(peak, 1e-6) * 0.89
mix[:int(vlen * SR)].astype(np.float32).tofile(f'{SEG}/mix.f32')
out = sys.argv[1] if len(sys.argv) > 1 else f'{R}/As_Ye_Have_Spoken.mp4'
sh('ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', f'{SEG}/list.txt', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', f'{SEG}/mix.f32',
   '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-shortest', '-movflags', '+faststart', out)
print('done', out, round(dur(out), 1))

"""Room at the Inn opening (landscape 1280x720). usage: python3 build.py  (voices in /home/claude/rai/vo/en_<id>.wav)"""
import subprocess, os, json
R = '/home/claude/rai'; IN = f'{R}/in'; VO = f'{R}/vo'; T = f'{R}/tmp'; os.makedirs(T, exist_ok=True)
FONT = '/home/claude/war/fonts/' + [f for f in os.listdir('/home/claude/war/fonts') if f.lower().startswith('bebas')][0]
SERIF = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
# line -> list of visuals (split the line evenly across them)
PLAN = [
 ('n0', ['xm2_f']), ('v1', ['xm2_e']),
 ('n1', ['xm1_g', 'xm2_g']), ('n2', ['xm1_e', 'xm2_b', 'xm1_f', 'xm2_c']),
 ('n3', ['xm2_d']), ('n4', ['xm1_a']),
 ('n5', ['xm2_a', 'gvg_set01']), ('n6', ['gvg_set01']), ('n7', ['xm2_f']),
]
GAP = 0.45
def dur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).decode())
def run(c): subprocess.run(c, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
def esc(s): return s.replace('\\', '\\\\').replace(':', '\\:').replace("'", "\u2019").replace(',', '\\,')
def seg(vis, d, out, text=None, title=False):
    mp4 = f'{IN}/{vis}.mp4'; still = [f'{IN}/{vis}.webp', f'{IN}/{vis}.png']
    if os.path.exists(mp4):
        inp = ['-stream_loop', '-1', '-i', mp4]; src = '[0:v]setpts=PTS*1.6,fps=30'
    else:
        s = [x for x in still if os.path.exists(x)][0]
        inp = ['-loop', '1', '-i', s]; src = f"[0:v]fps=30,scale=1080:-2,zoompan=z='1+0.0006*on':d=1:s=1080x{1920 if 'gvg' not in vis else 1080}"
    fc = (f"{src},split[a][b];[a]scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,boxblur=24:2,eq=brightness=-0.12[bg];"
          f"[b]scale=-2:720[fg];[bg][fg]overlay=(W-w)/2:0,format=yuv420p")
    if text:
        fc += (f",drawbox=x=0:y=520:w=1280:h=200:color=black@0.55:t=fill,"
               f"drawtext=fontfile={SERIF}:text='{esc(text)}':fontcolor=white:fontsize=26:x=(w-tw)/2:y=548:line_spacing=10")
    if title == 'gvg':
        fc += (f",drawtext=fontfile={FONT}:text='GENERATION vs. GENERATION':fontcolor=0xF2D27A:fontsize=84:x=(w-tw)/2:y=40:shadowx=3:shadowy=3,"
               f"drawtext=fontfile={FONT}:text='WITH CALEB, RIGHT AFTER THE LIVE':fontcolor=white:fontsize=40:x=(w-tw)/2:y=135:shadowx=2:shadowy=2")
    elif title:
        fc += (f",drawtext=fontfile={FONT}:text='ROOM AT THE INN':fontcolor=0xF2D27A:fontsize=110:x=(w-tw)/2:y=250:shadowx=3:shadowy=3:enable='lt(t,4.5)',"
               f"drawtext=fontfile={FONT}:text='CHRISTMAS EVE LIVE':fontcolor=white:fontsize=48:x=(w-tw)/2:y=380:enable='lt(t,4.5)'")
    fc += f",fade=t=in:st=0:d=0.35,fade=t=out:st={d-0.35:.2f}:d=0.35[v]"
    run(['ffmpeg', '-y', *inp, '-filter_complex', fc, '-map', '[v]', '-t', f'{d:.2f}', '-r', '30', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-an', out])
VERSE = "And she brought forth her firstborn son, and wrapped him in swaddling clothes,\nand laid him in a manger; because there was no room for them in the inn.\nLuke 2:7 (KJV)"
segs = []; vo_parts = []; t = 1.2
# lead-in: 1.2 s of music before first word
for i, (lid, vis) in enumerate(PLAN):
    w = f'{VO}/en_{lid}.wav'; d = dur(w) + GAP + (1.2 if i == 0 else 0) + (2.5 if lid == 'n7' else 0)
    per = d / len(vis)
    for j, v in enumerate(vis):
        o = f'{T}/s{i:02d}_{j}.mp4'
        seg(v, per, o, text=VERSE if lid == 'v1' else None, title=('gvg' if v == 'gvg_set01' else (i == 0 and j == 0))); segs.append(o)
    vo_parts.append((w, d, 1.2 if i == 0 else 0))
open(f'{T}/list.txt', 'w').write(''.join(f"file '{s}'\n" for s in segs))
run(['ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', f'{T}/list.txt', '-c', 'copy', f'{T}/video.mp4'])
# voice track: each line placed with its padding
pieces = []
for w, d, lead in vo_parts:
    pieces += ['-i', w]
fl = ''.join(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={int(vo_parts[k][2]*1000)}|{int(vo_parts[k][2]*1000)},apad=whole_dur={vo_parts[k][1]:.2f}[p{k}];" for k in range(len(vo_parts)))
fl += ''.join(f'[p{k}]' for k in range(len(vo_parts))) + f'concat=n={len(vo_parts)}:v=0:a=1,loudnorm=I=-16:TP=-1.5[vo]'
run(['ffmpeg', '-y', *pieces, '-filter_complex', fl, '-map', '[vo]', f'{T}/vo.wav'])
total = dur(f'{T}/video.mp4')
# music bed: harp -> soft1 -> soft2 -> hymn2 crossfaded, ducked under voice
M = '/home/claude/rai/mu'; cues = ['p4am-music-out_a3.wav', 'fnf-out-mu-soft1_soft1.wav', 'fnf-out-mu-soft2_soft2.wav', 'fnf-out-mu-hymn2_hymn2.wav', 'fnf-out-mu-soft1_soft1.wav', 'fnf-out-mu-soft2_soft2.wav', 'fnf-out-mu-hymn2_hymn2.wav']
mi = sum([['-i', f'{M}/{c}'] for c in cues], [])
xf = '[0:a]aformat=sample_rates=48000:channel_layouts=stereo[m0];' + ''.join(f'[{k}:a]aformat=sample_rates=48000:channel_layouts=stereo[c{k}];' for k in range(1, len(cues)))
prev = 'm0'
for k in range(1, len(cues)):
    xf += f'[{prev}][c{k}]acrossfade=d=4[m{k}];'; prev = f'm{k}'
xf += f'[{prev}]atrim=0:{total:.2f},afade=t=out:st={total-3:.2f}:d=3,volume=0.22[mus]'
run(['ffmpeg', '-y', *mi, '-filter_complex', xf, '-map', '[mus]', f'{T}/mus.wav'])
run(['ffmpeg', '-y', '-i', f'{T}/vo.wav', '-i', f'{T}/mus.wav', '-filter_complex',
     '[0:a]asplit[v1][v2];[1:a][v1]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[duck];[v2][duck]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.95[a]',
     '-map', '[a]', f'{T}/mix.wav'])
run(['ffmpeg', '-y', '-i', f'{T}/video.mp4', '-i', f'{T}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', f'{R}/Room_at_the_Inn_Opening.mp4'])
print('done', round(dur(f'{R}/Room_at_the_Inn_Opening.mp4'), 1))

"""Compose the Generation vs. Generation Ep. 1 opening-scene test from the talking-avatar clips."""
import subprocess, json, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1280, 720
os.makedirs('build', exist_ok=True)
F = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
FS = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
GOLD = (232, 196, 110)

def bg(who):
    """Warm night-kitchen backdrop built from a blurred, darkened copy of the speaker's photo."""
    im = Image.open(f'in/{who}.jpg').convert('RGB').resize((W, W)).crop((0, (W - H) // 2, W, (W - H) // 2 + H))
    im = im.filter(ImageFilter.GaussianBlur(28))
    dark = Image.new('RGB', (W, H), (30, 18, 10))
    im = Image.blend(im, dark, 0.62)
    d = ImageDraw.Draw(im)
    # name plate
    name = 'MOM' if who == 'mom' else 'CALEB'
    d.rounded_rectangle((70, 590, 70 + 34 + 22 * len(name), 640), 10, fill=(20, 14, 10))
    d.text((88, 598), name, font=ImageFont.truetype(FB, 30), fill=GOLD)
    d.text((W - 470, H - 40), 'Dramatization · AI-made video and voices', font=ImageFont.truetype(FS, 20), fill=(235, 225, 205))
    im.save(f'build/bg_{who}.png')

def title():
    im = Image.new('RGB', (W, H), (18, 12, 8)); d = ImageDraw.Draw(im)
    t1, t2 = 'GENERATION vs. GENERATION', '“Do Demons Understand Sarcasm?”'
    f1, f2 = ImageFont.truetype(F, 62), ImageFont.truetype(F, 40)
    for txt, f, y, c in [(t1, f1, 270, GOLD), (t2, f2, 370, (240, 232, 214))]:
        w = d.textlength(txt, font=f); d.text(((W - w) / 2, y), txt, font=f, fill=c)
    d.line((W / 2 - 220, 350, W / 2 + 220, 350), fill=GOLD, width=2)
    f3 = ImageFont.truetype(FS, 22); s = 'Psalm 145:4 · One generation shall praise thy works to another'
    d.text(((W - d.textlength(s, font=f3)) / 2, 450), s, font=f3, fill=(200, 185, 160))
    d.text((W - 470, H - 40), 'Dramatization · AI-made video and voices', font=ImageFont.truetype(FS, 20), fill=(235, 225, 205))
    im.save('build/title.png')

def run(a): subprocess.run(a, check=True)

bg('mom'); bg('caleb'); title()
lines = json.load(open('gen/lines.json'))
parts = []
for n, (sid, who, text) in enumerate(lines):
    clip = f'talk/{sid}_{who}.mp4'; out = f'build/p{n}.mp4'
    # speaker's face, 600px, centered a little right; small hold at the end so cuts breathe
    run(['ffmpeg', '-loglevel', 'error', '-y', '-loop', '1', '-i', f'build/bg_{who}.png', '-i', clip,
         '-filter_complex', '[1:v]scale=600:600:flags=lanczos,format=yuv420p,tpad=stop_mode=clone:stop_duration=0.35[f];'
         '[0:v][f]overlay=x=(W-w)/2+60:y=(H-h)/2-10:shortest=1,fps=25,format=yuv420p[v];'
         '[1:a]apad=pad_dur=0.35,aresample=44100[a]',
         '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-c:a', 'aac', '-b:a', '160k', '-ac', '2', out])
    parts.append(out)
    if n == 1:  # title card after the cold open
        run(['ffmpeg', '-loglevel', 'error', '-y', '-loop', '1', '-t', '3', '-i', 'build/title.png',
             '-f', 'lavfi', '-t', '3', '-i', 'anullsrc=r=44100:cl=stereo',
             '-vf', 'fade=in:0:12,fade=out:63:12,fps=25,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
             '-c:a', 'aac', '-b:a', '160k', 'build/title.mp4'])
        parts.append('build/title.mp4')
open('build/list.txt', 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts))
run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'build/list.txt', '-c', 'copy', 'GvG_Ep1_Opening_TEST.mp4'])
print('done')

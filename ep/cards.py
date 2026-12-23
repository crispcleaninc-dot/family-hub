"""New title + end card design for Wait, What Does That Mean? (from Ep 4 on).
Full picture shows through; dark gradient only where text sits; serif title; no duplicate caption on the title shot."""
# Text kept above ~70% of the height: Facebook and YouTube Shorts cover the bottom of the frame with captions and buttons.
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import sys
W, H = 1080, 1920
GF = '/usr/share/fonts/truetype/google-fonts/'
POP = GF + 'Poppins-Bold.ttf'; POPM = GF + 'Poppins-Medium.ttf'; POPR = GF + 'Poppins-Regular.ttf'
GOLD = (236, 196, 110); CREAM = (250, 244, 232)

def lora(size, bold=True):
    f = ImageFont.truetype(GF + 'Lora-Variable.ttf', size)
    try: f.set_variation_by_name('Bold' if bold else 'Regular')
    except Exception: pass
    return f

def cover(path, blur=0, dim=1.0):
    im = Image.open(path).convert('RGB')
    s = max(W / im.width, H / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2; im = im.crop((x, y, x + W, y + H))
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    if dim != 1.0: im = ImageEnhance.Brightness(im).enhance(dim)
    return im.convert('RGBA')

def gradient(top_y, bottom_y, a0, a1, up=False):
    g = Image.new('L', (1, H), 0)
    for y in range(H):
        if y < top_y: v = a0 if not up else a1
        elif y > bottom_y: v = a1 if not up else a0
        else:
            t = (y - top_y) / (bottom_y - top_y); t = t * t * (3 - 2 * t)
            v = a0 + (a1 - a0) * (t if not up else 1 - t)
        g.putpixel((0, y), int(v))
    lay = Image.new('RGBA', (W, H), (8, 5, 16, 255)); lay.putalpha(g.resize((W, H))); return lay

def spaced(d, xy_center_y, text, font, fill, track=8):
    w = sum(d.textlength(c, font=font) for c in text) + track * (len(text) - 1)
    x = (W - w) / 2
    for c in text:
        d.text((x, xy_center_y), c, font=font, fill=fill); x += d.textlength(c, font=font) + track
    return w

def shadow_text(im, xy, text, font, fill, blur=10):
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text(xy, text, font=font, fill=(0, 0, 0, 200))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur))); ImageDraw.Draw(im).text(xy, text, font=font, fill=fill)

def centered_lines(im, lines, font, y, fill, lh):
    d = ImageDraw.Draw(im)
    for i, ln in enumerate(lines):
        w = d.textlength(ln, font=font); shadow_text(im, ((W - w) / 2, y + i * lh), ln, font, fill)

def title_card(bg, ep_no, title_lines, ref, out):
    im = cover(bg)
    im.alpha_composite(gradient(860, 1260, 0, 240))          # picture stays clear up top, fades dark behind the words
    im.alpha_composite(gradient(0, 260, 150, 0))              # soft top shade so the phone's top bar reads
    d = ImageDraw.Draw(im)
    spaced(d, 1000, 'WAIT, WHAT DOES THAT MEAN?', ImageFont.truetype(POPM, 34), GOLD, track=6)
    d.line([(W / 2 - 70, 1062), (W / 2 + 70, 1062)], fill=GOLD, width=3)
    centered_lines(im, title_lines, lora(118), 1090, CREAM, 132)
    y = 1090 + 132 * len(title_lines) + 26
    sub = f'Episode {ep_no}  ·  {ref}'; f = ImageFont.truetype(POPR, 40)
    w = ImageDraw.Draw(im).textlength(sub, font=f); shadow_text(im, ((W - w) / 2, y), sub, f, (225, 218, 235))
    im.convert('RGB').save(out, quality=95)

def end_card(bg, next_lines, out):
    im = cover(bg, blur=3, dim=0.55)
    im.alpha_composite(gradient(300, 1100, 60, 220))
    d = ImageDraw.Draw(im)
    spaced(d, 360, 'NEXT EPISODE', ImageFont.truetype(POPM, 40), GOLD, track=10)
    d.line([(W / 2 - 70, 428), (W / 2 + 70, 428)], fill=GOLD, width=3)
    centered_lines(im, next_lines, lora(112), 468, CREAM, 128)
    y = 468 + 128 * len(next_lines) + 30
    f = ImageFont.truetype(POPR, 38); t = 'Wait, What Does That Mean?'
    w = d.textlength(t, font=f); shadow_text(im, ((W - w) / 2, y), t, f, (225, 218, 235))
    # subscribe button
    bw, bh, by = 560, 112, 1010
    btn = Image.new('RGBA', (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(btn)
    bd.rounded_rectangle([(W - bw) / 2, by, (W + bw) / 2, by + bh], 56, fill=(204, 0, 0, 255))
    im.alpha_composite(btn.filter(ImageFilter.GaussianBlur(0)))
    d = ImageDraw.Draw(im); f = ImageFont.truetype(POP, 50); t = 'SUBSCRIBE'
    w = d.textlength(t, font=f); d.text(((W - w) / 2, by + 22), t, font=f, fill=(255, 255, 255))
    for yy, t, f, c in [(by + 150, '@CommunityCovenantApp', ImageFont.truetype(POPM, 42), CREAM),
                        (by + 220, 'Read along free: covenant.crispusmundo.com', ImageFont.truetype(POPR, 34), (210, 202, 222))]:
        w = d.textlength(t, font=f); shadow_text(im, ((W - w) / 2, yy), t, f, c, blur=6)
    im.convert('RGB').save(out, quality=95)

if __name__ == '__main__':
    title_card('img/x3_b.webp', 3, ['Stiff-Necked', 'People'], 'Exodus 32–34', 'new_title_sample.jpg')
    end_card('img/x3_l.webp', ['Third and Fourth', 'Generation'], 'new_end_sample.jpg')

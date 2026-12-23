"""Title + end cards for Wait, What Does That Mean? (from Ep 4 on) — movie-poster look.
Full-colour picture (no black fades), cinematic colour grade + glow + film grain,
gold metallic serif title. Text kept above ~70% of the height: Facebook and YouTube Shorts
cover the bottom of the frame with captions and buttons."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops
W, H = 1080, 1920
GF = '/usr/share/fonts/truetype/google-fonts/'
POP = GF + 'Poppins-Bold.ttf'; POPM = GF + 'Poppins-Medium.ttf'; POPR = GF + 'Poppins-Regular.ttf'
GOLD = (246, 214, 140); CREAM = (255, 248, 236)

def lora(size, bold=True):
    f = ImageFont.truetype(GF + 'Lora-Variable.ttf', size)
    try: f.set_variation_by_name('Bold' if bold else 'Regular')
    except Exception: pass
    return f

def cover(path):
    im = Image.open(path).convert('RGB')
    s = max(W / im.width, H / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x, y, x + W, y + H))

def grade(im, lift=1.12):
    """Teal-and-orange film grade, a little brighter, glow on highlights, light grain."""
    im = ImageEnhance.Brightness(im).enhance(lift)
    im = ImageEnhance.Contrast(im).enhance(1.12)
    im = ImageEnhance.Color(im).enhance(1.18)
    r, g, b = im.split(); lum = im.convert('L')
    warm = lum.point(lambda v: int(max(0, v - 110) * 0.18))
    cool = lum.point(lambda v: int(max(0, 110 - v) * 0.22))
    r = ImageChops.add(r, warm); g = ImageChops.add(g, cool.point(lambda v: int(v * 0.45)))
    b = ImageChops.subtract(ImageChops.add(b, cool), warm.point(lambda v: int(v * 0.5)))
    im = Image.merge('RGB', (r, g, b))
    bloom = im.point(lambda v: int(min(255, max(0, v - 170) * 2.2))).filter(ImageFilter.GaussianBlur(38))
    im = ImageChops.screen(im, bloom)
    vg = Image.new('L', (W, H), 0); ImageDraw.Draw(vg).ellipse([-260, -200, W + 260, H + 200], fill=255)
    vg = vg.filter(ImageFilter.GaussianBlur(160))
    im = Image.composite(im, ImageEnhance.Brightness(im).enhance(0.75), vg)
    n = Image.effect_noise((W // 2, H // 2), 28).resize((W, H)).convert('RGB')
    im = Image.blend(im, ImageChops.overlay(im, n), 0.10)
    return im.convert('RGBA')

def text_box(text, font, track=0):
    d = ImageDraw.Draw(Image.new('L', (1, 1)))
    w = int(sum(d.textlength(c, font=font) for c in text) + track * (len(text) - 1)); a, de = font.getmetrics()
    return w, a + de

def draw_tracked(d, x, y, text, font, fill, track):
    for c in text:
        d.text((x, y), c, font=font, fill=fill); x += d.textlength(c, font=font) + track

def gold_line(im, text, font, y, track=0):
    """Metallic gold lettering: gradient face, dark edge, warm glow, drop shadow, top highlight."""
    w, h = text_box(text, font, track); x = (W - w) // 2; pad = 50
    mask = Image.new('L', (w + pad * 2, h + pad * 2), 0); draw_tracked(ImageDraw.Draw(mask), pad, pad, text, font, 255, track)
    grad = Image.new('RGB', mask.size); gd = ImageDraw.Draw(grad)
    stops = [(0.0, (255, 246, 214)), (0.40, (242, 198, 104)), (0.56, (170, 110, 36)), (0.74, (234, 184, 94)), (1.0, (255, 238, 180))]
    for yy in range(mask.size[1]):
        t = min(1, max(0, (yy - pad) / max(1, h)))
        for (t0, c0), (t1, c1) in zip(stops, stops[1:]):
            if t0 <= t <= t1:
                k = (t - t0) / (t1 - t0)
                gd.line([(0, yy), (mask.size[0], yy)], fill=tuple(int(c0[i] + (c1[i] - c0[i]) * k) for i in range(3))); break
    pos = (x - pad, y - pad)
    sh = Image.new('RGBA', mask.size, (20, 8, 0, 0)); sh.putalpha(mask.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.85)))
    im.alpha_composite(sh, (pos[0] + 6, pos[1] + 10))
    glow = Image.new('RGBA', mask.size, (255, 190, 90, 0)); glow.putalpha(mask.filter(ImageFilter.GaussianBlur(24)).point(lambda v: int(v * 0.5)))
    im.alpha_composite(glow, pos)
    edge = Image.new('RGBA', mask.size, (70, 36, 6, 0)); edge.putalpha(mask.filter(ImageFilter.MaxFilter(5)))
    im.alpha_composite(edge, pos)
    face = grad.convert('RGBA'); face.putalpha(mask); im.alpha_composite(face, pos)
    hi = Image.new('RGBA', mask.size, (255, 255, 255, 0))
    hi.putalpha(ImageChops.subtract(mask, ImageChops.offset(mask, 0, 3)).point(lambda v: int(v * 0.6))); im.alpha_composite(hi, pos)
    return y + h

def plain_line(im, text, font, y, fill, track=0, shadow=210):
    w, h = text_box(text, font, track); x = (W - w) // 2
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); draw_tracked(ImageDraw.Draw(sh), x + 2, y + 4, text, font, (0, 0, 0, shadow), track)
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(7)))
    draw_tracked(ImageDraw.Draw(im), x, y, text, font, fill, track)
    return y + h

def rule(im, y, half=110):
    d = ImageDraw.Draw(im)
    for i in range(half):
        a = int(255 * (1 - i / half))
        d.line([(W // 2 - i, y), (W // 2 - i, y + 2)], fill=GOLD + (a,)); d.line([(W // 2 + i, y), (W // 2 + i, y + 2)], fill=GOLD + (a,))
    d.polygon([(W // 2, y - 8), (W // 2 + 8, y + 1), (W // 2, y + 10), (W // 2 - 8, y + 1)], fill=GOLD + (255,))

def haze(im, y0, y1, amt=110):
    """A soft warm haze behind the words so they read — light shading, never a black band."""
    hz = Image.new('L', (W, H), 0); ImageDraw.Draw(hz).ellipse([-160, y0, W + 160, y1], fill=amt)
    lay = Image.new('RGBA', (W, H), (45, 24, 10, 0)); lay.putalpha(hz.filter(ImageFilter.GaussianBlur(100))); im.alpha_composite(lay)

def title_card(bg, ep_no, title_lines, ref, out):
    im = grade(cover(bg))
    haze(im, 940, 1460)
    y = plain_line(im, 'WAIT, WHAT DOES THAT MEAN?', ImageFont.truetype(POPM, 36), 990, CREAM, track=9)
    rule(im, y + 24); y += 50
    for ln in title_lines: y = gold_line(im, ln, lora(128), y) - 10
    plain_line(im, f'EPISODE {ep_no}   ·   {ref.upper()}', ImageFont.truetype(POPM, 34), y + 22, CREAM, track=6)
    im.convert('RGB').save(out, quality=95)

def end_card(bg, next_lines, out):
    im = grade(cover(bg), lift=1.05)
    haze(im, 280, 1340, 120)
    y = plain_line(im, 'COMING NEXT', ImageFont.truetype(POPM, 42), 380, CREAM, track=14)
    rule(im, y + 24); y += 54
    for ln in next_lines: y = gold_line(im, ln, lora(116), y) - 10
    plain_line(im, 'Wait, What Does That Mean?', ImageFont.truetype(POPR, 38), y + 22, CREAM)
    by, bw, bh = 1020, 560, 112
    btn = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(btn).rounded_rectangle([(W - bw) // 2, by, (W + bw) // 2, by + bh], 56, fill=(214, 0, 0, 255))
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sh.putalpha(btn.split()[3].filter(ImageFilter.GaussianBlur(16)).point(lambda v: int(v * 0.6)))
    im.alpha_composite(sh, (0, 8)); im.alpha_composite(btn)
    f = ImageFont.truetype(POP, 50); d = ImageDraw.Draw(im); w = d.textlength('SUBSCRIBE', font=f)
    d.text(((W - w) / 2, by + 22), 'SUBSCRIBE', font=f, fill=(255, 255, 255))
    plain_line(im, '@CommunityCovenantApp', ImageFont.truetype(POPM, 44), by + 148, CREAM)
    plain_line(im, 'Read along free: covenant.crispusmundo.com', ImageFont.truetype(POPR, 34), by + 214, CREAM)
    im.convert('RGB').save(out, quality=95)

if __name__ == '__main__':
    title_card('img/x3_b.webp', 3, ['Stiff-Necked', 'People'], 'Exodus 32–34', 'new_title_sample.jpg')
    end_card('img/x3_c.webp', ['Third and Fourth', 'Generation'], 'new_end_sample.jpg')

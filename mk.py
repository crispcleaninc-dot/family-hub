from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, sys
W,H=1280,720
SERIF='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
SANS='/usr/share/fonts/truetype/google-fonts/ofl/sourcesans3/SourceSans3[wght].ttf'
def F(p,s,w=None):
    f=ImageFont.truetype(p,s)
    if w:
        try:f.set_variation_by_axes([w])
        except Exception:pass
    return f
def make(name, big, small, tag):
    im=Image.new('RGB',(W,H),(30,20,45)); d=ImageDraw.Draw(im)
    # warm light from upper right (presence / glory)
    glow=Image.new('L',(W,H),0); g=ImageDraw.Draw(glow)
    for r in range(700,0,-10): g.ellipse([980-r,120-r,980+r,120+r],fill=int(255*(1-r/700)**2))
    gold=Image.new('RGB',(W,H),(233,190,110)); im=Image.composite(gold,im,glow.filter(ImageFilter.GaussianBlur(30)))
    # rays
    rays=Image.new('L',(W,H),0); rd=ImageDraw.Draw(rays)
    for k in range(9):
        a=math.radians(110+k*9); rd.polygon([(980,120),(980+1600*math.cos(a-0.03),120+1600*math.sin(a-0.03)),(980+1600*math.cos(a+0.03),120+1600*math.sin(a+0.03))],fill=40)
    im=Image.composite(Image.new('RGB',(W,H),(255,236,190)),im,rays.filter(ImageFilter.GaussianBlur(12)))
    d=ImageDraw.Draw(im)
    # left dark panel for text
    pan=Image.new('L',(W,H),0); ImageDraw.Draw(pan).rectangle([0,0,760,H],fill=170); im=Image.composite(Image.new('RGB',(W,H),(30,20,45)),im,pan.filter(ImageFilter.GaussianBlur(40))); d=ImageDraw.Draw(im)
    y=110
    d.text((60,60),tag,font=F(SANS,40,800),fill=(233,190,110))
    for i,line in enumerate(big):
        f=F(SERIF,108 if len(line)<11 else 92)
        d.text((60,y+10),line,font=f,fill=(255,255,255),stroke_width=4,stroke_fill=(20,12,30)); y+=128
    d.text((60,y+16),small,font=F(SANS,44,700),fill=(245,239,228))
    # LIVE badge
    d.rounded_rectangle([60,H-110,250,H-46],radius=14,fill=(204,0,0)); d.text((88,H-104),'● LIVE',font=F(SANS,44,800),fill='white')
    im.save('/home/claude/thumbs/%s.jpg'%name,quality=90)
make('en',['HIS PRESENCE','GOES WITH','YOU'],'Scripture read aloud · Exodus 33:14','COMMUNITY COVENANT')
make('fr',['SA PRÉSENCE','MARCHE','AVEC TOI'],'Écritures lues à voix haute · Exode 33:14','COMMUNITY COVENANT')
make('es',['SU PRESENCIA','VA','CONTIGO'],'Escrituras en voz alta · Éxodo 33:14','COMMUNITY COVENANT')
make('sw',['UWEPO WAKE','UKO','NAWE'],'Maandiko kwa sauti · Kutoka 33:14','COMMUNITY COVENANT')

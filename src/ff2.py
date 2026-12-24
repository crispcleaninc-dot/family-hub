import json, os, glob, sys
from eps import *
import eps, ep1
T2='/home/claude/fb2/v/'; ep1.V=T2; LB='/home/claude/lib2/'; TL='/home/claude/tso/lib/'
for f in ('ff2','ff2b','ff2c','ff2g','ff3'):
    p=f'/home/claude/ts/ep/{f}/lines.json'
    if not os.path.exists(p): p='/tmp/'+f+'.json'
    ep1.DT.update({k:t for k,t,_ in json.load(open(p))['en0']})
if os.path.exists('asr_ff2.json'): ep1.R.update(json.load(open('asr_ff2.json')))
rep.extend([('Space X','SpaceX'),('twenty twenty-five','2025'),('twenty twenty-eight','2028'),('a U S citizen','a U.S. citizen'),('a thousand dollars','$1,000'),('A thousand dollars','$1,000'),('the thousand dollars','the $1,000'),('Form forty-five forty-seven','Form 4547'),('Trump Accounts dot gov','TrumpAccounts.gov'),('two thousand nine','2009'),('January first','January 1'),('five twenty-nine','529'),('S S I','SSI'),('three hundred dollars','$300'),
 ('Luke fourteen','Luke 14'),('W twos','W-2s'),('W two','W-2'),('I R S dot gov','IRS.gov'),('I R S','IRS'),('First Kings, twenty-one','1 Kings 21'),('nineteen sixty-eight','1968'),('John chapter six','John 6'),('twenty twenty-six','2026'),('I D,','ID,'),('ten ninety-nines','1099s'),('Isaiah fifty-five','Isaiah 55'),('ninety-five thousand dollars','$95,000'),('seventy thousand dollars','$70,000'),('Joshua nine','Joshua 9'),('P T I N','PTIN'),('Second Chronicles twenty','2 Chronicles 20'),('Romans twelve','Romans 12'),('seven percent','7%'),('three thousand at','$3,000 at'),('Type, claimed. Or type, not yet','Type “claimed.” Or type “not yet”'),('Type, self,','Type SELF'),('Type, help,','Type HELP'),('type, received','type “received”'),('Type, free,','Type FREE'),('Five thousand men','5,000 men')])
def x(p,slow=1.55,z=1,xo=.5,st=0,ln=3.5):
    if p=='to4' and st==0: st=1.1   # library or new scene
    e,n=p.split('/') if '/' in p else ('new',p)
    f=T2+n+'.mp4' if e=='new' else next(q for q in (LB+f'{e}/{n}.mp4',TL+f'{e}/{n}.mp4',f'/home/claude/{e}/{n}.mp4') if os.path.exists(q))
    return (f,st,min(ln,3.5-st),slow,z,xo)
def fitv(key,vis,lead=.25,tail=.35,**kw):
    """stretch the slow-motion a little so the scenes cover the line"""
    D=dur(T2+f'en_{key}.wav')+lead+tail; have=sum(v[2]*v[3] for v in vis); r=D/have
    if r>1.0: vis=[(a,b,c,round(d*min(r*1.01,1.32),3),e,f) if '/ffc/' not in a else (a,b,c,round(d*min(r*1.01,1.32),3),e,f) for a,b,c,d,e,f in vis]
    if r>1.33: print('STRETCH',key,round(D,1),round(have,1),round(r,2))
    return L(key,vis,lead,tail,**kw)
def end2(card,key,extra=1.0):
    f=T2+f'en_{key}.wav'; d=dur(f); return dict(d=d+.4+extra,card=card,aud=[(f,.4,0,d,gain(f,0,d))])
def T_(): return 0
S_='FAITH AND FINANCE'
import re as _re
def phrases2(text,n=7):
    out=[]
    for q in _re.findall(r'.+?[.?!:;,]+[”"]?(?=\s|$)|.+$',text):
        ws=q.split()
        if out and len(out[-1].split())+len(ws)<=n: out[-1]+=' '+' '.join(ws)
        else:
            if len(ws)>n+2:
                a=-(-len(ws)//(n+1)); m=-(-len(ws)//a)
                while len(ws)>m: out.append(' '.join(ws[:m])); ws=ws[m:]
            out.append(' '.join(ws))
    return out
ep1.phrases=phrases2
def base(key,vis,**kw): return fitv(key,vis,**kw)
def ffT():
    tcard(grab(T2+'gb2.mp4',1.6,'fa1.png'),['STUCK ON','THE NAME'],'TRUMP ACCOUNTS  ·  2 KINGS 5','ft1.png')
    ecard(grab(T2+'gb3.mp4',1.6,'fa2.png'),'WHAT’S IN THE BOX?',['CLAIMED?','NOT YET?'],'Look it up at TrumpAccounts.gov','fe1.png')
    return [base('d1',[x('gb1'),x('xm1/xm1_a',1.6)]),base('d2',[x('gb2',1.7,1.45)]),dict(d=3.0,card='ft1.png'),
     base('d3',[x('na1'),x('esther/c01')]),base('d4',[x('na2',1.6,1.35,.9),x('na1',1.6,1.35,.6)]),
     base('d5',[x('na1',1.6,1.25,.5)],verse='2 Kings 5:12',whole='Are not Abana and Pharpar, rivers of Damascus, better than all the waters of Israel?'),
     base('d6',[x('na2',1.6),x('na2',1.5,1.4,.5)]),base('d7',[x('na2',1.6,1.25,.1),x('na3',1.7,1.15,.5,1.0)]),
     base('d8',[x('gb3'),x('xm1/xm1_a',1.6,1.3),x('xm2/xm2_a')]),base('d18',[x('gb5',1.6),x('xm2/xm2_a',1.6,1.3)]),
     base('d9',[x('wli1/wli1_a'),x('gb5',1.6,1.2)]),base('d10',[x('gb3',1.5),k('h1',0,4.9,1.4),k('h1',5.05,4.9,1.1)]),
     base('d11',[x('wli1/wli1_a',1.6,1.35),k('h1',10.05,4.9,1.3)],step=('1','Claim it yourself, free')),
     base('d12',[x('to3',1.7),x('to3',1.6,1.4)],step=('2','Born in 2009? Hurry')),
     base('d13',[k('h1',5.05,4.9,1.4),x('to4',1.9,1.25,1)],step=('3','Compare before you add money')),
     base('d14',[x('ta2',1.6),x('to4',1.9)]),base('d15',[x('gb4',1.6,1.35,.5),x('gb2',1.5,1.6)]),
     base('d16',[x('wli1/wli1_e'),x('na3',1.6,1.3,.5,1.0),x('gb3',1.6)]),end2('fe1.png','d17')]
def ff2_():
    tcard(grab(T2+'to1.mp4',1.6,'fa3.png'),['SIT DOWN','FIRST'],'EPISODE 2  ·  LUKE 14','ft2.png'); ecard(grab(T2+'to4.mp4',1.6,'fa4.png'),'WHICH ONE ARE YOU?',['TYPE SELF','OR HELP'],'New videos all tax season','fe2.png')
    return [base('e1',[x('to1'),x('tb3')]),dict(d=3.0,card='ft2.png'),base('e2',[x('wli1/wli1_e'),x('tb3',1.6,1.1)]),
     base('e3',[x('to1',1.6,1.3,.8),x('tb2',1.6)],verse='Luke 14:28',whole='For which of you, intending to build a tower, sitteth not down first, and counteth the cost, whether he have sufficient to finish it?'),
     base('e4',[x('tb2',1.6,1.35)]),base('e5',[x('tb3',1.6,1.2),x('tb2',1.6,1.15),x('fe1/fe1_b',1.6),x('loaves/c04',1.6)]),
     base('e6',[x('to3'),x('to3',1.6,1.45),x('fr1',1.6)]),base('e7',[k('h1',0,4.95,1.4),k('h1',5.05,4.9,1.3)],step=('1','Is it simple?')),
     base('e8',[x('ta2')],step=('2','Can you get it done free?')),base('e9',[k('r1',0,3.3,1.3),x('ff_f' if 0 else 'to3',1.5,1.6)],step=('3','Did something big happen?')),
     base('e10',[x('to4',1.9),x('gi3',1.6)]),base('e11',[k('h1',10.05,4.9,1.5),x('to4',1.9,1.3,1),x('wli1/wli1_e',1.6,1.3)]),end2('fe2.png','e12')]
def ff3_():
    tcard(grab(T2+'nb2.mp4',1.6,'fa5.png'),['NABOTH’S','VINEYARD'],'EPISODE 3  ·  1 KINGS 21','ft3.png'); ecard(grab(T2+'nb6.mp4',1.6,'fa6.png'),'SHARE THIS WITH AN ELDER',['THEY HAVE','A STORY'],'Faith and Finance','fe3.png')
    return [base('g1',[x('nb1',1.7,1.2,.4,1.35),x('esther/c10',1.6),x('nb1',1.7,1.6,.45,1.5)]),dict(d=3.0,card='ft3.png'),base('g2',[x('nb2',1.6),x('nb2',1.6,1.35)]),
     base('g3',[x('nb2',1.6,1.8,.4)],verse='1 Kings 21:3',whole='The Lord forbid it me, that I should give the inheritance of my fathers unto thee.'),
     base('g4',[x('nb2',1.6,1.2),x('nb4',1.6),x('nb4',1.6,1.4)]),base('g5',[x('esther/c10',1.6,1.2),x('nb3',1.6)]),
     base('g6',[x('nb3',1.6,1.4)],verse='1 Kings 21:19',whole='Hast thou killed, and also taken possession?'),base('g7',[x('nb4',1.6,1.7),x('nb3',1.6)]),
     base('g8',[x('nb5',1.6),x('nb5',1.6,1.35,.2),x('nb6',1.6)]),base('g9',[x('nb6',1.6,1.35),x('nb5',1.6,1.8,0)]),
     base('g10',[x('nb5',1.6,1.6,.1),k('h1',0,4.95,1.5)],step=('1','Keep everything')),base('g11',[k('h1',5.05,4.9,1.4)],step=('2','Ask for a second look at the value')),
     base('g12',[k('h1',10.05,4.9,1.4)],step=('3','File free with HUD: 800-669-9777')),base('g13',[x('nb6',1.6),x('wli1/wli1_e',1.6),x('nb2',1.6)]),end2('fe3.png','g14')]
def ff4_():
    tcard(grab(TL and LB+'loaves/c06.mp4',1.6,'fa7.png'),['GATHER THE','FRAGMENTS'],'EPISODE 4  ·  JOHN 6','ft4.png'); ecard(grab(T2+'fr1.mp4',1.0,'fa8.png'),'WHERE IS YOURS?',['YOU KNOW','THE DRAWER'],'Faith and Finance','fe4.png')
    return [base('h1',[x('loaves/c09'),x('loaves/c08')]),base('h2',[x('loaves/c08',1.6,1.4)],verse='John 6:12',whole='Gather up the fragments that remain, that nothing be lost.'),dict(d=3.0,card='ft4.png'),
     base('h3',[x('wli1/wli1_e'),x('loaves/c06'),x('loaves/c07'),x('loaves/c02')]),base('h4',[x('fr3',1.6),x('dj2',1.6),x('fr1',1.6)]),base('h5',[x('fr1',1.6,1.4),x('to3',1.6)]),
     base('h6',[x('fr2',1.6),x('fr2',1.6,1.4)]),base('h7',[k('h1',0,4.95,1.6)],step=('1','Who you are')),base('h8',[k('h1',5.05,4.9,1.5),x('p8' if 0 else 'fr3',1.6,1.3)],step=('2','What came in')),
     base('h9',[k('h1',10.05,4.9,1.4),x('fr2',1.6,1.25)],step=('3','What went out')),base('h10',[x('wli1/wli1_a',1.7)],step=('4','Your bank numbers')),
     base('h11',[k('r1',0,3.3,1.4),x('to3',1.6,1.35)]),base('h12',[x('loaves/c02',1.6),x('loaves/c03',1.6),x('loaves/c11',1.6)]),end2('fe4.png','h13')]
def ff5_():
    tcard(grab(T2+'ta2.mp4',1.6,'fa9.png'),['CAN I FILE','FOR FREE?'],'ASK FAITH AND FINANCE  ·  ISAIAH 55','ft5.png'); ecard(grab(T2+'gb4.mp4',1.6,'fb1.png'),'SEND THIS TO ONE PERSON',['TYPE','FREE'],'Start at IRS.gov','fe5.png')
    return [base('i1',[x('gb4'),x('to3',1.6,1.2)]),dict(d=2.8,card='ft5.png'),base('i2',[x('wli1/wli1_e',1.6),x('to3',1.6,1.35)]),
     base('i3',[x('ta1',1.7),x('ta1',1.6,1.35)],verse='Isaiah 55:1',whole='He that hath no money; come ye, buy, and eat; yea, come, buy wine and milk without money and without price.'),
     base('i4',[x('ta1',1.7,1.2,.8),x('loaves/c09',1.6)]),base('i5',[k('h1',10.05,4.9,1.7),x('wli1/wli1_a',1.6)],step=('1','IRS Free File: $95,000 or less')),
     base('i6',[x('ta2',1.6),x('ta2',1.6,1.35,.2)],step=('2','IRS-certified volunteers')),base('i7',[x('to4',1.9)],step=('3','Military? MilTax')),
     base('i8',[x('wli1/wli1_g',1.6),x('gb4',1.6,1.3),x('ta2',1.6,1.2)]),end2('fe5.png','i9')]
def ff6_():
    tcard(grab(T2+'gi1.mp4',1.6,'fb2.png'),['MOLDY','BREAD'],'ASK FAITH AND FINANCE  ·  JOSHUA 9','ft6.png'); ecard(grab(T2+'gi2.mp4',1.6,'fb3.png'),'CHECK BEFORE YOU SIGN',['SEEN ANY','MOLDY BREAD?'],'Leave the names out','fe6.png')
    return [base('j1',[x('gi1'),x('gi2')]),dict(d=2.8,card='ft6.png'),base('j2',[x('gi3',1.6),x('to3',1.5,1.4)]),base('j3',[x('gi1',1.6,1.3),x('wwm108/w8_j',1.6),x('fe1/fe1_e',1.6)]),
     base('j4',[x('gi2',1.7,1.3)],verse='Joshua 9:14',whole='And the men took of their victuals, and asked not counsel at the mouth of the Lord.'),
     base('j5',[x('gi2',1.6),x('gi1',1.6,1.6),x('fe1/fe1_b',1.6),x('archers/c02',1.6)]),base('j6',[x('gi3',1.6,1.2),x('gi2',1.6,1.6)],step=('1','They won’t sign your return')),
     base('j7',[x('gi3',1.7,1.5,.2)],step=('2','No PTIN on the return')),base('j8',[x('gi3',1.6),x('to3',1.6)],step=('3 ' [:1],'Fee is a cut of the refund, or big promises')),
     base('j9',[x('to4',1.9),x('wli1/wli1_e',1.6,1.3)]),end2('fe6.png','j10')]
def ff7_():
    tcard(grab(T2+'je1.mp4',3.1,'fb4.png'),['PUT SOME','STRUCTURE ON IT'],'EPISODE 5  ·  EXODUS 18','ft7.png'); ecard(grab(T2+'je3.mp4',1.6,'fb5.png'),'WHICH ONE FIRST?',['TYPE 1, 2, 3,','4 OR 5'],'Faith and Finance','fe7.png')
    return [base('k1',[x('fr1'),x('to3'),x('fr3')]),dict(d=3.0,card='ft7.png'),base('k2',[x('je1',1.6,2.0,.4),x('moses/c10',1.6)]),base('k3',[x('je1',1.6,2.2,.45),x('moses/c11',1.6),x('je2',1.6,2.0,.4)]),
     base('k4',[x('je2',1.7,2.1,.3)],verse='Exodus 18:17-18',whole='The thing that thou doest is not good. Thou wilt surely wear away.'),base('k5',[x('je2',1.6,2.0,.7),x('gb4',1.5),x('moses/c12',1.6)]),
     base('k6',[k('h1',0,4.95,1.6),k('h1',5.05,4.9,1.5)],step=('1','Whose name is on it?')),base('k7',[x('bo1',1.6),x('bo1',1.6,1.35),x('gi3',1.6)],step=('2','Who is on your board?')),
     base('k8',[x('esther/c03',1.6),x('to4',1.9)],step=('3','Stop fighting alone')),base('k9',[x('fr2',1.6)],step=('4','Pray, then file it')),
     base('k10',[x('trp1/trp1_a',1.6),x('wli1/wli1_a',1.6)],step=('5','Don’t shop while you’re upset')),base('k11',[x('wli1/wli1_e',1.6),x('je3',1.6)]),end2('fe7.png','k12')]
rep.extend([('Matthew seventeen','Matthew 17'),('two, one, one','211')])
def ff8_():
    tcard(grab(T2+'pf3.mp4',1.0,'fb6.png'),['THE FISH THAT','PAID THE TAX'],'EPISODE 6  ·  MATTHEW 17','ft8.png'); ecard(grab(T2+'pf4.mp4',2.6,'fb7.png'),'WHAT’S YOUR HOOK?',['WHAT CAN','YOU DO?'],'New videos all tax season','fe8.png')
    return [base('l1',[x('bp1',1.6,1.15,.5,0,2.0),x('bp2',1.6)]),dict(d=3.0,card='ft8.png'),base('l2',[x('wli1/wli1_e',1.6),x('pf4',1.6,1.25)]),
     base('l3',[x('pf1',1.6),x('pf1',1.6,1.6,.35),x('pf5',1.6,1.5,.3)]),base('l4',[x('pf2',1.7,1.62,.3)]),
     base('l5',[x('pf3',1.7),x('pf3',1.6,1.35)],verse='Matthew 17:27',whole='Go thou to the sea, and cast an hook, and take up the fish that first cometh up; and when thou hast opened his mouth, thou shalt find a piece of money.'),
     base('l6',[x('pf3',1.6,1.6,.4),x('loaves/c06',1.6),x('pf2',1.6,2.0,.9)]),base('l7',[x('pf4',1.7),x('pf5',1.6,1.15)]),
     base('l8',[x('pf4',1.6,1.45,.5),x('bp2',1.6,1.3),x('bp5',1.5)]),base('l9',[x('bp3',1.7),x('bp3',1.6,1.35)],step=('1','Open every envelope')),
     base('l10',[x('to3',1.6),x('bp4',1.6,1.8,.7)],step=('2','Roof, lights, food, ride first')),base('l11',[x('bp4',1.7,2.0,.8),x('ta2',1.6)],step=('3','Call 211. It’s free')),
     base('l12',[k('h1',0,4.95,1.5),k('h1',5.05,4.9,1.5)],step=('4','File, even if you can’t pay')),base('l13',[x('bp5',1.6),x('bp6',1.6,1.2,0),x('fr2',1.6)],step=('5','Use what you know')),
     base('l14',[x('wli1/wli1_e',1.6,1.3),x('bp3',1.6,1.6)]),end2('fe8.png','l15')]
EP={'8':('FF_Ep6_Fish',ff8_,'soft1','cs1',7),'T':('FF_Trump_Accounts',ffT,'cs1','soft2',7),'2':('FF_Ep2_SitDown',ff2_,'cs2','hymn2',5),'3':('FF_Ep3_Naboth',ff3_,'cs2','soft1',8),'4':('FF_Ep4_Fragments',ff4_,'soft1','cs1',4),'5':('FF_Ask_Free',ff5_,'soft2','cs1',5),'6':('FF_Ask_MoldyBread',ff6_,'cs1','soft2',6),'7':('FF_Ep5_Structure',ff7_,'cs2','soft1',6)}
if __name__=='__main__':
    for w in sys.argv[1:]:
        n,fn,m1,m2,c=EP[w]; go(n,fn(),m1,m2,c)

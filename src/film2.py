from fb import *
V='/home/claude/v_jm2/en_'
F=Film(2,[('f2a',0,14.9),('f2b',10.0,13.88),('f2b',16.1,19.8),('f2a',12.3,14.9,(1.5,.8,.66)),('f2a',4.8,7.2,(1.5,.28,.4)),('f2a',7.0,9.7,(1.5,.75,.35)),('f2a',9.7,13.2,(1.3,.7,.45)),
 ('b',.4,3.6),('b',10.05,13.6),('f2b',16.1,19.8,(1.45,.3,.55)),('b',5.5,9.8),('d',10.6,13.58),('d',13.68,19.8)])
T=F.T; print([round(t,2) for t in T])
n1=9.7;n2=T[2]+.75;n3=T[3]+.7;n4=n3+10.0;n5=n4+7.35;n6=T[10]+.3;n7=T[11]+.25
F.NAR=[(V+'n1.wav',n1),(V+'n2.wav',n2),(V+'n3.wav',n3),(V+'n4.wav',n4),(V+'n5.wav',n5),(V+'n6.wav',n6),(CTA,n7)]
print([round(t,2) for _,t in F.NAR],F.END)
F.AUD=[('f2a',0,9.6,0,1),('f2a',9.6,14.9,9.6,.45),('f2b',10.0,14.75,T[1],1),('f2b',16.1,19.8,T[2]+.85,.45),('b',.4,3.6,T[7],.35),('b',10.05,13.6,T[8],.35),('b',5.5,9.8,T[10],.35),('d',10.6,13.5,T[11],.35)]
F.title('A WISDOM REEL FILM',["Don't Just Say,",'Be Blessed'],.25,3.1,112)
F.cap(["We haven't eaten","since yesterday."],3.15,5.1);F.cap(["I'll be praying for you.","Be blessed."],7.0,9.3)
F.cap(['If someone is hungry and cold,'],n1,n1+2.5);F.cap(['telling them to be warm','and full doesn\'t help.'],n1+2.5,n1+5.65)
d=T[1]-10;F.cap(["I've got a pot on the stove.","Come on."],d+12.1,d+14.75)
F.cap(['Charity meets the actual need','in front of you.'],n2+.05,n2+3.4)
R='JAMES 2:15-16  KJV'
for s,e,l in [(0,2.15,['If a brother or sister be naked,']),(2.15,4.9,['and destitute of daily food,']),(4.9,6.35,['And one of you say unto them,']),(6.35,9.95,['Depart in peace,','be ye warmed and filled;'])]:F.cap(l,n3+s,n3+e,True,R)
for s,e,l in [(0,3.05,['notwithstanding ye give them not','those things']),(3.05,5.65,['which are needful to the body;']),(5.65,10.8,['what doth it profit?'])]:F.cap(l,n4+s,n4+e,True,R)
F.title('THINK ON THIS',['What real need','around you','can you meet?'],n6+.1,T[11]+.1,88,900)
F.cap(['Tell me in the comments.'],n7,n7+2.3)
F.end('DON\'T JUST SAY, BE BLESSED',T[12]+.1)
F.render([('cs6',17,0,6,0),('cs3',26,14,7,0),('cs6',24.4,F.END-24.4+.2,6,1)],'Dont_Just_Say_Be_Blessed_v1.mp4')

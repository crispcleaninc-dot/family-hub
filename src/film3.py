from fb import *
V='/home/claude/v_wd1/en_'
F=Film(3,[('f3b',0,15.3),('f3c',12.05,14.8),('f3b',15.42,19.8),('f3b',7.0,9.9,(1.5,.45,.35)),('f3c',9.85,11.9),('f3b',1.4,5.1,(1.4,.6,.4)),('f3b',17.5,19.8,(1.45,.3,.42)),
 ('a',8.6,11.6),('b',10.05,14.0),('f3c',12.05,14.8,(1.35,.55,.45)),('f3b',10.0,15.3)])
T=F.T; print([round(t,2) for t in T])
n1=6.2;n2=9.95;n3=13.4;n4=T[2]+.25;n5=n4+12.6;n6=T[7]+.3;n7=n6+6.35
F.NAR=[(V+'n1.wav',n1),(V+'n2.wav',n2),(V+'n3.wav',n3),(V+'n4.wav',n4),(V+'n5.wav',n5),(V+'n6.wav',n6),(CTA,n7)]
print([round(t,2) for _,t in F.NAR],F.END)
F.AUD=[('f3b',0,5.9,0,.6),('f3b',5.9,15.3,5.9,.4),('f3c',12.05,14.8,T[1],.35),('f3b',15.42,19.8,T[2],.3),('f3b',1.4,5.1,T[5],.3),('b',10.05,14,T[8],.3)]
F.title('A WISDOM REEL FILM',["The Widow's",'Two Coins'],.4,4.2,132)
F.cap(['A poor widow gave','two small coins,'],n1+.1,n1+2.5);F.cap(['all she had.'],n1+2.5,n1+3.6)
F.cap(['Jesus said she gave more','than all the rich.'],n2,n2+3.2);F.cap(['God measures what it cost you,'],n3,n3+2.6);F.cap(['not the size of the gift.'],n3+2.6,n3+4.2)
R='MARK 12:43  KJV'
for s,e,l in [(0,3.0,['And he called unto him','his disciples,']),(3.0,4.75,['and saith unto them,']),(4.75,6.75,['Verily I say unto you,']),(6.75,9.1,['That this poor widow','hath cast more in,']),(9.1,15.4,['than all they which have cast','into the treasury:'])]:F.cap(l,n4+s,min(n4+e,T[7]-.05),True,R)
F.title('THINK ON THIS',['What small gift','could you give that','would really cost','you something?'],n6+.1,n7-.1,82,840)
F.cap(['Tell me in the comments.'],n7,n7+2.3)
F.end("THE WIDOW'S TWO COINS",T[10]+.1)
F.render([('cs3',24.5,0,7,0),('cs6',24.4,max(21,F.END-24.4+.2),6,1)],'The_Widows_Two_Coins_v1.mp4')

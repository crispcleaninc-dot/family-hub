from bld import *
from films import join
def ep1():
    film('wws1',[
    ('ta','Her husband works for Herod. And tonight, she is about to help Jesus.',None,.6,[('n_coins',.2,0,0,1)]),
    ('tb','Twelve men walked with Him on the road. Somebody had to pay the way. Luke wrote down who.',None,2.9,[('n_road',0,0,0,1)]),
    ('tc',"And Joanna the wife of Chuza Herod's steward, and Susanna, and many others, which ministered unto him of their substance.",'LUKE 8:3  KJV',.4,[('n_coins',7,0,0,.31),('n_faces',.2,0,0,.69)]),
    ('talk2',[('Does your husband know?',1.0,2.4),('He knows I was sick.',3.6,4.9),("And he knows I'm not anymore.",5.9,7.6)],None,0,[('n_talk',1.5,0,0,1)]),
    ('td','Luke says these women had been healed. They knew exactly what He was worth.',None,.5,[('n6',4,0,0,1)]),
    ('te','Maybe nobody announced your name. God had Luke write down theirs.',None,1.2,[('n_kitchen',2.4,0,0,1)]),
    ('tf',"Remember Joanna. When everything falls apart, she's still here.",None,1.2,[('n_tomb',3.4,0,0,1)]),
    ('tg','Who helped you when nobody was watching?',None,.5,[('n_faces',4,0,0,1)])],
    ['cs3','cs1','soft1'],(('THE WOMEN WHO STAYED  ·  PART 1',['Of Their','Substance'],860,124),6.2,8.6),
    end('NEXT THURSDAY',["Martha's",'Open Door'],['Who helped you when nobody was watching?','Tell us in the comments.','SUB','covenant.crispusmundo.com']),('n_road',4,0,0),5.5)
ep1();join('wws1','The_Women_Who_Stayed_Part_1')

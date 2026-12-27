from bld import *
GOD="LABORERS TOGETHER"
def ident():
    L=9;run(['ffmpeg','-v','error','-y','-i','../c/w2g.mp4','-vf',"crop=540:960:262:0,scale=1080:1920:flags=lanczos,unsharp=5:5:0.4,setsar=1,format=yuv420p",'-t',str(L),'-c:v','libx264','-crf','14','id/v.mp4'])
    im=Image.new('RGBA',(W,H),(0,0,0,0));C.haze(im,1180,1640,150);y=1270
    for l in ['COMMUNITY','COVENANT']:y=C.gold_line(im,l,C.lora(128),y,track=6)-14
    C.rule(im,y+26,200);C.plain_line(im,'PRODUCTIONS',P(44),y+50,C.CREAM,track=20);im.save('id/t.png')
    run(['ffmpeg','-v','error','-y','-i','id/v.mp4','-loop','1','-framerate','24','-t','5','-i','id/t.png','-i','../c/w2.mp4','-f','lavfi','-i',f"aevalsrc='0.75*sin(2*PI*(44+30*exp(-6*t))*t)*exp(-1.5*t)':s=48000:d=4",'-i','../cs4.wav','-filter_complex',
     f"[1:v]format=rgba,fade=in:d=1:alpha=1,setpts=PTS+4.2/TB[t];[0:v][t]overlay=eof_action=pass,fade=in:d=0.5,fade=out:st={L-.7}:d=0.7,format=yuv420p[v];[2:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{L},volume=2dB,afade=t=out:st={L-2}:d=2[a];[3:a]aformat=channel_layouts=stereo,adelay=4200:all=1[b];[4:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{L},asetpts=PTS-STARTPTS,volume=-5dB,afade=t=in:d=0.5,afade=t=out:st={L-1.8}:d=1.8[m];[a][b][m]amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.85:level=0[ao]",
     '-map','[v]','-map','[ao]','-t',str(L),'-r','24','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','160k','-ar','48000','-movflags','+faststart','../Community_Covenant_Productions_logo.mp4'])
def join(a,out):
    run(['ffmpeg','-v','error','-y','-i',f'../{a}.mp4','-i','../Community_Covenant_Productions_logo.mp4','-filter_complex','[0:v]setsar=1[a];[1:v]setsar=1[b];[a][0:a][b][1:a]concat=n=2:v=1:a=1[v][o]','-map','[v]','-map','[o]','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','160k','-movflags','+faststart',f'../{out}.mp4']);print(out,dur(f'../{out}.mp4'),os.path.getsize(f'../{out}.mp4')>>20)
M6=os.environ.get('M6','m6a')
def why():
    film('why',[
    ('m1','Not everything dressed like a sheep belongs to the flock.',None,.5,[('w3',0,.5,.5,1)]),
    ('m2',"Beware of false prophets, which come to you in sheep's clothing, but inwardly they are ravening wolves.",'MATTHEW 7:15  KJV',.5,[('w3',3.6,.5,.5,1)]),
    ('m3','That is why we do Faith and Findings. We take what people are saying, and we hold it up to the Word.',None,.4,[('h',0.1,0,0,1.1),('n3',2.5,0,0,1)]),
    ('m4',"You don't have to take my word for it. Read it for yourself.",None,.4,[('w1',5.4,.5,.55,1)]),
    ('m5','And Community Covenant? That one started with love. And with a loss.',None,.6,[('w5',.2,.5,.52,1)]),
    (M6,'My cousin Zipporah was a poet. She wrote about flowers that grow in the shade, flowers that get stepped on, and still want to live.',None,.5,[('h',5.6,0,0,.42),('n1',.6,0,0,1)]),
    ('m7','And she ended that poem with these words. “I am the unbreakable change.”','“THE WORLD IS FULL OF WOES”  ·  ZIPPORAH CYARS',.4,[('n1',6.6,0,0,1)]),
    ('m8','So we built a place where nobody has to sit in the dark by themselves.',None,.6,[('n4',4.6,0,0,1)]),
    ('m9',"Keep pushing one more day. Don't give up in God. You are not alone.",None,.4,[('n6',4,0,0,1)]),
    ('m10','And if tonight is heavy, call or text 988. Somebody will answer.',None,.5,[('w5',5.2,.5,.55,1)])],
    ['cs1','cs3','cs4'],(('FAITH & FINDINGS  ·  COMMUNITY COVENANT',['Why We','Do This'],900,124),0.35,.36),
    end('WOVEN TOGETHER WITH THOSE NEXT TO US',['Community','Covenant'],['covenant.crispusmundo.com','Faith and Findings Forum on Facebook','SUB','Need someone now? Call or text 988 (U.S.)']),('n9',1,0,0),6.5)
def why3():
    film('why3',[
    ('m1','Not everything dressed like a sheep belongs to the flock.',None,.5,[('w3',0,.5,.5,1)]),
    ('m2',"Beware of false prophets, which come to you in sheep's clothing, but inwardly they are ravening wolves.",'MATTHEW 7:15  KJV',.5,[('w3',3.6,.5,.5,1)]),
    ('m3','That is why we do Faith and Findings. We take what people are saying, and we hold it up to the Word.',None,.4,[('h',0.1,0,0,1.1),('n3',2.5,0,0,1)]),
    ('m4',"You don't have to take my word for it. Read it for yourself.",None,.4,[('w1',5.4,.5,.55,1)]),
    ('m5','And Community Covenant? That one started with love. And with a loss.',None,.6,[('w5',.2,.5,.52,1)]),
    (M6,'My cousin Zipporah was a poet. She wrote about flowers that grow in the shade, flowers that get stepped on, and still want to live.',None,.5,[('h',5.6,0,0,.42),('n1',.6,0,0,1)]),
    ('m7','And she ended that poem with these words. “I am the unbreakable change.”','“THE WORLD IS FULL OF WOES”  ·  ZIPPORAH CYARS',.4,[('n1',6.6,0,0,1)]),
    ('m8','So we built a place where nobody has to sit in the dark by themselves.',None,.6,[('n4',4.6,0,0,1)]),
    ('n9',"Read it with us. Pray with us. Don't give up in God. You are not alone.",None,.4,[('n9',3.2,0,0,1)])],
    ['cs1','cs3','cs4'],(('FAITH & FINDINGS  ·  COMMUNITY COVENANT',['Why We','Do This'],900,124),0.35,.36),
    end('WOVEN TOGETHER WITH THOSE NEXT TO US',['Community','Covenant'],['covenant.crispusmundo.com','Faith and Findings Forum on Facebook','SUB']),('n9',1,0,0),6.5)
def why2():
    film('why2',[
    ('m1','Not everything dressed like a sheep belongs to the flock.',None,.5,[('w3',0,.5,.5,1)]),
    ('m2',"Beware of false prophets, which come to you in sheep's clothing, but inwardly they are ravening wolves.",'MATTHEW 7:15  KJV',.5,[('w3',3.6,.5,.5,1)]),
    ('m3','That is why we do Faith and Findings. We take what people are saying, and we hold it up to the Word.',None,.4,[('h',0.1,0,0,1.1),('n3',2.5,0,0,1)]),
    ('m4',"You don't have to take my word for it. Read it for yourself.",None,.4,[('w1',5.4,.5,.55,1)]),
    ('m5t','And Community Covenant? That one started with love.',None,.6,[('w5',.2,.5,.52,1)]),
    ('n6',"There's a poet in my family. She wrote about flowers that grow in the shade.",None,.5,[('h',5.6,0,0,.42),('n1',2.2,0,0,1)]),
    ('m7','And she ended that poem with these words. “I am the unbreakable change.”','FROM A FAMILY POEM',.4,[('n1',6.6,0,0,1)]),
    ('n8','So we built a place where people can study, ask, and pray together.',None,.6,[('n5',1,0,0,1),('n2',5,0,0,1)]),
    ('n9',"Read it with us. Pray with us. Don't give up in God. You are not alone.",None,.4,[('n9',3.2,0,0,1)])],
    ['cs1','cs3','cs4'],(('FAITH & FINDINGS  ·  COMMUNITY COVENANT',['Why We','Do This'],900,124),0.35,.36),
    end('WOVEN TOGETHER WITH THOSE NEXT TO US',['Community','Covenant'],['covenant.crispusmundo.com','Faith and Findings Forum on Facebook','SUB']),('n9',1,0,0),6)
def call():
    film('call',[
    ('c1','I am not looking for followers.',None,.4,[('h',8.9,0,0,1)]),
    ('c2',"I'm a case manager. My work is care at home, supporting people, and standing up for the patient.",None,.5,[('n7',2.6,0,0,1)]),
    ('c3',"I'm also a certified Scrum Master. That sounds like a boss. It isn't. The job is to serve the team.",None,.4,[('h',1.2,0,0,1)]),
    ('c4',"I tell the people who work with me the same thing. I'd rather you ask, than be stuck.",None,.4,[('n4',2.6,0,0,1)]),
    ('c5','We build people who build others.',None,.4,[('n9',0,0,0,1)]),
    ('c6','For we are labourers together with God.','1 CORINTHIANS 3:9  KJV',.5,[('n9',3.4,0,0,1)]),
    ('c7',"So nobody here is under me. You don't answer to me. You answer to God.",None,.5,[('w4',0,.42,.46,1)]),
    ('c8','Pray on your own. Open the Bible on your own. Seek Him for your own healing.',None,.4,[('n2',5,0,0,1),('n3',0,0,0,1.1),('n6',6.6,0,0,1.2)]),
    ('c9','Then come walk beside us. One day at a time.',None,.4,[('n5',1.4,0,0,1)])],
    ['cs4','cs3','cs1'],None,
    end('YOU ARE INVITED',['Laborers','Together'],['No leaders to chase. No one above you.','Seven days. Walk them yourself.','SUB','covenant.crispusmundo.com']),('n9',5,0,0),5.5)
def day(i,dn,big,a,b,c,ref,sa,sb,sc,mu,z):
    film(f'day{i}',[(f'd{i}a',a,None,.45,[sa]),(f'd{i}b',b,ref,.5,sb),(f'd{i}c',c,None,.5,sc),('z','We are laborers together. Walk it out today.',None,.45,[z])],
    mu,None,end(f'LABORERS TOGETHER  ·  {dn}',big,['SUB','covenant.crispusmundo.com'],104),('n9',4.5,0,0),3.6)
def days():
    day(1,'SUNDAY',['Pray Your','Own Prayer'],'Nobody can pray your prayer for you.','But thou, when thou prayest, enter into thy closet, and when thou hast shut thy door, pray to thy Father which is in secret.','Today, ten minutes. Door shut. Phone down. Tell Him the truth.','MATTHEW 6:6  KJV',('h',.1,0,0,1),[('n2',0,0,0,1)],[('n2',7.2,0,0,.55),('w5',1,.48,.5,1)],['soft1','soft2'],('h',5.6,0,0,1))
    day(2,'MONDAY',['Read It','Yourself'],"Don't take my word for it. Check me.",'They received the word with all readiness of mind, and searched the scriptures daily, whether those things were so.','Today, open one chapter before you open one app. Write down one question.','ACTS 17:11  KJV',('h',9,0,0,1),[('n3',0,0,0,1)],[('w1',.1,.42,.6,.9),('n3',7,0,0,.6)],['soft2','soft3'],('h',2.2,0,0,1))
    day(3,'TUESDAY',['Ask,','Then Knock'],"I'd rather you ask, than be stuck.",'Ask, and it shall be given you. Seek, and ye shall find. Knock, and it shall be opened unto you.',"Today, ask God the question you've been hiding. Then ask a person for the help you need.",'MATTHEW 7:7  KJV',('h',6.2,0,0,1),[('n4',.6,0,0,1)],[('n6',3.4,0,0,1),('n7',5,0,0,.8)],['soft3','soft1'],('h',10,0,0,1))
    day(4,'WEDNESDAY',['Carry','Your Own'],"I can walk beside you. I can't walk for you.",'For every man shall bear his own burden.','Today, pick one thing that is yours to fix. Take the first step before noon.','GALATIANS 6:5  KJV',('h',1.8,0,0,1),[('n5',.4,0,0,1)],[('n5',4.8,0,0,1)],['cs3','soft2'],('h',7.6,0,0,1))
    day(5,'THURSDAY',['Seek Your','Healing'],"Seek God for your own healing. You don't need anybody's permission.",'He healeth the broken in heart, and bindeth up their wounds.','Today, tell Him what hurts. And keep your appointment. Prayer and your doctor can sit at the same table.','PSALM 147:3  KJV',('h',4,0,0,1),[('n6',0,0,0,1)],[('n6',5,0,0,.8),('n1',4,0,0,1)],['soft1','soft3'],('h',9.6,0,0,1))
    day(6,'FRIDAY',['Show Up','For One'],"Care is not a title. It's showing up.",'By love, serve one another.',"Today, one person. One call, one meal, one ride. And don't post about it.",'GALATIANS 5:13  KJV',('h',9.4,0,0,1),[('n7',0,0,0,1)],[('n7',4,0,0,1)],['soft2','cs3'],('h',3.4,0,0,1))
    day(7,'SATURDAY',['Lay It','Down'],'You are not behind. Rest is part of the work.','Come ye yourselves apart into a desert place, and rest a while.','Today, put it down. Let God hold it.','MARK 6:31  KJV',('h',5.6,0,0,1),[('n8',0,0,0,1)],[('n8',5.6,0,0,1)],['soft3','soft1'],('h',.1,0,0,1))
if __name__=='__main__':
    for a in sys.argv[1:]:eval(a)

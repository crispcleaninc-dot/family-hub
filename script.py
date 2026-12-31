# Fresh Anointing Party: every spoken line. Program second 0 = 11:02:00 PM Eastern.
# seg: (id, start_second, title, [items]); item = ('s', text) spoken | ('v', text, ref) verse | ('w', secs, text) wait with text on screen
ET,CT,MT=3480,7080,10680
P=lambda m,s=0:m*60+s
CL="In the name of the Father, thank You, Father, in advance. It's already done."
SEG=[
('open',0,'Welcome',[
 ('s',"Happy New Year's Eve! Welcome to the Fresh Anointing Party!"),
 ('s',"If you're in Puerto Rico, the Dominican Republic, Trinidad, or Barbados, it's already twenty twenty-seven where you are. Happy New Year!"),
 ('s',"Nairobi, Lagos, London, you beat all of us to it. Happy New Year to you too!"),
 ('s',"This is a celebration. So get comfortable, turn it up, and get your people in the room."),
 ('v',"This is the day which the Lord hath made; we will rejoice and be glad in it.","Psalm 118:24"),
 ('s',"Here's the plan. We've got music, Bible games, and prayers so simple you can take them home and use them every day."),
 ('s',"And we are counting down more than once! Midnight Eastern. Midnight Central. Midnight Mountain."),
 ('s',"First things first. Where are you watching from? Put your city in the comments, and let's see how far this party goes.")]),
('oil',P(8),'What Is Fresh Oil?',[
 ('s',"Let me tell you why we call this the Fresh Anointing Party."),
 ('s',"David was the youngest. He was out with the sheep. Nobody even called him to the table."),
 ('s',"But God had already picked him. And the oil came looking for him."),
 ('v',"Then Samuel took the horn of oil, and anointed him in the midst of his brethren: and the Spirit of the Lord came upon David from that day forward.","1 Samuel 16:13"),
 ('s',"From that day forward! That's my favorite part. Not just for one night. From that day forward."),
 ('v',"I shall be anointed with fresh oil.","Psalm 92:10"),
 ('s',"Fresh oil. Not last year's oil. So whatever you're walking into, you get to walk in fresh."),
 ('s',"Type the word fresh if you're ready for it!")]),
('g1',P(14),'Finish the Verse',[
 ('s',"It's game time! This one is called Finish the Verse."),
 ('s',"I start it, you finish it. Say it out loud, or race somebody in the comments. Ready?"),
 ('s',"Number one. The Lord is my shepherd."),('w',7,"The Lord is my shepherd; ..."),('s',"I shall not want! Psalm twenty-three."),
 ('s',"Number two. I can do all things."),('w',7,"I can do all things ..."),('s',"Through Christ which strengtheneth me! Philippians four, thirteen."),
 ('s',"Number three. This one is for my singers. Make a joyful noise."),('w',7,"Make a joyful noise ..."),('s',"Unto the Lord, all ye lands! Psalm one hundred."),
 ('s',"Number four. The joy of the Lord."),('w',7,"The joy of the Lord ..."),('s',"Is your strength! Nehemiah eight, ten."),
 ('s',"Last one, and it's for tonight. Weeping may endure for a night."),('w',8,"Weeping may endure for a night, ..."),('s',"But joy cometh in the morning! Psalm thirty, verse five."),
 ('s',"How many did you get? Put your score in the comments. No cheating, I see you with that phone!")]),
('p1',P(23),'Pray It Yourself: Thank, Ask, Go',[
 ('s',"Now I want to give you something you can keep."),
 ('s',"A lot of people think they don't know how to pray. You do. If you can talk, you can pray."),
 ('s',"Here's one with three parts. Thank. Ask. Go."),
 ('s',"Part one. Thank. Say, Thank You, Father, for. Then name one good thing. Go ahead, say yours."),('w',12,"Thank You, Father, for ______."),
 ('s',"Part two. Ask. Say, Father, help me with. And name one thing. Just one."),('w',12,"Father, help me with ______."),
 ('s',"Part three. Go. Say, Today, I will. And name one thing you'll do."),('w',12,"Today, I will ______."),
 ('s',"That's it! You just prayed. Thank, ask, go."),
 ('s',"It takes one minute. You can do it in the car, at the sink, or before your feet hit the floor."),
 ('s',"And here's how I like to close mine. "+CL)]),
('g2',P(33),'Who Am I?',[
 ('s',"Round two! This game is called, Who Am I?"),
 ('s',"I'll give you clues. You tell me who it is. First one to type it wins bragging rights for the whole new year."),
 ('s',"I built a very big boat, and there was no water in sight. Who am I?"),('w',7,"I built a very big boat, and there was no water in sight."),('s',"Noah!"),
 ('s',"I danced before the Lord with all my might. Who am I?"),('w',7,"I danced before the Lord with all my might."),('s',"David! And we are dancing tonight, too."),
 ('s',"I hid the spies on my roof, and a red cord saved my family. Who am I?"),('w',7,"I hid the spies on my roof. A scarlet cord saved my family."),('s',"Rahab!"),
 ('s',"I prayed at midnight, and I sang, and the jail doors flew open. There were two of us. Who are we?"),('w',8,"We prayed and sang at midnight, and the prison doors opened."),('s',"Paul and Silas! They had a midnight praise party before we did."),
 ('s',"I climbed a tree just to see Jesus. Who am I?"),('w',7,"I climbed up into a sycomore tree to see Jesus."),('s',"Zacchaeus! And Jesus went home with him that same day.")]),
('word',P(43),'One Word for 2027',[
 ('s',"Let's pick your word. One word to carry with you all through twenty twenty-seven."),
 ('s',"Words are about to come up on the screen. When one makes you smile, that's yours."),
 ('s',"Take a screenshot. Put it in the comments. Write it on your mirror."),
 ('s',"Joy. Peace. Bold. Healed. Open doors. Overflow. You pick!"),
 ('v',"Behold, I will do a new thing; now it shall spring forth; shall ye not know it?","Isaiah 43:19")]),
('oil2',P(50),'Bring Your Oil',[
 ('s',"Alright, who brought their oil? Olive oil from the kitchen is just fine. No oil? You're fine too. God looks at the heart."),
 ('s',"Put a little on your fingertip, and pray this over yourself. I'll say a line, and you say it after me."),
 ('s',"Father, thank You for fresh oil."),('w',5,"Father, thank You for fresh oil."),
 ('s',"Thank You for a fresh mind."),('w',4,"Thank You for a fresh mind."),
 ('s',"Thank You for fresh strength."),('w',4,"Thank You for fresh strength."),
 ('s',"Thank You for joy in my house."),('w',4,"Thank You for joy in my house."),
 ('s',CL),
 ('s',"Now smile! You're wearing fresh oil. Eastern time, you've got just a few minutes left. Go get everybody!")]),
('m1',ET-75,'Midnight Eastern',[
 ('s',"Eastern time, this is it! Detroit, New York, Atlanta, Toronto, Jamaica, Haiti, the Bahamas, everybody up on your feet!"),
 ('s',"Grab somebody's hand. If you're by yourself, put your hand on the screen. We're right here with you.")]),
('n1',ET,'Happy New Year!',[
 ('s',"Happy New Year! Happy New Year! It's twenty twenty-seven!"),
 ('v',"The Lord bless thee, and keep thee: The Lord make his face shine upon thee, and be gracious unto thee: The Lord lift up his countenance upon thee, and give thee peace.","Numbers 6:24-26"),
 ('s',"Received! Put it in the comments. Received! Now dance your way into it!")]),
('w2',ET+P(6),'Hour Two: Hello, Central!',[
 ('s',"The party is not over! We're rolling right into hour two."),
 ('s',"Central time, you're next! Chicago, Houston, New Orleans, Memphis, Dallas, Mexico City, let me see you in the comments."),
 ('s',"If you just got here, welcome in. You didn't miss it. We're about to do it all over again."),
 ('v',"Thou crownest the year with thy goodness; and thy paths drop fatness.","Psalm 65:11"),
 ('s',"He crowns the year with goodness. So put your crown on!")]),
('thx',ET+P(13),'Three Good Things',[
 ('s',"Quick one. Count to three on your fingers with me. Three good things from last year."),
 ('s',"One. Somebody who made you laugh."),('w',7,"1. Somebody who made you laugh"),
 ('s',"Two. Something you thought you wouldn't get through, and you got through it."),('w',8,"2. Something you got through"),
 ('s',"Three. One thing you learned."),('w',7,"3. One thing you learned"),
 ('v',"The Lord hath done great things for us; whereof we are glad.","Psalm 126:3"),
 ('s',"Look at that hand. That's evidence. God was good to you.")]),
('g3',ET+P(21),'True or False: Bible Edition',[
 ('s',"Game time again! True or false. Bible edition."),
 ('s',"Hands up for true. Hands down for false. Here we go."),
 ('s',"True or false. The Bible says Eve ate an apple."),('w',6,"The Bible says Eve ate an apple."),('s',"False! It only says fruit. Go read Genesis three."),
 ('s',"True or false. A donkey talked in the Bible."),('w',6,"A donkey talked in the Bible."),('s',"True! Numbers, chapter twenty-two. And that donkey had a point."),
 ('s',"True or false. The Bible says three wise men came to see Jesus."),('w',6,"The Bible says three wise men came to see Jesus."),('s',"False! It names three gifts. It never says how many wise men. Matthew two."),
 ('s',"True or false. Jesus's first miracle was at a party."),('w',6,"Jesus's first miracle was at a party."),('s',"True! A wedding in Cana. John, chapter two. Jesus showed up to the celebration!"),
 ('s',"True or false. The shortest verse in the King James Bible is, Jesus wept."),('w',6,"The shortest verse in the King James Bible is \"Jesus wept.\""),('s',"True! John eleven, thirty-five. How did you do? Tell me your score.")]),
('p2',ET+P(31),'Pocket Prayers',[
 ('s',"Time for some pocket prayers. These are so short, you can say them in one breath."),
 ('s',"Pick the one you need, and use it every day this week. Say them with me."),
 ('s',"For the morning. Father, thank You for waking me up. Walk with me today."),('w',7,"MORNING: Father, thank You for waking me up. Walk with me today."),
 ('s',"For your money. Father, teach me to use well what You put in my hands."),('w',7,"MONEY: Father, teach me to use well what You put in my hands."),
 ('s',"For your family. Father, cover my house with peace, and let love be loud in here."),('w',7,"FAMILY: Father, cover my house with peace. Let love be loud in here."),
 ('s',"For your body. Father, thank You for strength. Help me take care of what You made."),('w',7,"BODY: Father, thank You for strength. Help me take care of what You made."),
 ('s',"For when you're worried. Father, this one is Yours. I'm giving it to You."),('w',7,"WORRY: Father, this one is Yours. I'm giving it to You."),
 ('s',"Screenshot your favorite. That's your prayer. Nobody has to pray it for you."),
 ('v',"Rejoice in the Lord alway: and again I say, Rejoice.","Philippians 4:4")]),
('g4',ET+P(41),'Party Challenge',[
 ('s',"Alright, party challenge! You've got thirty seconds for each one."),
 ('s',"Challenge one. Text somebody right now, and write, God was good to us."),('w',30,"Text somebody: \"God was good to us.\""),
 ('s',"Challenge two. Show me your best praise dance. Knees don't count against you!"),('w',30,"Your best praise dance. Go!"),
 ('s',"Challenge three. Tell somebody in the room one thing you love about them."),('w',30,"Tell somebody one thing you love about them."),
 ('s',"If you're in the room by yourself, tell yourself. I mean it. Say it out loud."),
 ('s',"I love this party!")]),
('dec',ET+P(50),'Say It With Me',[
 ('s',"Before we count down, let's say some good things over this year. Repeat after me, and say it loud."),
 ('s',"This year, I have peace."),('w',4,"This year, I have peace."),
 ('s',"This year, I have joy."),('w',4,"This year, I have joy."),
 ('s',"This year, I finish what I start."),('w',4,"This year, I finish what I start."),
 ('s',"This year, I am not alone."),('w',4,"This year, I am not alone."),
 ('s',"This year, I walk in fresh oil."),('w',4,"This year, I walk in fresh oil."),
 ('s',CL),
 ('s',"Central time, get ready. Your midnight is coming up!")]),
('m2',CT-75,'Midnight Central',[
 ('s',"Central time, it's your turn! Chicago, Houston, New Orleans, Memphis, Saint Louis, Mexico City, Belize, Guatemala, on your feet!"),
 ('s',"Eastern, don't you sit down. Help them count!")]),
('n2',CT,'Happy New Year, Central!',[
 ('s',"Happy New Year, Central time! Welcome to twenty twenty-seven!"),
 ('v',"Now the God of hope fill you with all joy and peace in believing, that ye may abound in hope, through the power of the Holy Ghost.","Romans 15:13"),
 ('s',"Received! Type it, shout it, and dance!")]),
('w3',CT+P(6),'Hour Three: Hello, Mountain!',[
 ('s',"Hour three! Who's still up? You are my kind of people."),
 ('s',"Mountain time, you're next. Denver, Phoenix, Albuquerque, Salt Lake City, El Paso, Calgary. Say hello in the comments."),
 ('s',"And West Coast, don't go anywhere. I made you your own countdown, and I'll tell you how to use it before we go."),
 ('v',"Thou wilt shew me the path of life: in thy presence is fulness of joy; at thy right hand there are pleasures for evermore.","Psalm 16:11")]),
('g5',CT+P(14),'Emoji Bible Stories',[
 ('s',"New game! I'll show you three pictures. You name the Bible story."),
 ('s',"Number one."),('w',9,"PIC:whale"),('s',"Jonah! Three days in the great fish."),
 ('s',"Number two."),('w',9,"PIC:lion"),('s',"Daniel in the lions' den!"),
 ('s',"Number three."),('w',9,"PIC:sling"),('s',"David and Goliath! One stone."),
 ('s',"Number four."),('w',9,"PIC:bread"),('s',"Five loaves and two fish. Everybody ate, and they had baskets left over."),
 ('s',"And here's the last one."),('w',9,"PIC:tomb"),('s',"The empty tomb! He is risen. That's why we can celebrate anything at all.")]),
('p3',CT+P(24),'Pray a Psalm',[
 ('s',"One more way to pray, and this might be the easiest one yet. Let the Bible give you the words."),
 ('s',"We'll use Psalm twenty-three. Listen to how it turns into your own prayer. Say it after me."),
 ('s',"Lord, You are my shepherd. I have what I need."),('w',6,"Lord, You are my shepherd. I have what I need."),
 ('s',"You lead me beside still waters. Thank You for rest."),('w',6,"You lead me beside still waters. Thank You for rest."),
 ('s',"You restore my soul."),('w',5,"You restore my soul."),
 ('s',"You anoint my head with oil. My cup runs over."),('w',6,"You anoint my head with oil. My cup runs over."),
 ('s',"Goodness and mercy are following me, all the days of my life."),('w',6,"Goodness and mercy are following me all the days of my life."),
 ('s',"You can do that with any Psalm. Read a line, then say it back to God like it's yours. Because it is."),
 ('s',CL)]),
('g6',CT+P(34),'Finish the Verse, Round Two',[
 ('s',"Finish the Verse, round two! These are a little harder. Late night points count double."),
 ('s',"Trust in the Lord with all thine heart."),('w',8,"Trust in the Lord with all thine heart; ..."),('s',"And lean not unto thine own understanding! Proverbs three, five."),
 ('s',"They that wait upon the Lord."),('w',8,"They that wait upon the Lord ..."),('s',"Shall renew their strength! Isaiah forty, thirty-one."),
 ('s',"Let every thing that hath breath."),('w',8,"Let every thing that hath breath ..."),('s',"Praise the Lord! Psalm one hundred fifty."),
 ('s',"Old things are passed away."),('w',8,"Old things are passed away; ..."),('s',"Behold, all things are become new! Second Corinthians five, seventeen."),
 ('s',"If you got all four, you are the champion of the Fresh Anointing Party!")]),
('plan',CT+P(43),'Your First Seven Days',[
 ('s',"Let's make this stick. Here's an easy plan for your first seven days."),
 ('s',"One minute of prayer. Thank, ask, go."),
 ('s',"One chapter of the Bible. Read it, or press play and let it read to you."),
 ('s',"One kind thing for one person."),
 ('s',"That's all. One minute, one chapter, one kind thing."),
 ('s',"We read the Bible together every day in Faith and Findings Forum, and in the Community Covenant app. Start with today's reading. You don't have to catch up."),
 ('s',"Who's doing the seven days with me? Type, I'm in!")]),
('joy',CT+P(51),'One Last Dance',[
 ('v',"The Lord thy God in the midst of thee is mighty; he will save, he will rejoice over thee with joy; he will rest in his love, he will joy over thee with singing.","Zephaniah 3:17"),
 ('s',"Did you hear that? God sings over you. So let's give Him something to sing about."),
 ('s',"Mountain time, a few more minutes! Everybody else, one last dance!")]),
('m3',MT-75,'Midnight Mountain',[
 ('s',"Mountain time, here we go! Denver, Phoenix, Santa Fe, Salt Lake City, El Paso, Calgary, Edmonton, stand up!"),
 ('s',"Everybody, one more time. Count it with me!")]),
('n3',MT,'Happy New Year, Mountain!',[
 ('s',"Happy New Year, Mountain time! We made it! All of us!"),
 ('v',"Arise, shine; for thy light is come, and the glory of the Lord is risen upon thee.","Isaiah 60:1"),
 ('s',"Received!")]),
('bye',MT+100,'Good Night, and Happy New Year',[
 ('s',"Pacific, Alaska, Hawaii, and anybody watching later, this last countdown is yours."),
 ('s',"Pause it when the big clock comes up. Press play when your own clock says eleven fifty-nine."),
 ('s',"To everybody who sang, danced, prayed, and typed all night, thank you for coming."),
 ('s',"Take the prayers with you. Take the joy with you. And take the fresh oil with you."),
 ('s',"I love that we did this together. Happy New Year! Good night!")]),
]
# separate one-minute countdown for the West Coast and replays starts at LAST (computed by the builder)
LAST_LINES=["Happy New Year! Welcome to twenty twenty-seven! Go and walk in fresh oil!"]
COUNT=["Ten!","Nine!","Eight!","Seven!","Six!","Five!","Four!","Three!","Two!","One!"]
import hashlib
def key(t): return hashlib.md5(t.encode()).hexdigest()[:10]
def lines():
    out=[]
    for s in SEG:
        for it in s[3]:
            if it[0] in 'sv' and it[1] not in out: out.append(it[1])
    return out+[l for l in LAST_LINES if l not in out]
if __name__=='__main__':
    L=lines(); print(len(L),'lines',sum(len(l.split()) for l in L),'words'); 
    b=' '.join(L).lower(); assert 'amen' not in b.split() and 'LORD' not in ' '.join(L)

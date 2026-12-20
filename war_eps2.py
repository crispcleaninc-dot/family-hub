"""The Unseen War, Season 2: Naomi at work. Cover to Cover Days 36-42 (Dec 27 - Jan 2): Leviticus 10-26.
Same characters and look as Season 1 (war_eps.py)."""
import sys
sys.path.insert(0, '/home/claude/war')
from kv import v as K
from war_eps import NAOMI, MARCUS, DARK, ANGEL, MOD, UNSEEN, BIB, HOUSE, BISI, FUNNY

DIANE = "a white woman in her fifties with short silver hair and reading glasses, wearing a navy blazer"
TRENT = "a Black man in his early thirties with a neat short beard, wearing a light blue dress shirt with a loosened tie"
OFFICE = "in a modern open-plan office of a Detroit medical billing company, rows of desks with monitors, gray carpet, winter light through tall windows"

def ep(n, title, L, shots):
    return dict(n=n, title=(title, f'THE UNSEEN WAR · SEASON 2 · EPISODE {n}'), L=L, shots=shots, motion={})
def CTA(nt):
    if nt: return f"Tomorrow, on The Unseen War: {nt}. Comment Received if this spoke to you. And read along with us every day, free, on Community Covenant."
    return "The Unseen War returns. Comment Received if you are standing on the Lord's side at your job. And keep reading with us every day, free, on Community Covenant."

E = {}
E['uw8'] = ep(1, 'STRANGE FIRE', [
 ('n01', 'x1_a', "Monday morning. First day back at my desk since they cleared my name. And I could feel every eye in that office follow me to my chair."),
 ('n02', 'x1_b', "In the unseen, something had followed me to work. The same thing that stood at the end of my street. And it had a seat in the break room."),
 ('t0',),
 ('n03', 'x1_c', "Our new manager, Diane, called the team together. Fresh start, she said. Numbers are down. I need everybody to hit their targets by the end of the month."),
 ('n04', 'x1_d', "That afternoon, Trent from my team rolled his chair over. He had a sticky note with a login on it. Everybody uses this one, he said. You'll clear twice as many claims. Nobody checks."),
 ('n05', 'x1_d', "I'd just come through a fire over somebody using my login. I wasn't about to light another one."),
 ('n06', 'x1_e', "Tonight in Cover to Cover we read Leviticus ten. Two of Aaron's sons brought fire to the altar. It looked like worship. But it was fire God never asked for."),
 ('n07', 'x1_e', K('Leviticus 10:1')),
 ('n08', 'x1_e', "Strange fire isn't always wicked. Sometimes it's just a shortcut that looks like hard work."),
 ('n09', 'x1_f', "I handed the sticky note back. Trent shrugged. Your loss, he said. And he used it anyway. Under our team's name."),
 ('h1', 'x1_z', "That night Auntie Bisi asked me how the first day went. I told her about the sticky note."),
 ('h2', 'x1_z', "She said, Naomi, a shortcut is just a long road wearing makeup. And she went back to frying her plantain."),
 ('n10', 'x1_g', "In the unseen, the thing in the break room smiled. Because it didn't need me to sin. It only needed me close enough to get the blame."),
 ('n11', 'x1_h', "Friday at four fifty-five, an email from Diane. My office. Monday, nine A.M. A client has filed a complaint. And it has your name on it."),
 ('n12', 'x1_h', CTA('Outside the Camp')),
], {
 'x1_a': f"{NAOMI} walking between rows of desks to her own desk while coworkers glance at her and whisper, {OFFICE}" + MOD,
 'x1_b': f"{DARK} sitting at a table in an empty office break room, watching through the glass toward the desks" + UNSEEN,
 'x1_c': f"{DIANE} standing at the front of a small team huddle holding a tablet, {NAOMI} and coworkers listening, {OFFICE}" + MOD,
 'x1_d': f"{TRENT} leaning over from his rolling chair holding out a small yellow sticky note to {NAOMI} at her desk, {OFFICE}" + MOD,
 'x1_e': "two young priests in white linen holding censers with strange flickering fire before the tabernacle altar at dusk, an uneasy glow" + BIB,
 'x1_f': f"{NAOMI} at her desk handing a small yellow sticky note back to {TRENT}, who shrugs, {OFFICE}" + MOD,
 'x1_g': f"{DARK} standing behind a row of office desks at night with ember eyes, faint smile" + UNSEEN,
 'x1_h': f"{NAOMI} at her desk late Friday afternoon staring at her monitor in disbelief, the office emptying out, {OFFICE}" + MOD,
 'x1_z': f"{BISI} frying plantain at a stove in a warm kitchen at night, waving a spatula while talking to {NAOMI}, who leans on the counter laughing, {HOUSE}" + FUNNY,
})

E['uw9'] = ep(2, 'OUTSIDE THE CAMP', [
 ('n01', 'x2_a', "The complaint said I'd been rude to a client on the phone. A woman I'd never spoken to. The call log said it came from my extension. On a day I was home."),
 ('n02', 'x2_b', "In the unseen, the whisper went desk to desk. Didn't the police come to her house? Wasn't she in HR last month? Where there's smoke."),
 ('t0',),
 ('n03', 'x2_c', "Previously, I refused a shortcut at work. Trent used it anyway. And now a complaint had my name on it."),
 ('n04', 'x2_d', "By Wednesday, nobody sat with me at lunch. Conversations stopped when I walked up. I ate in my car in the parking lot."),
 ('n05', 'x2_e', "Tonight in Cover to Cover we read Leviticus thirteen and fourteen. When someone was declared unclean, they lived outside the camp. Alone."),
 ('n06', 'x2_e', K('Leviticus 13:46')),
 ('n07', 'x2_f', "But read on. Because in chapter fourteen, God made a way back in. And the priest didn't wait for the leper to come to him. He went out."),
 ('n08', 'x2_f', K('Leviticus 14:3')),
 ('h1', 'x2_z', "Thursday at noon, someone knocked on my car window. Auntie Bisi. With two plates of jollof and a folding chair."),
 ('h2', 'x2_z', "She said, If they put you outside the camp, then we will have church outside the camp. Move over."),
 ('n09', 'x2_g', "And in the unseen, the whisper hit a wall. Because the Lord doesn't leave His people outside the camp. He goes out to get them."),
 ('n10', 'x2_h', "I went back in after lunch. And I asked IT one question. Who else can log in to my extension?"),
 ('n11', 'x2_h', "Friday morning, Diane handed me a paper. A performance improvement plan. Thirty days. And at the bottom, a line I couldn't stop reading. Concerns raised by a team member."),
 ('n12', 'x2_h', CTA('The Scapegoat')),
], {
 'x2_a': f"{NAOMI} sitting across a desk from {DIANE} in a glass-walled manager's office, a printed complaint between them, {OFFICE}" + MOD,
 'x2_b': f"thin smoky whispering shapes drifting from desk to desk across a dim office, curling around coworkers' ears" + UNSEEN,
 'x2_c': f"{NAOMI} at her desk with her head in her hands, a printed complaint letter on the keyboard, {OFFICE}" + MOD,
 'x2_d': f"{NAOMI} eating lunch alone in the driver's seat of her car in a snowy office parking lot, gray winter day" + MOD,
 'x2_e': "a lone man in a torn robe sitting outside the edge of a vast Israelite tent camp in the desert, covering his lip, others far away" + BIB,
 'x2_f': "an Israelite priest in white linen walking out from the camp toward a lone man sitting in the desert, holding out his hand" + BIB,
 'x2_g': f"{ANGEL} standing beside a parked car in a snowy parking lot as smoky whisper shapes break against a wall of light" + UNSEEN,
 'x2_h': f"{NAOMI} reading a printed form at her desk with a stunned expression, {DIANE} walking away in the background, {OFFICE}" + MOD,
 'x2_z': f"{BISI} sitting on a folding chair next to an open car door in a snowy parking lot, handing a plate of jollof rice to {NAOMI}, both laughing" + FUNNY,
})

E['uw10'] = ep(3, 'THE SCAPEGOAT', [
 ('n01', 'x3_a', "The audit found four hundred claims sent with the wrong codes. All in one month. All under our team's login. Somebody had to carry it."),
 ('n02', 'x3_b', "In the unseen, they had already chosen who. And they were tying it to my back."),
 ('t0',),
 ('n03', 'x3_c', "Previously, they put me outside the camp at work. Then I was handed a performance plan. Concerns raised by a team member."),
 ('n04', 'x3_c', "In the team meeting, Trent spoke first. He said, Naomi has been distracted since her family issues. I've had to cover a lot. I didn't want to say anything."),
 ('n05', 'x3_d', "Every head turned to me. And I could feel the words rising up in my throat. Everything he did. Every sticky note. Every lie."),
 ('n06', 'x3_e', "Tonight in Cover to Cover we read Leviticus sixteen. On the Day of Atonement, the high priest put his hands on a goat, and confessed the sins of the people over it. Then they sent it away into the wilderness."),
 ('n07', 'x3_e', K('Leviticus 16:22')),
 ('n08', 'x3_f', "That goat didn't choose to carry it. And neither did I. But I remembered something. The Lamb of God already carried mine. I don't have to carry anybody's lie to prove I'm free."),
 ('n09', 'x3_d', "So I didn't fight in that meeting. I said, I'll answer for my work. And I'd like everything in writing."),
 ('h1', 'x3_z', "Auntie Bisi was not happy. She said, Naomi, you were quiet? Why were you quiet?"),
 ('h2', 'x3_z', "I said, Auntie, I was writing it all down. She said, Ehen. Quiet and writing. That is a different thing. That one is dangerous. Carry on."),
 ('n10', 'x3_g', "In the unseen, the thing tying weight to my back couldn't make the knot hold. Because you can't load guilt on someone who isn't carrying shame."),
 ('n11', 'x3_h', "That night I got a copy of an email by mistake. From Trent to the regional director. Subject line. Concerns about Naomi."),
 ('n12', 'x3_h', CTA('Talebearer')),
], {
 'x3_a': f"a stack of printed audit reports with red markings on a conference table, office team members around it looking tense, {OFFICE}" + MOD,
 'x3_b': f"{DARK} tying ropes of black smoke around the shoulders of a woman in a mustard cardigan sitting at a desk" + UNSEEN,
 'x3_c': f"{TRENT} speaking at a conference table with a concerned face, gesturing toward {NAOMI}, coworkers watching, {OFFICE}" + MOD,
 'x3_d': f"{NAOMI} sitting very still at a conference table with every coworker turned toward her, a notebook and pen in front of her, {OFFICE}" + MOD,
 'x3_e': "an Israelite high priest laying both hands on the head of a goat before the tabernacle while a man waits to lead it away into the desert" + BIB,
 'x3_f': "a lone goat walking away into an empty desert wilderness at sunset, long shadow" + BIB,
 'x3_g': f"black smoky ropes slipping loose and falling from a woman's shoulders as golden light rises around her desk" + UNSEEN,
 'x3_h': f"{NAOMI} at her kitchen table at night reading an email on a laptop, hand over her mouth, {HOUSE}" + MOD,
 'x3_z': f"{BISI} with hands on her hips in a kitchen at night, then leaning in, impressed, as {NAOMI} shows her a notebook full of handwritten notes, {HOUSE}" + FUNNY,
})

E['uw11'] = ep(4, 'TALEBEARER', [
 ('n01', 'x4_a', "I read that email four times. Trent had written that I was unstable. That my son had a criminal case. That I'd threatened him in the parking lot."),
 ('n02', 'x4_b', "In the unseen, I watched it happen. The enemy handed me the same weapon. Every bad thing I knew about Trent. All I had to do was send it."),
 ('t0',),
 ('n03', 'x4_c', "Previously, they made me the scapegoat at work. And then I saw the email Trent sent about me to the regional director."),
 ('n04', 'x4_d', "And I did know things. Trent's mother was in a nursing home he couldn't afford. He'd been working nights at a warehouse. He was drowning."),
 ('n05', 'x4_e', "Tonight in Cover to Cover we read Leviticus seventeen to nineteen. And there's a verse in there I wish I'd underlined years ago."),
 ('n06', 'x4_e', K('Leviticus 19:16')),
 ('n07', 'x4_e', "But God didn't say stay quiet and let it slide. Listen to the next verse."),
 ('n08', 'x4_e', K('Leviticus 19:17')),
 ('n09', 'x4_f', "So I didn't forward it. I didn't post about it. I waited for him by the elevator. And I said, Trent, I saw the email. I know about your mother. And I'm not going to let you keep doing this to me. Or to yourself."),
 ('n10', 'x4_g', "He didn't say anything for a long time. Then he said, You don't know what it's like to be that far behind."),
 ('n11', 'x4_g', "I said, Yes I do. I just found out God doesn't leave you there."),
 ('h1', 'x4_z', "When I told Auntie Bisi, she was quiet for a second. Then she said, You rebuked him and you prayed for him? Naomi, you have stolen my sermon."),
 ('n12', 'x4_h', "In the unseen, the weapon dropped out of my hand. And for the first time, the thing that had followed me to work looked unsure."),
 ('n13', 'x4_i', "But Trent shook his head. It's too late, he said. The director is coming Thursday. And they already have your file."),
 ('n14', 'x4_i', CTA('Set Apart')),
], {
 'x4_a': f"{NAOMI} reading an email on a laptop at her kitchen table at night, the screen glow on her stunned face, {HOUSE}" + MOD,
 'x4_b': f"{DARK} holding out a glowing smartphone toward a woman at a kitchen table at night, tempting her" + UNSEEN,
 'x4_c': f"{NAOMI} sitting in her parked car outside an office building in the early morning, staring at her phone, snow on the windshield" + MOD,
 'x4_d': f"{TRENT} sitting alone beside an elderly woman's bed in a nursing home room at night, head bowed, exhausted" + MOD,
 'x4_e': "an elder of Israel teaching a small group of people seated under a tent awning in the desert camp, open scroll, evening light" + BIB,
 'x4_f': f"{NAOMI} speaking firmly but kindly to {TRENT} beside office elevator doors, he looks down, {OFFICE}" + MOD,
 'x4_g': f"{TRENT} leaning against a hallway wall with his eyes closed, {NAOMI} beside him with a hand on his shoulder, {OFFICE}" + MOD,
 'x4_h': f"a glowing smartphone falling from a woman's hand and dissolving into light as {DARK} steps back uncertainly" + UNSEEN,
 'x4_i': f"{TRENT} shaking his head at {NAOMI} beside the elevator doors, worried expression, {OFFICE}" + MOD,
 'x4_z': f"{BISI} sitting on a living room couch pointing at {NAOMI} with mock outrage while Naomi laughs, evening lamp light, {HOUSE}" + FUNNY,
})

E['uw12'] = ep(5, 'SET APART', [
 ('n01', 'x5_a', "Thursday. The regional director sat at the head of the table. Diane on one side. A folder on the other. My name was on the folder."),
 ('n02', 'x5_b', "In the unseen, that conference room was crowded. And for once, the crowd on my side was bigger."),
 ('t0',),
 ('n03', 'x5_c', "Previously, I refused to answer gossip with gossip. I rebuked Trent face to face. But the director was coming. And they had my file."),
 ('n04', 'x5_c', "The director didn't open my file. He slid a different paper across the table. A team lead position. More money. Starting January."),
 ('n05', 'x5_d', "All you have to do, he said, is sign off on last month's numbers. Say the team process was followed. And we can put all of this behind us."),
 ('n06', 'x5_d', "Last month's numbers were Trent's shared login. Four hundred claims. If I signed, the promotion was mine. And the lie was too."),
 ('n07', 'x5_e', "Tonight in Cover to Cover we read Leviticus twenty to twenty-two. And God said something about why He makes His people different."),
 ('n08', 'x5_e', K('Leviticus 20:26')),
 ('n09', 'x5_f', "Set apart doesn't mean better. It means His. And what's His isn't for sale. Not even for a promotion."),
 ('n10', 'x5_f', "I said, I can't sign that. The process wasn't followed. And I think you already know that."),
 ('h1', 'x5_z', "Auntie Bisi made me repeat it three times. Then she said, You turned down money? In this economy? God must really like you."),
 ('n11', 'x5_g', "In the unseen, the light around that table got brighter. And the thing in the corner had to cover its eyes."),
 ('n12', 'x5_h', "But the director closed the folder. He said, I think you need some time off, Naomi. Take your holiday leave. Starting tomorrow. And before you go, train the person who'll cover your desk."),
 ('n13', 'x5_h', CTA('Holy Rest')),
], {
 'x5_a': f"a regional director in a dark suit at the head of a long conference table, {DIANE} beside him, a closed folder in front of them, {NAOMI} sitting across, {OFFICE}" + MOD,
 'x5_b': f"{ANGEL} and other warrior angels standing around a conference table full of light while {DARK} shrinks into a corner" + UNSEEN,
 'x5_c': f"a hand sliding a single sheet of paper across a polished conference table toward {NAOMI}, {OFFICE}" + MOD,
 'x5_d': f"{NAOMI} looking down at a pen and an unsigned document on a conference table, conflicted, {OFFICE}" + MOD,
 'x5_e': "Moses standing before the tent of meeting raising one hand, addressing the gathered tribes of Israel in the desert at golden hour" + BIB,
 'x5_f': f"{NAOMI} pushing an unsigned document back across a conference table, calm and firm, the director frowning, {OFFICE}" + MOD,
 'x5_g': f"bright golden light filling a conference room while {DARK} covers its ember eyes in the corner" + UNSEEN,
 'x5_h': f"{NAOMI} standing up from a conference table holding her badge, the director closing a folder, {DIANE} looking away, {OFFICE}" + MOD,
 'x5_z': f"{BISI} clutching her chest in mock shock on a living room couch while {NAOMI} laughs beside her, evening lamp light, {HOUSE}" + FUNNY,
})

E['uw13'] = ep(6, 'HOLY REST', [
 ('n01', 'x6_a', "I spent my last day showing a young woman named Keisha how to do my job. And every click felt like handing over the keys to my own house."),
 ('n02', 'x6_b', "In the unseen, they were already measuring my desk. Waiting for me to walk out so they could move in."),
 ('t0',),
 ('n03', 'x6_c', "Previously, I refused to sign a lie for a promotion. And they sent me home on holiday leave, and told me to train my replacement."),
 ('n04', 'x6_d', "The first night home, I couldn't sleep. I kept checking my work email. Every hour. What if they change my password. What if they make it permanent while I'm gone."),
 ('n05', 'x6_e', "Tonight in Cover to Cover we read Leviticus twenty-three and twenty-four. God gave His people feasts. And before any of them, He gave them rest."),
 ('n06', 'x6_e', K('Leviticus 23:3')),
 ('n07', 'x6_f', "Rest isn't quitting. Rest is telling the enemy, I don't hold my job up. God does."),
 ('n08', 'x6_f', "So I put my phone in a drawer. And I prayed one prayer. Lord, nobody takes what You gave me while my back is turned. Nobody makes decisions about me behind closed doors that You didn't sign."),
 ('h1', 'x6_z', "Auntie Bisi came over with a blanket and a movie. She said, Rest is warfare, Naomi. Lie down. Let the angels do the overtime."),
 ('n09', 'x6_g', "In the unseen, someone was sitting at my desk while I slept. Not Keisha. Someone in armor. Guarding it."),
 ('n10', 'x6_h', "And Marcus. Marcus cooked Christmas dinner. Burnt the rolls. Best meal I'd had all year."),
 ('n11', 'x6_i', "On New Year's Eve, at eleven at night, my phone buzzed in the drawer. I almost didn't look. It was the regional director."),
 ('n12', 'x6_i', CTA('Jubilee')),
], {
 'x6_a': f"{NAOMI} sitting beside a young Black woman with braids at a desk, pointing at the monitor and explaining, {OFFICE}" + MOD,
 'x6_b': f"smoky shadow figures measuring an empty office desk with a tape of black smoke, as if planning to move in" + UNSEEN,
 'x6_c': f"{NAOMI} walking out of an office building at dusk carrying a small cardboard box, snow falling" + MOD,
 'x6_d': f"{NAOMI} lying awake in bed at night lit only by her phone screen, checking email, {HOUSE}" + MOD,
 'x6_e': "an Israelite family resting together inside a tent on the Sabbath, lamps lit, peaceful, bread on a low table" + BIB,
 'x6_f': f"{NAOMI} placing her phone into a kitchen drawer and closing it, a peaceful expression, warm evening light, {HOUSE}" + MOD,
 'x6_g': f"{ANGEL} sitting watchfully at an empty office desk at night, sword resting across his knees" + UNSEEN,
 'x6_h': f"{MARCUS} proudly setting a slightly burnt tray of rolls on a Christmas dinner table, {NAOMI} laughing, string lights, {HOUSE}" + MOD,
 'x6_i': f"{NAOMI} opening a kitchen drawer at night to see her phone lighting up with an incoming call, New Year's Eve, {HOUSE}" + MOD,
 'x6_z': f"{BISI} tucking a big blanket around {NAOMI} on a couch while a TV glows, cozy living room at night, {HOUSE}" + FUNNY,
})

E['uw14'] = ep(7, 'JUBILEE', [
 ('n01', 'x7_a', "Naomi, the director said. I owe you an apology. And I need to ask you something."),
 ('n02', 'x7_b', "In the unseen, something that had been chained for a long time heard a trumpet."),
 ('t0',),
 ('n03', 'x7_c', "Previously, I rested while they trained my replacement. And on New Year's Eve, the regional director called."),
 ('n04', 'x7_c', "The audit team had traced the shared login. Every claim. Every complaint. Even the call from my extension. All of it led back to one desk. Trent's."),
 ('n05', 'x7_d', "And then the director told me the part I wasn't expecting. Trent had come in on his own. Before they found it. He'd confessed everything. And he'd asked them to clear my name."),
 ('n06', 'x7_e', "Tonight in Cover to Cover we read Leviticus twenty-five and twenty-six. Every fifty years God commanded a jubilee. Debts released. Land returned. People set free."),
 ('n07', 'x7_e', K('Leviticus 25:10')),
 ('n08', 'x7_f', "The director said, Trent will probably lose his job. Unless you have something to say about it."),
 ('n09', 'x7_f', "I thought about the nursing home. About the man by the elevator. And I said, I'd like you to give him what God gave me. A way back."),
 ('h1', 'x7_z', "Auntie Bisi heard about it at church on Sunday. She marched up to Trent, pinched his cheek, and said, You are the one who stole my sermon's main character? Come and eat."),
 ('n10', 'x7_g', "In the unseen, the thing that followed me to work didn't get a seat at my desk anymore. Because five of you shall chase a hundred. And one woman who won't sign a lie can empty a whole break room."),
 ('n11', 'x7_h', "In January I started as team lead. Trent kept his job, on probation. And he sits two desks from me."),
 ('n12', 'x7_h', "Jubilee isn't only when your debt gets cancelled. It's when you get to cancel somebody else's."),
 ('n13', 'x7_i', "But on my first day as team lead, there was an envelope on my keyboard. No name. Just one line. You're not the only one who sees them."),
 ('n14', 'x7_i', CTA(None)),
], {
 'x7_a': f"{NAOMI} standing in her dark kitchen on New Year's Eve with her phone to her ear, fireworks glowing through the window, {HOUSE}" + MOD,
 'x7_b': "heavy chains of black smoke snapping apart as a ram's horn trumpet of light sounds across a dark sky" + UNSEEN,
 'x7_c': f"auditors in an office conference room pointing at a large monitor showing login records, papers spread out, {OFFICE}" + MOD,
 'x7_d': f"{TRENT} sitting alone across from an auditor in a small office, head bowed, signing a statement, {OFFICE}" + MOD,
 'x7_e': "Israelite priests blowing long ram's horn trumpets on a hill above a vast tent camp at sunrise, people lifting their hands" + BIB,
 'x7_f': f"{NAOMI} sitting at her kitchen table holding her phone, eyes closed in prayer, a candle lit, {HOUSE}" + MOD,
 'x7_g': f"{ANGEL} standing in an office break room full of light as smoky shapes flee out the windows" + UNSEEN,
 'x7_h': f"{NAOMI} at a team lead desk smiling, {TRENT} two desks away nodding to her, coworkers working, {OFFICE}" + MOD,
 'x7_i': f"a plain white envelope lying on a computer keyboard on an office desk in the early morning, {NAOMI} reaching for it" + MOD,
 'x7_z': f"{BISI} pinching the cheek of {TRENT} in a church fellowship hall while people laugh, plates of food on tables" + FUNNY,
})

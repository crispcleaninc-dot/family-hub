"""The Unseen War - 7 episodes tied to Cover to Cover Days 29-35 (Exodus 30 - Leviticus 9).
Narrated in first person by Naomi (her F5 voice copy). Landscape 1344x768 pictures."""
import sys
sys.path.insert(0, '/home/claude/war')
from kv import v as K

NAOMI = "a Black woman in her early forties with shoulder-length natural curly hair and warm brown skin, wearing a mustard yellow cardigan over a gray shirt"
MARCUS = "a lanky Black teenage boy about seventeen with a short fade haircut, wearing a gray hoodie"
DARK = "a tall shadowy demonic figure made of black smoke with faint ember-red eyes, no face details, ominous but not gory"
ANGEL = "a towering warrior angel in white and gold armor with great white wings and a sword of light, face calm and stern"
MOD = ", cinematic film still, moody dramatic lighting, photorealistic, highly detailed, wide 16:9 composition, no text, no logos"
UNSEEN = ", the unseen spiritual realm, dark blue and ember tones with shafts of golden light, cinematic film still, photorealistic, highly detailed, wide 16:9 composition, no text, no logos"
BIB = ", ancient Israel in the wilderness around 1400 BC, long-sleeved robes, hands hidden in wide sleeves, epic biblical film still, photorealistic, highly detailed, wide 16:9 composition, no text, no logos, no wristwatch, no bracelet, no modern objects"
HOUSE = "in a modest Detroit east side home"

def ep(n, title, L, shots, motion):
    return dict(n=n, title=(title, f'THE UNSEEN WAR · EPISODE {n}'), L=L, shots=shots, motion=motion)

def CTA(next_title):
    if next_title:
        return f"Tomorrow, on The Unseen War: {next_title}. Comment Received if this spoke to you. And read along with us every day, free, on Community Covenant."
    return "The Unseen War returns with a new story. Comment Received if you're on the Lord's side. And keep reading with us every day, free, on Community Covenant."

E = {}
E['uw1'] = ep(1, 'WHILE I WAS WAITING', [
 ('n01', 'w1_a', "Day forty. Forty days I've been praying for my son. And tonight, on my kitchen floor, I said it out loud. God, where are You?"),
 ('n02', 'w1_b', "What I didn't know was that I wasn't alone in that kitchen. Something was listening. And it was whispering. He's not coming. Make your own way."),
 ('t0',),
 ('n03', 'w1_a', "My name is Naomi. My son Marcus is seventeen. Six weeks ago he stopped coming home on time. Then some nights he stopped coming home at all."),
 ('n04', 'w1_c', "My sister meant well. She slid a card across my table. A woman on Seven Mile who reads your future. Fifty dollars. Just to know, she said."),
 ('n05', 'w1_d', "And in the place I couldn't see, something was being built. Not out of gold. Out of my tiredness. Out of every night I waited and heard nothing."),
 ('n06', 'w1_i', "Tonight in Cover to Cover we read Exodus thirty-two. Listen to how it happened to Israel."),
 ('n07', 'w1_i', K('Exodus 32:1')),
 ('n08', 'w1_c', "They didn't stop believing in God. They just got tired of waiting on Him. That's how a golden calf gets made. Not in rebellion. In the waiting."),
 ('n09', 'w1_e', "I picked up that card. I looked at my sister. And I said what Moses said at the gate of the camp."),
 ('n10', 'w1_e', "Who is on the Lord's side? let him come unto me."),
 ('n11', 'w1_e', "Then I tore that card in half and dropped it in the trash."),
 ('n12', 'w1_f', "And in the unseen, the whispering stopped. Because you cannot build an idol in a house that has already chosen a side."),
 ('n13', 'w1_f', "The enemy doesn't need you to hate God. He only needs you to get tired of waiting, and reach for something faster."),
 ('n14', 'w1_g', "I got up off that floor at two in the morning. And that's when I saw it. A car outside my house. Engine running. Lights off."),
 ('n15', 'w1_h', "I called Marcus. Straight to voicemail. Then my phone lit up with a text from his number. Three words. Don't come outside."),
 ('n16', 'w1_h', CTA("Don't Move Without Him")),
], {
 'w1_a': f"{NAOMI} sitting on the kitchen floor at night with her back against the cabinets, phone in her hand, eyes closed in tearful prayer, {HOUSE}, single warm lamp" + MOD,
 'w1_b': f"{DARK} leaning over a woman praying on a kitchen floor at night, whispering into her ear, {HOUSE}" + UNSEEN,
 'w1_c': f"two Black women at a kitchen table at night, one sliding a small business card across the table to {NAOMI}, mugs of tea, {HOUSE}" + MOD,
 'w1_d': f"{DARK} shaping a small glowing golden calf out of smoke and coins above a dark kitchen table" + UNSEEN,
 'w1_e': f"{NAOMI} standing at her kitchen table at night tearing a small business card in half, determined expression, {HOUSE}" + MOD,
 'w1_f': f"{ANGEL} standing in a kitchen doorway at night as smoky shadows retreat and dissolve" + UNSEEN,
 'w1_g': f"a dark sedan with headlights off idling at the curb outside a small brick house on a quiet Detroit street at 2 AM, exhaust in the cold air, streetlight" + MOD,
 'w1_h': f"{NAOMI} at a front window at night peeking through the blinds, phone pressed to her ear, worried, {HOUSE}" + MOD,
 'w1_i': "a crowd of Israelites gathered around a golden calf idol at the foot of a dark mountain at dusk, torches, Aaron in priestly robes looking uneasy" + BIB,
}, {
 'w1_a': "she breathes slowly with eyes closed, lamp light flickers softly", 'w1_b': "the smoke figure leans closer, wisps of smoke drift",
 'w1_c': "the card slides slowly across the table, steam rises from the mugs", 'w1_d': "smoke swirls and the golden shape slowly forms",
 'w1_e': "she tears the card slowly, hands trembling", 'w1_f': "light grows brighter as the shadows pull away",
 'w1_g': "exhaust drifts in the cold air, the streetlight flickers", 'w1_h': "she lifts the blind slightly and looks out, breathing fast",
 'w1_i': "torches flicker, the crowd sways, smoke rises",
})

E['uw2'] = ep(2, "DON'T MOVE WITHOUT HIM", [
 ('n01', 'w2_a', "Don't come outside. That's what the text said. From my son's phone. And every part of me wanted to run out that door."),
 ('n02', 'w2_b', "But in the unseen, my street was full. And whatever was waiting out there was counting on me to move in fear."),
 ('t0',),
 ('n03', 'w2_a', "Previously, I tore up a psychic's card on my kitchen floor and chose a side. Now the side I chose was being tested."),
 ('n04', 'w2_g', "Tonight in Cover to Cover we read Exodus thirty-three. Moses was told to go, with no idea what was ahead. And he would not take one step without God."),
 ('n05', 'w2_g', K('Exodus 33:14-15')),
 ('n06', 'w2_a', "So I stood at my front door and I said it. Lord, if Your presence doesn't go with me, I'm not going."),
 ('n07', 'w2_b', "And something moved in the unseen. Not toward me. Ahead of me."),
 ('n08', 'w2_c', "The car outside pulled off. Then my phone buzzed. A location. A gas station on Grand River. Marcus had shared it. Not the people with him. Him."),
 ('n09', 'w2_d', "I drove through that rain with my hands shaking on the wheel. But I wasn't driving alone. Something was walking ahead of my headlights."),
 ('n10', 'w2_e', "He was standing by a black truck with two grown men. When he saw my car, his face broke. Like a little boy again."),
 ('n11', 'w2_e', "I didn't yell. I didn't fight. I rolled the window down and said his name. Marcus. Get in the car."),
 ('n12', 'w2_e', "And the strangest thing happened. Those men didn't say a word. They looked past me, at something behind my car. And they stepped back."),
 ('n13', 'w2_g', "Moses asked God, shew me thy glory. And God told him, I will make all my goodness pass before thee. That night, goodness passed through a gas station on Grand River."),
 ('n14', 'w2_f', "Marcus got in. He didn't look at me. We drove three blocks in silence. Then he said six words I will never forget."),
 ('n15', 'w2_f', "Mom. You don't know what I did."),
 ('n16', 'w2_f', CTA('Willing Hearts')),
], {
 'w2_a': f"{NAOMI} standing at her front door at night with car keys in one hand and the other hand on the doorknob, hesitating, dim hallway, {HOUSE}" + MOD,
 'w2_b': f"a dark Detroit street at night crowded with smoky shadow figures, and {ANGEL} standing guard in front of a small brick house's door" + UNSEEN,
 'w2_c': f"{NAOMI} driving a car at night in heavy rain through Detroit streets, hands tight on the wheel, red and green traffic light reflections on the wet windshield" + MOD,
 'w2_d': f"{ANGEL} walking ahead of a car's headlights on a rainy city street at night, the car following" + UNSEEN,
 'w2_e': f"{MARCUS} standing beside a black SUV at a gas station at night with two older men in dark jackets seen from behind, fluorescent canopy lights, rain" + MOD,
 'w2_f': f"{MARCUS} in the passenger seat of a car at night with his head down and hood up, {NAOMI} driving beside him, streetlights passing" + MOD,
 'w2_g': "Moses with a white beard standing in the cleft of a rock on a mountain as brilliant golden glory passes by, his face shielded" + BIB,
}, {
 'w2_a': "she grips the doorknob, then slowly lets go, breathing deeply", 'w2_b': "shadows drift along the street, the angel stands still, light pulses",
 'w2_c': "windshield wipers swipe, rain streaks, lights reflect", 'w2_d': "the angel walks forward steadily, rain falls through the light",
 'w2_e': "rain falls, the boy turns his head toward the camera", 'w2_f': "streetlights pass over their faces, the boy stays still",
 'w2_g': "golden light sweeps past the rock, his robe stirs in the wind",
})

E['uw3'] = ep(3, 'WILLING HEARTS', [
 ('n01', 'w3_a', "He owed them nine hundred dollars. That's what my son told me at five in the morning at my kitchen table. And they wanted it by Friday."),
 ('n02', 'w3_b', "In the unseen, he wasn't sitting there free. Something had wrapped itself around him. And every link of it had a name. Shame. Fear. Secret."),
 ('t0',),
 ('n03', 'w3_a', "Previously, God went ahead of me through the rain and brought my son back to my car. But bringing him home was only the beginning."),
 ('n04', 'w3_a', "He'd been holding packages for those men. Then a package went missing on his watch. Now they said he owed them for it."),
 ('n05', 'w3_c', "I had two choices. Hide it, or tell my church family. Pride said hide it. I called Sister Ruth anyway."),
 ('n06', 'w3_d', "Tonight in Cover to Cover we read Exodus thirty-five. When God's house was built, He didn't force anybody. He let hearts be stirred."),
 ('n07', 'w3_d', K('Exodus 35:21')),
 ('n08', 'w3_c', "By Wednesday night, six people sat around a folding table in our fellowship hall. Nobody preached at Marcus. They just put their hands on his shoulders and prayed."),
 ('n09', 'w3_e', "And in the unseen, the first link broke. Not when the money came. When the secret came out."),
 ('n10', 'w3_c', "Then the envelopes started. Twenty dollars. Fifty. A hundred from a man who barely knew us."),
 ('n11', 'w3_d', K('Exodus 36:5')),
 ('n12', 'w3_c', "We didn't get more than enough. Six hundred and forty dollars. Still short, with two days left. But my son had seen something he'd never seen. People who didn't have to, choosing him."),
 ('n13', 'w3_f', "Thursday morning I sat down at my desk at work. And there was a meeting on my calendar I didn't put there. Human Resources. Nine o'clock. Bring your badge."),
 ('n14', 'w3_f', CTA('Holiness to the Lord')),
], {
 'w3_a': f"{MARCUS} at a kitchen table at dawn with his head in his hands, {NAOMI} sitting across from him listening with her hand reaching toward his, gray morning light, {HOUSE}" + MOD,
 'w3_b': f"heavy dark iron chains made of shadow wrapped around the shoulders of {MARCUS} sitting at a kitchen table" + UNSEEN,
 'w3_c': f"a small group of Black church members, older men and women, standing around a folding table in a church fellowship hall laying hands on the shoulders of {MARCUS} in prayer, {NAOMI} beside him, warm light" + MOD,
 'w3_d': "Israelite men and women in a wilderness camp joyfully bringing gold jewelry, woven cloth and wood to Moses outside a tent" + BIB,
 'w3_e': f"{ANGEL} breaking a link of a shadowy chain with his sword of light above a praying group, sparks of light" + UNSEEN,
 'w3_f': f"{NAOMI} at an office desk in the morning looking at her laptop with a worried face, a coffee cup, open-plan office" + MOD,
}, {
 'w3_a': "morning light grows, she reaches toward his hand", 'w3_b': "the shadow chains tighten slightly, smoke drifts",
 'w3_c': "they bow their heads and press their hands gently", 'w3_d': "people walk forward carrying offerings, cloth moves in the wind",
 'w3_e': "the sword strikes and the chain link bursts into light", 'w3_f': "she leans closer to the screen, office lights hum",
})

E['uw4'] = ep(4, 'HOLINESS TO THE LORD', [
 ('n01', 'w4_a', "They said I'd been padding my hours. Forty-two hours I never worked. And they had a report with my name on it."),
 ('n02', 'w4_b', "In the unseen, there was a third person at that table. One whose name means accuser. And he had been busy."),
 ('t0',),
 ('n03', 'w4_a', "Previously, my church family gave with willing hearts to help my son. Then work called me in."),
 ('n04', 'w4_a', "I knew those hours. Somebody had used my login on nights I was out looking for Marcus. They offered me a way out. Sign a statement. Resign quietly. No police."),
 ('n05', 'w4_c', "Tonight in Cover to Cover we read Exodus thirty-nine. The high priest wore a gold plate on his forehead. The first thing anyone saw was who he belonged to."),
 ('n06', 'w4_c', K('Exodus 39:30')),
 ('n07', 'w4_d', "I didn't have a gold plate. But I had a name I'd already chosen. So I slid that resignation back across the table."),
 ('n08', 'w4_d', "I said, I won't sign something that isn't true. Pull the badge records. Pull the cameras. I'll wait."),
 ('n09', 'w4_e', "In the unseen, the accuser went quiet. Because a lie has nothing to hold on to when the truth won't let go."),
 ('n10', 'w4_a', "The manager looked at the woman from HR. She closed the folder. We'll review it, she said. Decision Monday."),
 ('n11', 'w4_e', "Holiness isn't being perfect. It's being marked. People should see whose you are before they see what you're going through."),
 ('n12', 'w4_f', "I got home that night and my front window was gone. Glass all over the porch. And taped to my door, a piece of paper. Friday. Last warning."),
 ('n13', 'w4_f', CTA('The Glory Filled the House')),
], {
 'w4_a': f"{NAOMI} sitting across a conference table from a stern middle-aged white male manager and a Black woman HR representative with a closed folder, glass-walled office, cold fluorescent light" + MOD,
 'w4_b': f"{DARK} standing behind a manager at a conference table, whispering into his ear, papers on the table" + UNSEEN,
 'w4_c': "an Israelite high priest in a blue robe, embroidered ephod and white turban with a plain golden plate across the front of the turban, standing before a tabernacle curtain, candlelight" + BIB,
 'w4_d': f"{NAOMI} sitting tall at a conference table sliding a sheet of paper back across the table with two fingers, calm resolute expression, office" + MOD,
 'w4_e': f"{ANGEL} standing behind a seated woman in a mustard cardigan at a conference table with his hand on her shoulder, the shadow figure shrinking back" + UNSEEN,
 'w4_f': f"the front porch of a small brick house at night with a shattered front window and broken glass on the porch, a paper note taped to the front door, porch light" + MOD,
}, {
 'w4_a': "the manager taps the folder, she keeps her eyes steady", 'w4_b': "the smoke figure leans to the manager's ear, smoke curls",
 'w4_c': "candle flames flicker, the curtain moves slightly", 'w4_d': "she slides the paper forward slowly",
 'w4_e': "light grows from the angel's hand, the shadow recoils", 'w4_f': "the porch light flickers, wind moves the paper on the door",
})

E['uw5'] = ep(5, 'THE GLORY FILLED THE HOUSE', [
 ('n01', 'w5_a', "We didn't sleep in our beds that night. Marcus and I sat on the couch with the lights on, listening to every car that passed."),
 ('n02', 'w5_b', "And in the unseen, they were pressed against the house. Waiting for fear to open a door."),
 ('t0',),
 ('n03', 'w5_a', "Previously, I refused to sign a lie at work. And I came home to a broken window and a note. Friday. Last warning."),
 ('n04', 'w5_c', "Around midnight I went in the kitchen and got the olive oil. I didn't know any fancy prayer. I just knew what we read today."),
 ('n05', 'w5_d', "Tonight in Cover to Cover we read Exodus forty. Before the glory came, Moses was told to anoint everything."),
 ('n06', 'w5_d', K('Exodus 40:9')),
 ('n07', 'w5_c', "So I went door to door in my own house. Front door. Back door. Marcus's room. The broken window. And I said, this house belongs to the Lord."),
 ('n08', 'w5_e', "Then Marcus did something he hadn't done since he was eight. He got on his knees next to me in that hallway. And he prayed."),
 ('n09', 'w5_e', "He said, God, I'm sorry. I brought this to my mother's house. Take it back."),
 ('n10', 'w5_d', K('Exodus 40:34')),
 ('n11', 'w5_f', "In the unseen, the glory filled our little house on the east side. And everything pressing on the windows had to back up. Glory and fear can't stay in the same room."),
 ('n12', 'w5_g', "We fell asleep right there in the hallway. And at seven in the morning, my phone rang. A number I didn't know."),
 ('n13', 'w5_g', "It was a man's voice. Ma'am, my name is Detective Hayes. I need to talk to your son about some packages."),
 ('n14', 'w5_g', CTA('What Was Taken')),
], {
 'w5_a': f"{NAOMI} and {MARCUS} sitting close together on a living room couch at night with every lamp on, plastic sheeting taped over a broken window behind them, tense, {HOUSE}" + MOD,
 'w5_b': f"many smoky shadow figures pressed against the outside of a small house's windows at night, the windows glowing faintly from inside" + UNSEEN,
 'w5_c': f"{NAOMI} touching olive oil from a small glass bottle onto a wooden door frame at night, eyes closed, lips moving in prayer, {HOUSE}" + MOD,
 'w5_d': "Moses with a white beard anointing the tabernacle tent and its golden lampstand with oil from a horn, a cloud above, wilderness" + BIB,
 'w5_e': f"{NAOMI} and {MARCUS} kneeling side by side in a narrow hallway at night with heads bowed in prayer, soft lamp light, {HOUSE}" + MOD,
 'w5_f': f"a radiant golden cloud of glory filling the rooms of a small house at night while shadow figures outside are pushed back from the windows" + UNSEEN,
 'w5_g': f"{NAOMI} asleep sitting against a hallway wall at sunrise, her phone lighting up with an incoming call beside her, {MARCUS} asleep on her shoulder, morning light, {HOUSE}" + MOD,
}, {
 'w5_a': "they flinch as headlights sweep across the plastic sheet", 'w5_b': "shadows press and slide along the glass",
 'w5_c': "she draws a line of oil on the frame, the lamp flickers", 'w5_d': "oil drips from the horn, the cloud above slowly glows",
 'w5_e': "they bow lower, shoulders shaking softly", 'w5_f': "golden light spreads through the rooms, shadows retreat",
 'w5_g': "the phone screen lights and buzzes, sunlight brightens",
})

E['uw6'] = ep(6, 'WHAT WAS TAKEN', [
 ('n01', 'w6_a', "Marcus could have lied. The detective even left him room to. He looked at me. And then he told the truth. All of it."),
 ('n02', 'w6_b', "In the unseen, the enemy was holding a list. Every wrong thing my son had done. Because the enemy builds his case out of what we hide."),
 ('t0',),
 ('n03', 'w6_a', "Previously, God's glory filled our house. And the next morning a detective called about the packages."),
 ('n04', 'w6_a', "The men Marcus worked for were already being watched. The detective needed someone to say what he'd seen. And he needed to know where the missing package went."),
 ('n05', 'w6_d', "Marcus knew. Nobody stole it. He sold what was in it, and said it was stolen. That's why he owed them. He'd been carrying that lie for a month."),
 ('n06', 'w6_c', "Tonight in Cover to Cover we read Leviticus five and six. God didn't only say confess. He said give it back. And add to it."),
 ('n07', 'w6_c', K('Leviticus 5:5')),
 ('n08', 'w6_c', K('Leviticus 6:5')),
 ('n09', 'w6_d', "So my son wrote it all down. Every name. Every place. And then he said, Mom, the church money. I can't pay them with it. That's not mine to pay with."),
 ('n10', 'w6_d', "He wanted to give back every dollar. Plus a fifth. He said he'd work it off."),
 ('n11', 'w6_e', "And in the unseen, that list started to burn. Because when you confess and make it right, the enemy loses his evidence."),
 ('n12', 'w6_e', "Repentance isn't only being sorry. It's handing back what you took, so nobody can hold it over you again."),
 ('n13', 'w6_f', "Friday evening we drove to church to return the envelopes. And as we got out of the car, a black truck rolled into the parking lot. The same truck from the gas station."),
 ('n14', 'w6_f', CTA('Fire from Before the Lord. The season finale')),
], {
 'w6_a': f"{MARCUS} sitting at a table in a police interview room with {NAOMI} beside him, across from a middle-aged Black male detective in a sport coat with a notepad, harsh overhead light" + MOD,
 'w6_b': f"{DARK} holding a long unrolled blank parchment scroll beside a teenage boy at a table" + UNSEEN,
 'w6_c': "an Israelite man bringing a ram to a priest in white linen at the bronze altar outside the tabernacle, smoke rising" + BIB,
 'w6_d': f"{MARCUS} writing on a yellow legal pad at a table, tears on his face, {NAOMI} with her hand on his back, police interview room" + MOD,
 'w6_e': f"a long blank parchment scroll held by a shadow figure catching fire from a beam of golden light and burning away into embers" + UNSEEN,
 'w6_f': f"a church parking lot at dusk, {NAOMI} and {MARCUS} standing by their car turning to look as a black SUV rolls in with its headlights on, small brick church behind them" + MOD,
}, {
 'w6_a': "the detective slides the notepad forward, the boy looks up", 'w6_b': "the scroll unrolls slowly, smoke drifts",
 'w6_c': "smoke rises from the altar, the ram steps forward", 'w6_d': "he writes slowly, she rubs his back",
 'w6_e': "the scroll burns away into glowing embers", 'w6_f': "the SUV rolls forward slowly, headlights sweep across them",
})

E['uw7'] = ep(7, 'FIRE FROM BEFORE THE LORD', [
 ('n01', 'w7_a', "Two men got out of that truck. And my son, the one I'd been praying over for forty days, stepped in front of me."),
 ('n02', 'w7_b', "In the unseen, the parking lot was full. And for the first time, I saw how big the side I chose really was."),
 ('t0',),
 ('n03', 'w7_a', "Previously, Marcus told the truth and gave back what he took. Then the men he owed found us at church."),
 ('n04', 'w7_a', "One of them said, You talked. Marcus said, I did. And I'm not running anymore."),
 ('n05', 'w7_d', "That's when a second set of headlights came in. Detective Hayes had followed them. He'd been following them all week."),
 ('n06', 'w7_d', "No shots. No chase. Just handcuffs, and my son shaking in my arms."),
 ('n07', 'w7_c', "Tonight in Cover to Cover we read Leviticus nine. Aaron did everything God said. The offering. The blessing. Then God answered with fire."),
 ('n08', 'w7_c', K('Leviticus 9:24')),
 ('n09', 'w7_e', "We walked into that church shaking. Somebody started a song, and the whole church was on its feet. And Marcus went down to the altar on his own."),
 ('n10', 'w7_e', "I didn't see fire fall that night. But I saw my son's face. And that was fire from before the Lord."),
 ('n11', 'w7_f', "Monday morning, an email from work. The badge records proved I was never in the building. My name was cleared. The person who used my login was gone."),
 ('n12', 'w7_b', "Here is what I learned. The war is real. But it is not won by fear, or shortcuts, or hiding. It's won by choosing a side, refusing to move without Him, telling the truth, and making it right."),
 ('n13', 'w7_g', "But the war doesn't end in one season. As we drove home, I saw something standing at the end of our street. Watching."),
 ('n14', 'w7_g', CTA(None)),
], {
 'w7_a': f"a church parking lot at dusk, {MARCUS} stepping protectively in front of {NAOMI} as two men in dark jackets get out of a black SUV, seen from behind" + MOD,
 'w7_b': f"a church parking lot at dusk filled with a host of towering warrior angels in white and gold armor standing around a mother and son, smoky shadow figures fleeing at the edges" + UNSEEN,
 'w7_c': "Aaron the high priest with arms raised before the bronze altar as fire falls from heaven and consumes the offering, the people falling on their faces, the tabernacle behind" + BIB,
 'w7_d': f"police cars with flashing lights in a church parking lot at dusk, two men in dark jackets being handcuffed beside a black SUV, {NAOMI} holding {MARCUS} in a tight embrace in the foreground" + MOD,
 'w7_e': f"a small Black church sanctuary full of people on their feet worshiping with hands raised, {MARCUS} kneeling at the altar rail, {NAOMI} behind him with her hand on his shoulder, warm light" + MOD,
 'w7_f': f"{NAOMI} at her kitchen table in the morning reading an email on her phone, hand over her mouth in relief, sunlight, coffee mug, {HOUSE}" + MOD,
 'w7_g': f"a quiet Detroit residential street at night seen through a car windshield, and far at the end of the street a faint smoky shadow figure standing under a streetlight, watching" + UNSEEN,
}, {
 'w7_a': "the men step forward, the boy moves in front of his mother", 'w7_b': "the angels stand firm, light pulses, the shadows flee",
 'w7_c': "fire falls from above onto the altar, people bow down", 'w7_d': "police lights flash, she holds him tighter",
 'w7_e': "people sway and lift their hands, the boy bows his head", 'w7_f': "she lowers the phone and exhales, sunlight brightens",
 'w7_g': "the car drives forward slowly, the far figure stays still",
})

# ---- Auntie Bisi: comic relief (her ask Dec 19: not all serious, dark African humor)
BISI = "a heavyset Nigerian auntie in her sixties wearing a bright orange and purple ankara wrapper dress and a tall matching gele headwrap, reading glasses low on her nose"
FUNNY = MOD.replace('moody dramatic lighting', 'warm lighting, lighthearted comedic moment')
ADD = {
 'uw1': ('n11', [
  ('h1', 'w1_z', "Then my next-door neighbor, Auntie Bisi, knocked on the back door. Because Auntie Bisi hears everything."),
  ('h2', 'w1_z', "She saw the torn card in the trash and said, Naomi! Fifty dollars to hear the future? Come, I will read it for you free. God knows the end from the beginning. Keep your money."),
  ('h3', 'w1_f', "And in the unseen, I promise you, that demon looked embarrassed.")],
  {'w1_z': f"{BISI} standing at a kitchen back door at night with one hand on her hip holding up a torn business card, while {NAOMI} laughs through her tears, {HOUSE}" + FUNNY},
  {'w1_z': "the auntie waves the torn card and shakes her head, the other woman laughs"}),
 'uw2': ('n07', [
  ('h1', 'w2_z', "Then I looked next door. Auntie Bisi was on her porch in her wrapper at two in the morning, holding a broom."),
  ('h2', 'w2_z', "I said, Auntie, what are you doing? She said, If the devil is outside, he will meet me first. I have been sweeping my compound since nineteen seventy-nine."),
  ('h3', 'w2_y', "In the unseen, those shadows took one look at that broom and decided to wait in the car.")],
  {'w2_z': f"{BISI} standing on a porch at night holding a straw broom like a weapon, fierce expression, porch light, Detroit street" + FUNNY,
   'w2_y': f"smoky shadow figures shrinking back and cowering from an auntie in a gele headwrap holding up a straw broom on a porch at night, comedic" + UNSEEN},
  {'w2_z': "she lifts the broom and plants her feet, the porch light flickers", 'w2_y': "the shadows shrink back quickly from the broom"}),
 'uw3': ('n08', [
  ('h1', 'w3_z', "Auntie Bisi came too. With a pot of jollof rice big enough to feed the tribe of Judah."),
  ('h2', 'w3_z', "She said, You cannot fight the enemy on an empty stomach. Even Elijah ate before he ran. Sit down. Pray after.")],
  {'w3_z': f"{BISI} proudly carrying a huge steaming pot of jollof rice into a church fellowship hall, church members smiling" + FUNNY},
  {'w3_z': "she sets the big pot down, steam rises, people laugh"}),
 'uw4': ('n10', [
  ('h1', 'w4_z', "When I told Auntie Bisi about HR, she clapped her hands once. Ehn! They want you to sign a lie?"),
  ('h2', 'w4_z', "Tell them your hand has arthritis. It only bends for the truth.")],
  {'w4_z': f"{BISI} sitting on a living room couch gesturing dramatically with both hands while {NAOMI} laughs beside her, evening lamp light, {HOUSE}" + FUNNY},
  {'w4_z': "the auntie claps and waves her hands, the woman beside her laughs"}),
 'uw5': ('n07', [
  ('h1', 'w5_z', "Then Auntie Bisi came over with her own oil. A big bottle. From her kitchen. Vegetable oil."),
  ('h2', 'w5_z', "I said, Auntie, that's for frying. She said, God is not reading the label, He is reading your faith. And she anointed that front door so much, the knob would not turn until Tuesday.")],
  {'w5_z': f"{BISI} generously pouring a large plastic bottle of cooking oil onto a front door frame at night while {NAOMI} watches wincing and laughing, {HOUSE}" + FUNNY},
  {'w5_z': "oil drips down the door, the auntie keeps pouring, the woman covers her laugh"}),
 'uw6': ('n04', [
  ('h1', 'w6_z', "Auntie Bisi insisted on coming to the police station. She sat in the lobby reading Psalm ninety-one out loud. Very loud."),
  ('h2', 'w6_z', "The officer at the desk asked if she needed anything. She said, No, my son. I am not here for trouble. I am here as backup.")],
  {'w6_z': f"{BISI} sitting in a police station lobby reading a large Bible aloud with great expression, a young officer at the front desk staring at her, fluorescent light" + FUNNY},
  {'w6_z': "she reads aloud with big gestures, the officer blinks and stares"}),
 'uw7': ('n06', [
  ('h1', 'w7_z', "And then, from behind the church van, Auntie Bisi. With the broom."),
  ('h2', 'w7_z', "She pointed it at that black truck and said, Ehen! Today you will know this street has a landlord. And His name is Jesus."),
  ('h3', 'w7_y', "In the unseen, every shadow on that lot ran. To this day I'm not sure if it was the angels or the broom.")],
  {'w7_z': f"{BISI} stepping out from behind a church van at dusk pointing a straw broom like a sword, police lights flashing blue and red behind her" + FUNNY,
   'w7_y': f"smoky shadow figures fleeing in every direction across a church parking lot at dusk from warrior angels and an auntie with a straw broom, comedic" + UNSEEN},
  {'w7_z': "she marches forward pointing the broom, police lights flash", 'w7_y': "the shadows scatter and flee, light pulses"}),
}
for k, (after, rows, sh, mo) in ADD.items():
    L = E[k]['L']; i = next(j for j, r in enumerate(L) if r[0] == after) + 1
    E[k]['L'] = L[:i] + rows + L[i:]; E[k]['shots'].update(sh); E[k]['motion'].update(mo)

"""Wait, What Does That Mean? (series key wwm) -- hard sayings of the Bible, explained with KJV backing.
Realistic style (like our dramas), vertical Shorts. English first; fr/es slots carry the English text until dubbed.
Episode keys use 101+ so the week-6 pipeline (reference pictures + motion on every shot) applies.
Devil: two looks she approved Dec 22 2026 -- DEVIL (B, bald, ram horns, black suit) and DEVILC (C, silver hair, velvet, serpent cane)."""
from ser_eps import ep, DEVIL, VBIB, VUNSEEN
import ser_eps6
from ser_eps6 import DEVILC

JADE = "a Black woman in her mid thirties with shoulder-length natural curls, wearing a soft cream knit sweater and small gold hoop earrings"
DARIUS = "a Black man in his late thirties with a short fade and a neat beard, wearing a navy henley shirt"
MOSES = "Moses, an older Hebrew man with a long grey beard and weathered face, wearing a woven wool robe and a brown mantle"
ser_eps6.CHARS.update({'jade': [JADE], 'darius': [DARIUS], 'moses': [MOSES]})
HOME = ", a modern-day Detroit home at night, cinematic film still, warm dramatic lighting, photorealistic, highly detailed, vertical 9:16 composition, no text, no logos"

def T(s): return (s, s, s)

T1 = T('A Jealous God')
ep('wwm101', 'wwm', 1, T1, [
 ('d1', 'w1_a', 'D', T("Jealous? Your God calls Himself jealous? In any other relationship, they would tell you to run.")),
 ('n0', 'w1_b', 'N', T("Wait. What does that mean? Episode one. A jealous God.")),
 ('v1', 'w1_c', 'N', 'V:Exodus 34:14'),
 ('n1', 'w1_d', 'N', T("I will be honest. When I read that, I stopped. Everything we hear says jealousy is a red flag. So is God a red flag? Let's let the Bible answer.")),
 ('n2', 'w1_e', 'N', T("First, God talks about His people like a marriage covenant.")),
 ('v2', 'w1_e', 'N', 'V:Jeremiah 3:14'),
 ('n3', 'w1_f', 'N', T("A husband who doesn't care who his wife runs to isn't free. He's absent. God's jealousy guards what belongs together. Paul felt it too.")),
 ('v3', 'w1_f', 'N', 'V:2 Corinthians 11:2'),
 ('n4', 'w1_g', 'N', T("But the enemy twists everything. There is a kind of jealousy the Bible warns about.")),
 ('v4', 'w1_g', 'N', 'V:Proverbs 6:34'),
 ('n5', 'w1_h', 'N', T("And envy, wanting what belongs to someone else, is never called good.")),
 ('v5', 'w1_h', 'N', 'V:1 Corinthians 13:4'),
 ('n6', 'w1_i', 'N', T("So here is the line Scripture draws. Holy jealousy guards a covenant. Envy grabs what isn't yours. One protects love. The other poisons it. And that saying, jealousy is a sign of insecurity? That's a modern saying. It's not a verse.")),
 ('d2', 'w1_j', 'D', T("Hmm. She read the whole chapter.")),
 ('n7', 'w1_k', 'N', T("So when God says His name is Jealous, He is not controlling you. He is saying you are worth guarding. He will not share you with what would destroy you.")),
 ('v6', 'w1_k', 'N', 'V:Deuteronomy 4:24'),
 ('n8', 'w1_l', 'N', T("When you hear jealous God, does it feel like a warning, or like being wanted? Comment Received if this spoke to you. And follow for the next episode, Other Lovers.")),
], {
 'w1_a': f"{DEVIL} leaning toward the camera in a dim hallway, one eyebrow raised, speaking smoothly with a knowing smirk" + VUNSEEN,
 'w1_b': f"{MOSES} standing on the rocky top of Mount Sinai in a storm of cloud and golden light, holding two blank stone tablets" + VBIB,
 'w1_c': f"{MOSES} kneeling on the mountaintop, face bowed, as fire and cloud swirl above him" + VBIB,
 'w1_d': f"{JADE} sitting at her kitchen table at night with an open Bible, frowning thoughtfully, one hand on her forehead" + HOME,
 'w1_e': "an ancient Hebrew wedding under a woven canopy at dusk, bride and groom holding hands, families gathered with oil lamps" + VBIB,
 'w1_f': "the apostle Paul, a bearded man in a simple wool robe, writing a letter by oil lamp in a stone room, intense and caring expression, first century" + VBIB.replace('ancient Israel in the wilderness around 1400 BC', 'first century Corinth'),
 'w1_g': f"{DEVILC} standing in deep shadow, leaning on his serpent cane, watching coldly" + VUNSEEN,
 'w1_h': f"{DARIUS} sitting on a couch scrolling his phone, face lit blue by the screen, jaw tight with envy" + HOME,
 'w1_i': f"{JADE} and {DARIUS} sitting at the kitchen table together with an open Bible between them, talking it through, warm light" + HOME,
 'w1_j': f"{DEVIL} standing back in the shadows, arms crossed, annoyed and defeated" + VUNSEEN,
 'w1_k': f"{JADE} at her kitchen table, looking up from her Bible with a calm peaceful smile, soft golden light on her face" + HOME,
 'w1_l': f"{MOSES} coming down the mountain at dawn carrying two stone tablets, his face shining with light" + VBIB,
})
ser_eps6.MOTION.update({
 'w1_a': 'he leans in slowly toward the camera, smirking, shadows shift behind him',
 'w1_j': 'he crosses his arms and steps back into the shadows, smoke curling',
 'w1_g': 'he taps the serpent cane once and narrows his eyes, smoke drifts',
 'w1_l': 'he walks slowly down the rocky path, light glowing from his face, robes moving in the wind',
})

# ---------------- Episode 2: Other Lovers (Exodus 34:15-16) ----------------
VOLD = lambda era: VBIB.replace('ancient Israel in the wilderness around 1400 BC', era)
ep('wwm102', 'wwm', 2, T('Other Lovers'), [
 ('d1', 'w2_a', 'D', T("Whoring? That is such an ugly word for a little dinner invitation.")),
 ('n0', 'w2_b', 'N', T("Wait. What does that mean? Episode two. Other lovers.")),
 ('v1', 'w2_b', 'N', 'V:Exodus 34:16'),
 ('n1', 'w2_c', 'N', T("That word is harsh on purpose. In the King James, going a whoring after other gods means giving an idol the love and loyalty that belong to God. The Bible calls it adultery because the covenant is a marriage.")),
 ('v2', 'w2_e', 'N', 'V:Hosea 2:7'),
 ('n2', 'w2_c', 'N', T("And look at how it starts in Exodus thirty four. Not with a statue. With an agreement, an invitation, a meal.")),
 ('v3', 'w2_c', 'N', 'V:Exodus 34:15'),
 ('n3', 'w2_f', 'N', T("Little yeses. When I read it, I thought of the garden. The Bible does not connect these two verses itself. But the pattern is the same. She saw it, she wanted it, she took it, and she gave it to her husband with her.")),
 ('v4', 'w2_f', 'N', 'V:Genesis 3:6'),
 ('n4', 'w2_g', 'N', T("And this is not only about romance. James calls friendship with the world spiritual adultery.")),
 ('v5', 'w2_g', 'N', 'V:James 4:4'),
 ('d2', 'w2_h', 'D', T("I never needed them to hate God. I just needed them busy loving something else.")),
 ('n5', 'w2_i', 'N', T("So what are your other lovers? Whatever gets your first thoughts, your money, your time and your trust before God does. Even Solomon, the wisest man who ever lived, was not immune.")),
 ('v6', 'w2_i', 'N', 'V:1 Kings 11:4'),
 ('n6', 'w2_j', 'N', T("But here is the part that breaks me. When Hosea's wife ran after her lovers, God told Hosea to go and get her anyway.")),
 ('v7', 'w2_j', 'N', 'V:Hosea 3:1'),
 ('n7', 'w2_k', 'N', T("That is the jealous God from episode one. He does not stop at the warning. He comes after you.")),
 ('n8', 'w2_l', 'N', T("What has been your other lover? You don't have to name it out loud. If you are coming home, comment Received. And follow for the next episode, Stiff-Necked People.")),
], {
 'w2_a': f"{DEVIL} seated at the head of a candlelit banquet table, smiling and holding out a golden cup toward the camera as an invitation" + VUNSEEN,
 'w2_b': f"{MOSES} standing on Mount Sinai at dawn holding two stone tablets, wind in his robes, clouds below him" + VBIB,
 'w2_c': "a young Hebrew man in a woven wool tunic standing at the edge of a Canaanite feast at night, smiling guests beckoning him toward a table of food beneath a carved stone idol lit by torches" + VOLD('ancient Canaan around 1400 BC'),
 'w2_e': "a young woman in a dusty rose mantle walking away down a dark village road at night, looking back over her shoulder, oil lamps in the windows behind her" + VOLD('ancient Israel around 750 BC'),
 'w2_f': "close-up of a woman's hand taking a glowing fruit from a tree in a lush green garden, a man's hand reaching in beside hers, soft morning light, leaves and vines" + VOLD('the Garden of Eden at the beginning of time'),
 'w2_g': f"{DARIUS} on the couch late at night, phone in one hand and laptop open, television glowing, an unopened Bible on the side table gathering dust" + HOME,
 'w2_h': f"{DEVILC} standing behind a sheer curtain, leaning on his serpent cane, smiling slyly as he watches" + VUNSEEN,
 'w2_i': "an elderly king with a grey beard in rich purple robes and a gold crown, standing in a palace hall among carved foreign idols and incense smoke, his face troubled" + VOLD('the palace of Jerusalem around 940 BC'),
 'w2_j': "a bearded Hebrew man in a plain brown robe in a crowded ancient marketplace, holding out a small pouch of silver to buy back a weary woman, determined loving expression" + VOLD('ancient Israel around 750 BC'),
 'w2_k': f"{JADE} and {DARIUS} kneeling together beside the couch with an open Bible, heads bowed in prayer, warm lamplight" + HOME,
 'w2_l': f"{JADE} at her kitchen table at sunrise, closing her Bible with a peaceful smile, golden light through the window" + HOME,
})
ser_eps6.MOTION.update({
 'w2_a': 'he lifts the golden cup slightly toward the camera and smiles, candle flames flicker',
 'w2_h': 'the curtain sways, he tilts his head and smiles slowly, smoke drifts',
 'w2_j': 'he holds out the silver pouch and steps forward, the crowd moves around him',
})

# ================= All That Openeth the Matrix (series key mtx) =================
ep('mtx101', 'mtx', 1, T('What Is the Matrix?'), [
 ('d1', 'x1_a', 'D', T("The matrix? Oh, let them think it is a movie. Nobody reads the old words anymore.")),
 ('n0', 'x1_b', 'N', T("All that openeth the matrix. Episode one. Wait, what is the matrix?")),
 ('v1', 'x1_b', 'N', 'V:Exodus 34:19'),
 ('n1', 'x1_c', 'N', T("In the King James, matrix is an old word for the womb. It comes from the Latin word for womb, from the word for mother. So all that openeth the matrix means the firstborn, the first to open the womb.")),
 ('n2', 'x1_d', 'N', T("And the Bible proves it. Earlier in Exodus, God gave the same law using the word womb.")),
 ('v2', 'x1_d', 'N', 'V:Exodus 13:2'),
 ('n3', 'x1_e', 'N', T("Firstborn sons, and the firstborn males of the flocks and herds, belonged to the Lord. Why? God tells us why.")),
 ('v3', 'x1_e', 'N', 'V:Numbers 3:13'),
 ('n4', 'x1_f', 'N', T("It goes back to the night of the Passover. Egypt's firstborn died. Israel's firstborn lived, because of the blood of a lamb on the door.")),
 ('v4', 'x1_f', 'N', 'V:Exodus 12:13'),
 ('d2', 'x1_g', 'D', T("A reminder. I hate reminders.")),
 ('n5', 'x1_h', 'N', T("Every firstborn after that night was a living reminder. You were spared, so you are Mine. And it did not stop with Israel. When Mary and Joseph brought baby Jesus to the temple, Luke quotes this very law.")),
 ('v5', 'x1_h', 'N', 'V:Luke 2:23'),
 ('n6', 'x1_i', 'N', T("God's own firstborn Son opened the womb. And later He would open the way for all of us.")),
 ('n7', 'x1_j', 'N', T("What is the first in your life that you give to God? Your first hour? Your first dollar? Comment Received, and follow for episode two, Spared by the Blood.")),
], {
 'x1_a': f"{DEVIL} sitting in a dark private screening room lit only by a projector beam, smirking at the camera" + VUNSEEN,
 'x1_b': f"{MOSES} on Mount Sinai writing on a stone tablet with a chisel, firelight and cloud around him" + VBIB,
 'x1_c': f"{JADE} at her kitchen table at night with an open Bible and an old leather dictionary, finger on a word, eyebrows raised in discovery" + HOME,
 'x1_d': "a Hebrew mother in a woven linen tunic and blue mantle holding her newborn firstborn son wrapped in cloth, her husband beside her, inside a tent lit by an oil lamp" + VBIB,
 'x1_e': "a Hebrew shepherd in a striped wool robe kneeling among his flock at sunrise, holding a newborn male lamb in his arms" + VBIB,
 'x1_f': "a Hebrew father painting lamb's blood with a hyssop branch on the wooden doorpost and lintel of a mud-brick house at night in Egypt, his family watching from inside by lamplight" + VBIB.replace('in the wilderness around 1400 BC', 'in Egypt around 1446 BC'),
 'x1_g': f"{DEVILC} turning away into the shadows, gripping his serpent cane, irritated" + VUNSEEN,
 'x1_h': "Mary in a blue mantle and Joseph in a brown robe presenting the baby Jesus in the stone courts of the temple in Jerusalem, an old man with a white beard reaching out with joy, morning light" + VBIB.replace('ancient Israel in the wilderness around 1400 BC', 'the temple in Jerusalem in the first century'),
 'x1_i': "an empty stone tomb at dawn with the round stone rolled away, golden sunlight pouring out of the doorway, garden around it" + VBIB.replace('ancient Israel in the wilderness around 1400 BC', 'a garden outside Jerusalem in the first century'),
 'x1_j': f"{JADE} at her kitchen table at sunrise, writing in a journal beside her open Bible, coffee steaming, peaceful smile" + HOME,
})
ser_eps6.MOTION.update({
 'x1_a': 'he leans back in the seat and smirks, the projector beam flickers and dust drifts in the light',
 'x1_f': 'he brushes blood on the doorpost with the hyssop branch, lamplight flickers, family watches',
 'x1_g': 'he turns away into the shadows, the cane taps once, smoke curls',
})

# ======== The religious crowd, then and now: Pharisees, Sadducees, Bereans, Hypocrites (Dec 23 2026) ========
# Minis (~3 min). Each pairs a first-century scene with a modern-day one. Deep-dive (15 min) versions build on these pictures later.
PHARISEE = "a first-century Pharisee, a bearded Jewish man in fine white and blue robes with a prayer shawl with long tassels and a small black leather scripture box strapped to his forehead, long woven sleeves covering his wrists, no wristwatch, no jewelry"
JESUS = "a man in a simple off-white robe and brown mantle, shown from behind or in profile, face not clearly visible"
ser_eps6.CHARS.update({'pharisee': [PHARISEE]})
V1 = VOLD('Judea in the first century')
CHURCH = ", a modern-day church in Detroit, cinematic film still, warm dramatic lighting, photorealistic, highly detailed, vertical 9:16 composition, no text, no logos"

ep('wwm108', 'wwm', 8, T('The Pharisees'), [
 ('d1', 'w8_a', 'D', T("Rules, rules, rules. Give them enough rules, and they will forget all about the God who gave them.")),
 ('n0', 'w8_b', 'N', T("Wait. What does that mean? Episode eight. The Pharisees.")),
 ('n1', 'w8_b', 'N', T("In the Gospels, the Pharisees were Jewish teachers who were very strict about keeping God's law and the traditions of their elders. The apostle Paul was one.")),
 ('v1', 'w8_b', 'N', 'V:Acts 23:6'),
 ('n2', 'w8_c', 'N', T("So loving God's law was never their problem. Jesus named the problem.")),
 ('v2', 'w8_c', 'N', 'V:Matthew 23:5'),
 ('n3', 'w8_d', 'N', T("Phylacteries were small boxes with Scripture inside, worn on the forehead and the arm. Making them broad meant making sure everybody saw how holy you were.")),
 ('n4', 'w8_e', 'N', T("Today it looks like praying so the camera catches it. Posting the offering envelope. Quoting a verse to win the argument instead of winning the person.")),
 ('n5', 'w8_f', 'N', T("And Jesus said they counted the smallest herbs from the garden for the tithe, and skipped what mattered most.")),
 ('v3', 'w8_f', 'N', 'V:Matthew 23:23'),
 ('n6', 'w8_g', 'N', T("Then He told a story about two men praying in the temple. The first one prayed like this.")),
 ('v4', 'w8_g', 'N', 'V:Luke 18:11'),
 ('d2', 'w8_i', 'D', T("I love a man who prays about himself.")),
 ('n7', 'w8_h', 'N', T("The other man, a tax collector, couldn't even look up.")),
 ('v5', 'w8_h', 'N', 'V:Luke 18:13'),
 ('n8', 'w8_j', 'N', T("Jesus said the tax collector went home justified, not the Pharisee. And not every Pharisee was against Jesus. One of them came to Him at night with honest questions.")),
 ('v6', 'w8_j', 'N', 'V:John 3:1'),
 ('n9', 'w8_k', 'N', T("So the question isn't, am I a Pharisee? It's, who am I doing this for?")),
 ('v7', 'w8_k', 'N', 'V:Matthew 5:20'),
 ('n10', 'w8_l', 'N', T("Where have you been doing the right thing for the wrong audience? Comment Received if this one found you. And follow for the next episode, the Sadducees.")),
], {
 'w8_a': f"{DEVIL} standing behind a tall stack of ancient scrolls and rule books in a dim stone hall, smirking at the camera" + VUNSEEN,
 'w8_b': f"{PHARISEE} standing in the stone courts of the temple in Jerusalem, holding a scroll, crowds passing" + V1,
 'w8_c': f"{PHARISEE} standing on a dusty stone street corner of ancient Jerusalem with his arms raised in prayer while townspeople in robes and head coverings stop and stare, stone houses, no modern buildings" + V1,
 'w8_d': f"close-up of {PHARISEE}, sleeves covering his wrists, adjusting the large leather scripture box on his forehead in a bronze mirror" + V1,
 'w8_e': f"{DARIUS} kneeling at the altar with his eyes closed while holding up his phone to film himself praying, people watching from the pews" + CHURCH,
 'w8_f': f"{PHARISEE} carefully counting tiny sprigs of mint and cumin seeds on a stone table, while a poor widow in a ragged mantle and a hungry child wait ignored behind him, everyone in ancient robes, no modern objects" + V1,
 'w8_g': f"{PHARISEE} standing tall in the temple court, chin raised, praying loudly with his eyes open, looking down at a man behind him" + V1,
 'w8_h': "a humble tax collector in a plain grey robe standing far back by a temple pillar, head bowed, beating his chest, tears on his face" + V1,
 'w8_i': f"{DEVILC} leaning on his serpent cane in the shadows of a temple pillar, smiling with satisfaction" + VUNSEEN,
 'w8_j': f"a Pharisee in a fine robe with a lamp, sitting with {JESUS} on a rooftop at night, talking earnestly under the stars" + V1,
 'w8_k': f"{JADE} in a church pew with her Bible open, looking down thoughtfully at her own hands, soft light" + CHURCH,
 'w8_l': f"{JADE} at her kitchen table at sunrise, closing her Bible with a peaceful smile" + HOME,
})

ep('wwm109', 'wwm', 9, T('The Sadducees'), [
 ('d1', 'w9_a', 'D', T("Resurrection? Angels? Come now. Keep it reasonable. Keep it where you can see it.")),
 ('n0', 'w9_b', 'N', T("Wait. What does that mean? Episode nine. The Sadducees.")),
 ('n1', 'w9_b', 'N', T("The Sadducees were another group in Jesus' day. The Bible tells us exactly what set them apart.")),
 ('v1', 'w9_c', 'N', 'V:Acts 23:8'),
 ('n2', 'w9_d', 'N', T("In the book of Acts, they stood with the high priest and the captain of the temple. These were the people at the top.")),
 ('v2', 'w9_d', 'N', 'V:Acts 5:17'),
 ('n3', 'w9_e', 'N', T("So they came to Jesus with a trick question. A woman married seven brothers, one after another, after each one died. In the resurrection, whose wife will she be?")),
 ('n4', 'w9_f', 'N', T("Jesus didn't take the bait.")),
 ('v3', 'w9_f', 'N', 'V:Matthew 22:29'),
 ('n5', 'w9_f', 'N', T("Not knowing the Scriptures. Not knowing the power of God. Both.")),
 ('n6', 'w9_g', 'N', T("Then He answered from the books of Moses, where God spoke to Moses at the burning bush.")),
 ('v4', 'w9_g', 'N', 'V:Matthew 22:32'),
 ('n7', 'w9_h', 'N', T("Today it sounds like, I believe in God, I just don't believe in all that supernatural stuff. A faith that stops right where my eyes stop.")),
 ('d2', 'w9_i', 'D', T("If they don't believe there is a tomorrow with God, they will live like today is all there is.")),
 ('n8', 'w9_j', 'N', T("Paul said it plainly. Without the resurrection, everything falls.")),
 ('v5', 'w9_j', 'N', 'V:1 Corinthians 15:14'),
 ('n9', 'w9_k', 'N', T("But the tomb is empty.")),
 ('v6', 'w9_k', 'N', 'V:Matthew 28:6'),
 ('n10', 'w9_l', 'N', T("Where have you made God smaller so He fits what you can explain? Comment Received. And follow for the next episode, the Bereans.")),
], {
 'w9_a': f"{DEVIL} sitting at a sleek modern desk with a laptop and a calculator, waving one hand dismissively, smirking" + VUNSEEN,
 'w9_b': "a group of wealthy first-century Sadducee priests in rich embroidered robes and turbans standing on the marble steps of the temple in Jerusalem, proud and cold" + V1,
 'w9_c': "a Sadducee priest in rich robes closing a scroll firmly with a skeptical expression, while beside him a Pharisee argues and points upward" + V1,
 'w9_d': "the high priest in a jeweled breastplate and turban seated in the stone council hall, Sadducee priests and temple guards standing around him" + V1,
 'w9_e': f"a smug Sadducee priest counting off seven fingers as he questions {JESUS} in the temple court, a crowd listening" + V1,
 'w9_f': f"{JESUS} answering the Sadducees calmly in the temple court, one hand raised, the priests stunned, crowd leaning in" + V1,
 'w9_g': f"a younger Hebrew shepherd with a dark beard in a woven wool robe, kneeling barefoot with his sandals beside him, before a small thorny desert bush wrapped in bright flame yet its green leaves unburned, rocky mountainside" + VBIB,
 'w9_h': f"{DARIUS} at a coffee shop table shrugging and shaking his head while a friend holds a Bible across from him" + HOME.replace('home at night', 'coffee shop by day'),
 'w9_i': f"{DEVILC} watching from behind a dark glass window, leaning on his serpent cane, a cold smile" + VUNSEEN,
 'w9_j': "the apostle Paul, a bearded man in a simple wool robe with long sleeves covering his wrists, no wristwatch, writing on a parchment scroll with a reed pen by oil lamp in a stone room, intense and earnest" + VOLD('first century Ephesus'),
 'w9_k': "an empty stone tomb at dawn with the round stone rolled away and folded linen inside, golden sunlight pouring out, two women in mantles looking in with wonder" + VOLD('a garden outside Jerusalem in the first century'),
 'w9_l': f"{JADE} on her front porch at sunrise looking up at the sky with a hopeful smile, a plain black book with no lettering held closed against her chest, trees behind her, no cars" + HOME.replace('at night', 'at sunrise'),
})

ep('wwm110', 'wwm', 10, T('The Bereans'), [
 ('d1', 'w10_a', 'D', T("Don't check it. Just share it. If it sounds holy, it must be true.")),
 ('n0', 'w10_b', 'N', T("Wait. What does that mean? Episode ten. The Bereans.")),
 ('n1', 'w10_b', 'N', T("Paul and Silas had to leave Thessalonica in the middle of the night. They went on to a city called Berea, and went straight to the synagogue.")),
 ('v1', 'w10_b', 'N', 'V:Acts 17:10'),
 ('n2', 'w10_c', 'N', T("And the Bible gives the people of Berea a title. Noble.")),
 ('v2', 'w10_c', 'N', 'V:Acts 17:11'),
 ('n3', 'w10_d', 'N', T("Notice two things. They were eager, with all readiness of mind. And they checked. Even an apostle. Every day.")),
 ('n4', 'w10_e', 'N', T("And what happened when they checked?")),
 ('v3', 'w10_e', 'N', 'V:Acts 17:12'),
 ('n5', 'w10_f', 'N', T("Today that looks like hearing a sermon, a viral clip, a quote with a Bible verse attached, and opening your own Bible before you hit share.")),
 ('d2', 'w10_g', 'D', T("Half a verse is my favorite verse.")),
 ('n6', 'w10_h', 'N', T("Even the devil quoted Scripture to Jesus in the wilderness. And Jesus answered him with Scripture.")),
 ('v4', 'w10_h', 'N', 'V:Matthew 4:7'),
 ('n7', 'w10_i', 'N', T("So check it. Every time.")),
 ('v5', 'w10_i', 'N', 'V:1 Thessalonians 5:21'),
 ('v6', 'w10_j', 'N', 'V:1 John 4:1'),
 ('n8', 'w10_k', 'N', T("That is what we do here. We read it cover to cover, and we let the Bible answer. And if the Bible doesn't say it, we say so.")),
 ('n9', 'w10_l', 'N', T("What is one thing you believed for years, and then found out it isn't in the Bible? Comment Received. And follow for the next episode, Hypocrites.")),
], {
 'w10_a': f"{DEVIL} holding a glowing smartphone toward the camera with a share button lit up, grinning" + VUNSEEN,
 'w10_b': "the apostle Paul and Silas, two bearded men in travel-worn wool robes, walking at night along a Roman road toward the lamp-lit gates of a hillside city" + VOLD('Macedonia in the first century'),
 'w10_c': "men and women of Berea seated in a stone synagogue, unrolling scrolls of the Scriptures on a long wooden table, reading closely by lamplight" + VOLD('Berea in Macedonia in the first century'),
 'w10_d': "an older Berean man tracing the lines of a Hebrew scroll with his finger while a young woman beside him checks another scroll, both focused" + VOLD('Berea in Macedonia in the first century'),
 'w10_e': "a group of Berean men and women, Jews and Greeks, gathered around Paul in a courtyard, faces bright with belief" + VOLD('Berea in Macedonia in the first century'),
 'w10_f': f"{JADE} on her couch holding her phone in one hand and flipping through her open Bible with the other, checking a verse" + HOME,
 'w10_g': f"{DEVILC} tearing a page in half, holding up one torn half with a sly smile, leaning on his serpent cane" + VUNSEEN,
 'w10_h': f"{JESUS} standing on the high edge of the temple wall above Jerusalem, a dark shadowy tempter beside him, wind blowing" + V1,
 'w10_i': f"{JADE} and {DARIUS} at the kitchen table with two open Bibles, comparing verses side by side" + HOME,
 'w10_j': f"{JADE} highlighting a verse in her Bible with a yellow highlighter, close-up of her hand and the page" + HOME,
 'w10_k': f"{JADE} reading her Bible aloud with a warm smile, phone propped up recording for a Bible study" + HOME,
 'w10_l': f"{JADE} at her kitchen table at sunrise, closing her Bible with a peaceful smile" + HOME,
})

ep('wwm111', 'wwm', 11, T('Hypocrites'), [
 ('d1', 'w11_a', 'D', T("Everybody wears one. Just make sure yours is smiling.")),
 ('n0', 'w11_b', 'N', T("Wait. What does that mean? Episode eleven. Hypocrites.")),
 ('n1', 'w11_b', 'N', T("The word hypocrite comes from the Greek word for a stage actor. Someone playing a part, often behind a mask.")),
 ('n2', 'w11_c', 'N', T("Jesus used that word for people who did good things just to be seen.")),
 ('v1', 'w11_c', 'N', 'V:Matthew 6:5'),
 ('n3', 'w11_d', 'N', T("They have their reward. The applause was the whole payment.")),
 ('n4', 'w11_e', 'N', T("He also warned about judging other people while ignoring ourselves.")),
 ('v2', 'w11_e', 'N', 'V:Matthew 7:5'),
 ('n5', 'w11_f', 'N', T("And He said this to the religious leaders.")),
 ('v3', 'w11_f', 'N', 'V:Matthew 23:27'),
 ('n6', 'w11_g', 'N', T("Today it's the filter. The perfect family picture right after the worst fight. The church voice that disappears in the parking lot.")),
 ('d2', 'w11_h', 'D', T("I don't need them to stop going to church. I just need them to keep the mask on.")),
 ('n7', 'w11_i', 'N', T("But here is the good news. God isn't asking you for a better mask. He wants your real face.")),
 ('v4', 'w11_i', 'N', 'V:1 Samuel 16:7'),
 ('v5', 'w11_j', 'N', 'V:Psalms 51:6'),
 ('n8', 'w11_k', 'N', T("The cure for hypocrisy isn't hiding better. It's confessing.")),
 ('v6', 'w11_k', 'N', 'V:1 John 1:9'),
 ('n9', 'w11_l', 'N', T("Where are you still performing for people? Comment Received if you are taking the mask off. And follow for what is next.")),
], {
 'w11_a': f"{DEVIL} holding up a smiling white theater mask beside his face in a dark theater, grinning" + VUNSEEN,
 'w11_b': "an ancient Greek stone theater at dusk, an actor on stage wearing a large painted mask, audience on the stone seats" + VOLD('a Greek city in the first century'),
 'w11_c': f"{PHARISEE} praying loudly with arms raised on a crowded street corner while glancing sideways to see who is watching" + V1,
 'w11_d': f"{PHARISEE} smiling proudly as people in the street applaud and bow to him" + V1,
 'w11_e': f"{DARIUS} pointing his finger and scolding a friend across a table, unaware of a large wooden beam sticking out from his own eye, symbolic" + HOME,
 'w11_f': "a row of ancient tombs carved into a hillside, freshly whitewashed and gleaming in the sun on the outside, the open doorway dark inside" + V1,
 'w11_g': f"{JADE} and {DARIUS} smiling for a family photo on their phone, then the phone lowers and their faces fall into tension" + HOME,
 'w11_h': f"{DEVILC} placing a smiling mask onto a mannequin in the shadows, leaning on his serpent cane" + VUNSEEN,
 'w11_i': f"{JADE} looking into a bathroom mirror without makeup, tears in her eyes, gently setting a smiling mask down on the counter" + HOME,
 'w11_j': f"{JADE} kneeling by her bed at night with her face in her hands, praying honestly" + HOME,
 'w11_k': f"{JADE} and {DARIUS} sitting close on the couch holding hands, talking openly, relief on their faces" + HOME,
 'w11_l': f"{JADE} at her kitchen table at sunrise, closing her Bible with a peaceful smile" + HOME,
})
ser_eps6.MOTION.update({
 'w8_a': 'he taps the stack of scrolls and smirks, dust drifts in the dim light',
 'w8_h': 'he beats his chest slowly with his head bowed, people pass by',
 'w9_a': 'he waves his hand dismissively and leans back in the chair, smoke curls',
 'w10_a': 'he holds the glowing phone toward the camera and grins, the screen light flickers on his face',
 'w10_g': 'he tears the page slowly and holds up one half, smoke drifts',
 'w11_a': 'he lifts the smiling mask up beside his face and grins, stage lights flicker',
 'w11_i': 'she sets the mask down on the counter slowly and looks at her real reflection',
})

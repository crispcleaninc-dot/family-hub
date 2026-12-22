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

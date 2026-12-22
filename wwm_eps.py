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

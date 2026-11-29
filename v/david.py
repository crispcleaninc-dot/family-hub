# To God Be the Glory, Ep. 2 — David and Goliath (1 Samuel 17, KJV quotes word for word).
L = [
 ('n01', 'N', 'c01', "Forty days. Every morning and every evening, the giant came out and shouted. And every man in Israel's army stayed where he was."),
 ('n02', 'N', 'c02', "Then a shepherd boy showed up with bread and cheese for his brothers."),
 ('t0', 'T', 'TITLE', 2.2),
 ('n03', 'N', 'c01', "Goliath of Gath. His height was six cubits and a span. His spear's head weighed six hundred shekels of iron."),
 ('g01', 'G', 'c01', "I defy the armies of Israel this day; give me a man, that we may fight together."),
 ('n04', 'N', 'c03', "When Saul and all Israel heard those words, they were dismayed, and greatly afraid. David's oldest brother was angry he had even come."),
 ('d01', 'D', 'c02', "What have I now done? Is there not a cause?"),
 ('n05', 'N', 'c04', "They brought him to King Saul."),
 ('s01', 'S', 'c04', "Thou art not able to go against this Philistine to fight with him: for thou art but a youth."),
 ('n06', 'N', 'c05', "But David had killed a lion and a bear to protect his father's sheep. And he knew who had really done it."),
 ('n07', 'N', 'c06', "He chose him five smooth stones out of the brook, and put them in a shepherd's bag. And his sling was in his hand."),
 ('g02', 'G', 'c07', "Am I a dog, that thou comest to me with staves?"),
 ('d02', 'D', 'c08', "Thou comest to me with a sword, and with a spear, and with a shield: but I come to thee in the name of the Lord of hosts.", {'slow': 1}),
 ('d03', 'D', 'c08', "For the battle is the Lord's."),
 ('n08', 'N', 'c09', "David ran toward the army. One stone. And the giant fell upon his face to the earth."),
 ('n09', 'N', 'c10', "There was no sword in the hand of David. So no man in Israel could say, look what I did."),
 ('n10', 'N', 'c11', "That is the point. God chose the youngest son, the one left out in the field, so the whole earth would know there is a God in Israel."),
 ('n11', 'N', 'c11', "What giant is shouting at you morning and evening right now? Tell me in the comments. And follow To God Be the Glory, a new story every week."),
]
TITLE = {"en": ("DAVID", "THE BATTLE IS THE LORD'S")}
CAND = {'G': ['ar-SA-HamedNeural', 'ar-EG-ShakirNeural', 'fa-IR-FaridNeural'],
        'D': ['en-US-AndrewMultilingualNeural', 'he-IL-AvriNeural', 'en-GB-RyanNeural'],
        'S': ['he-IL-AvriNeural', 'en-GB-RyanNeural', 'ar-JO-TaimNeural']}
DV = "young David about 16, olive-brown skin, curly dark hair, no beard, simple tan shepherd's tunic, leather shepherd's bag"
GL = "Goliath, an enormous Philistine giant warrior in bronze scale armor and bronze helmet, huge spear"
STY = (", ancient Israel, valley of Elah around 1020 BC, epic biblical film still, dark moody cinematic lighting, mist and haze, "
       "desaturated earth tones with warm light, photorealistic, highly detailed, vertical composition, no text")
SHOTS = {
 'c01': f"{GL} standing in a misty valley shouting up toward an army on the hill, Philistine army behind him" + STY,
 'c02': f"{DV} walking into a military camp carrying bread loaves and cheese, soldiers turning to look at him" + STY,
 'c03': "Frightened Israelite soldiers with spears crouched behind shields on a hillside, looking down into the valley, long woven sleeves covering the wrists and forearms, strictly ancient clothing and gear" + STY,
 'c04': f"Tall King Saul in a crown and armor looking down doubtfully at {DV} inside a royal tent, long woven sleeves covering the wrists and forearms, strictly ancient clothing and gear" + STY,
 'c05': f"{DV} at night in the wilderness protecting his sheep, a lion in the shadows, stars above, long woven sleeves covering the wrists and forearms, strictly ancient clothing and gear" + STY,
 'c06': f"{DV} kneeling at a shallow brook choosing smooth stones, a sling over his shoulder, morning mist" + STY,
 'c07': f"{GL} laughing and pointing his huge spear down at a small figure in the valley" + STY,
 'c08': f"{DV} standing alone in the valley facing the giant, sling in hand, light breaking through clouds behind him, long woven sleeves covering the wrists and forearms, strictly ancient clothing and gear" + STY,
 'c09': f"{DV} running forward swinging a sling overhead toward the giant, dust and mist, both armies watching" + STY,
 'c10': "The giant fallen face down in the dust of the valley, Philistine soldiers fleeing in the distance, Israelite army charging down the hill" + STY,
 'c11': f"{DV} standing on a hilltop at sunset with his sheep, looking up at the sky, peaceful" + STY,
}
MOTION = {
 'c01': "the giant raises his spear and shouts, mist swirls, the army behind him stirs",
 'c02': "David walks forward, soldiers turn their heads, smoke from fires drifts",
 'c03': "the soldiers shift nervously and look down, wind moves their cloaks",
 'c04': "the king leans down and frowns, David lifts his chin, torchlight flickers",
 'c05': "David steps forward with his staff, the sheep huddle, the lion's eyes glint",
 'c06': "his hand lifts a stone from the water, water ripples, mist drifts",
 'c07': "the giant throws his head back laughing and points the spear",
 'c08': "wind moves his tunic, he grips the sling, light rays spread through the clouds",
 'c09': "he runs and whirls the sling, dust kicks up, camera tracks with him",
 'c10': "soldiers run, dust drifts across the valley, banners fall",
 'c11': "wind moves the grass and his hair, the sun sets, sheep graze, slow crane up",
}

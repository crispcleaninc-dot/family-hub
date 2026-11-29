# The Left-Handed, Ep. 2 — The Benjamite archers who came to David (1 Chronicles 12:1-2, 16-18, KJV quotes word for word).
L = [
 ('n01', 'N', 'c01', "They could shoot with the right hand. And they could shoot with the left."),
 ('n02', 'N', 'c02', "And they were King Saul's own family. So why were they walking away from him?"),
 ('t0', 'T', 'TITLE', 2.2),
 ('n03', 'N', 'c03', "David was hiding at Ziklag, a small town in the land of the Philistines, while he yet kept himself close because of Saul the son of Kish."),
 ('n04', 'N', 'c04', "Saul wanted him dead. And Saul was from the tribe of Benjamin."),
 ('n05', 'N', 'c05', "Then men began to arrive. Mighty men, helpers of the war."),
 ('n06', 'N', 'c01', "They were armed with bows, and could use both the right hand and the left in hurling stones and shooting arrows out of a bow."),
 ('n07', 'N', 'c06', "Even of Saul's brethren of Benjamin.", {'slow': 1}),
 ('n08', 'N', 'c07', "David did not know if they had come to help him or to hand him over. So he went out to meet them."),
 ('d01', 'D', 'c07', "If ye be come peaceably unto me to help me, mine heart shall be knit unto you."),
 ('n09', 'N', 'c08', "Then the Spirit came upon Amasai, chief of the captains."),
 ('a01', 'A', 'c08', "Thine are we, David, and on thy side, thou son of Jesse: peace, peace be unto thee, and peace be to thine helpers; for thy God helpeth thee."),
 ('n10', 'N', 'c09', "Then David received them, and made them captains of the band."),
 ('n11', 'N', 'c10', "They left the king who had the crown, and stood with the man God had chosen. Before the crown was ever on his head."),
 ('n12', 'N', 'c10', "God trained both their hands. But they still had to choose which side to stand on."),
 ('n13', 'N', 'c11', "Who do you stand with, even when it costs you with your own people? Tell me in the comments. And follow The Left-Handed, a new story every week."),
]
TITLE = {"en": ("BOTH HANDS", "THE ARCHERS WHO CHOSE DAVID")}
CAND = {'D': ['en-US-AndrewMultilingualNeural', 'he-IL-AvriNeural', 'en-GB-RyanNeural'],
        'A': ['ar-JO-TaimNeural', 'ar-SA-HamedNeural', 'fa-IR-FaridNeural']}
B = "Benjamite archers in plain brown and dark wool robes with leather quivers, olive-brown skin, dark beards"
DV = "young David about 25, olive-brown skin, short dark curly beard, simple dark red cloak"
STY = (", ancient Israel around 1010 BC, epic biblical film still, dark moody cinematic lighting, mist and haze, "
       "desaturated earth tones with warm firelight, photorealistic, highly detailed, vertical composition, no text")
SHOTS = {
 'c01': "Close-up of an ancient archer drawing a wooden bow with his LEFT hand at full draw, arrow tip glinting, misty field" + STY,
 'c02': f"A line of {B} walking away from a distant royal tent camp with banners at dusk, looking back over their shoulders" + STY,
 'c03': f"{DV} sitting alone by a small fire outside a mud-brick wall at night, wary, a sword across his knees" + STY,
 'c04': "King Saul, a tall troubled Israelite king with a crown and spear, brooding inside a dark tent lit by a brazier" + STY,
 'c05': f"{B} arriving on a dusty road toward a small walled desert town at golden hour, carrying bows and slings" + STY,
 'c06': "Two Benjamite brothers in wool robes, one holding a bow and one a sling, standing before the camera, faces serious" + STY,
 'c07': f"{DV} walking out of a town gate toward a group of armed archers on the road, hand raised in caution" + STY,
 'c08': "Amasai, a bearded Israelite captain in leather armor, stepping forward with an open hand toward David, wind and dust, sunlit, long woven sleeves covering the wrists and forearms, strictly ancient clothing and gear" + STY,
 'c09': f"{DV} clasping forearms in greeting with a bearded archer captain, both men facing each other, other warriors gathering around them, firelight at dusk, long woven sleeves covering the wrists and forearms, strictly ancient clothing and gear" + STY,
 'c10': f"David and his band of warriors and archers standing together on a ridge at sunrise looking out over the land" + STY,
 'c11': "A lone archer on a hilltop at sunset lowering his bow, silhouette against an orange sky" + STY,
}
MOTION = {
 'c01': "the archer pulls the string back, the bow bends, mist drifts, slow push-in",
 'c02': "the men walk away, one turns to look back, banners ripple in the distance",
 'c03': "the fire flickers, he looks up sharply into the darkness",
 'c04': "the king turns his head slowly, brazier flames flicker, shadows move",
 'c05': "the men walk forward, dust rises from their feet, camera tracks with them",
 'c06': "they breathe and shift their grip on bow and sling, wind moves their robes",
 'c07': "David walks forward and raises his hand, the archers stop on the road",
 'c08': "the captain steps forward and extends his hand, dust and wind swirl",
 'c09': "they clasp arms, the warriors move closer, firelight flickers",
 'c10': "the sun rises, wind moves their cloaks, slow camera crane up",
 'c11': "he lowers the bow and turns his head, the sky glows, birds fly by",
}

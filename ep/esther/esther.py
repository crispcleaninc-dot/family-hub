# God Sends a Deliverer, Ep. 4 — Esther, for such a time as this (Esther 3:13; 4:1, 13-16; 5:2-3; 7:3-6, 10; 8:16, KJV word for word).
L = [
 ('n01', 'N', 'c01', "A decree went out from the king of Persia. One day was set to wipe out a whole people."),
 ('n02', 'N', 'c02', "To destroy, to kill, and to cause to perish, all Jews, both young and old, little children and women, in one day."),
 ('t0', 'T', 'TITLE', 2.2),
 ('n03', 'N', 'c03', "Mordecai rent his clothes, and put on sackcloth with ashes, and went out into the midst of the city, and cried with a loud and a bitter cry;", {'slow': 1}),
 ('n04', 'N', 'c04', "And the one person close enough to the king was a young Jewish orphan Mordecai had raised. Her name was Esther. She was the queen."),
 ('n05', 'N', 'c05', "But anyone who went in to the king uncalled could be put to death. So Mordecai sent her word."),
 ('m01', 'M', 'c05', "Think not with thyself that thou shalt escape in the king's house, more than all the Jews."),
 ('m02', 'M', 'c06', "And who knoweth whether thou art come to the kingdom for such a time as this?"),
 ('n06', 'N', 'c07', "Esther answered."),
 ('e01', 'E', 'c07', "Go, gather together all the Jews that are present in Shushan, and fast ye for me, and neither eat nor drink three days, night or day."),
 ('e02', 'E', 'c08', "And so will I go in unto the king, which is not according to the law: and if I perish, I perish."),
 ('n07', 'N', 'c09', "On the third day she stood in the inner court. And the king held out to Esther the golden sceptre that was in his hand."),
 ('k01', 'K', 'c10', "What wilt thou, queen Esther? and what is thy request? it shall be even given thee to the half of the kingdom."),
 ('e03', 'E', 'c11', "For we are sold, I and my people, to be destroyed, to be slain, and to perish."),
 ('k02', 'K', 'c11', "Who is he, and where is he, that durst presume in his heart to do so?"),
 ('e04', 'E', 'c12', "The adversary and enemy is this wicked Haman."),
 ('n08', 'N', 'c13', "So they hanged Haman on the gallows that he had prepared for Mordecai. And the Jews had light, and gladness, and joy, and honour."),
 ('n09', 'N', 'c14', "Here's the finding. God's name is never written in the book of Esther. But He was in every turn of it. He had put a deliverer in the palace before the decree was ever written."),
 ('n10', 'N', 'c15', "What position has God placed you in, for such a time as this? Tell me in the comments. And follow God Sends a Deliverer, a new story every week."),
]
TITLE = {"en": ("ESTHER", "FOR SUCH A TIME AS THIS")}
CAND = {'M': ['en-GB-RyanNeural', 'en-GB-ThomasNeural'], 'E': ['en-GB-SoniaNeural', 'en-GB-LibbyNeural'], 'K': ['en-GB-ThomasNeural', 'en-GB-RyanNeural']}
ES = ("Queen Esther, a young Jewish woman with warm brown skin and long dark hair, Persian royal robes of deep blue and gold, "
      "a simple gold crown, long woven sleeves covering the wrists and forearms, strictly ancient clothing")
MO = ("Mordecai, a Jewish man about 60 years old, gray beard, olive-brown face, plain Persian court robe, long woven sleeves "
      "covering the wrists, strictly ancient clothing")
KG = ("King Ahasuerus of Persia, bearded, tall Persian crown, rich purple and gold robes, long woven sleeves covering the wrists, "
      "strictly ancient clothing")
STY = (", Persian palace of Shushan around 480 BC, epic biblical film still, dark moody cinematic lighting, mist and haze, "
       "rich jewel tones with warm lamplight, photorealistic, highly detailed, vertical composition, no text")
SHOTS = {
 'c01': "A Persian royal courier on horseback galloping out of a great city gate at dawn holding a sealed scroll, dust behind him" + STY,
 'c02': "A sealed royal decree scroll with a wax seal lying on a stone table in a dark palace hall, lamplight" + STY,
 'c03': f"{MO} kneeling in sackcloth with ashes on his head in a crowded city street, crying out, people watching" + STY,
 'c04': f"Portrait of {ES} standing at a palace window looking out, thoughtful, soft light on her face" + STY,
 'c05': f"{MO} standing at the palace gate speaking urgently to a palace servant, guards nearby" + STY,
 'c06': f"Close-up of {MO} looking up toward the palace, determined eyes, firelight" + STY,
 'c07': f"{ES} kneeling in prayer with her maidens in a dim palace room, oil lamps, no food on the table" + STY,
 'c08': f"{ES} rising to her feet, resolved, adjusting her crown before a tall doorway" + STY,
 'c09': f"{ES} standing alone in a grand inner court of a Persian palace, the king on his throne far ahead, guards with spears" + STY,
 'c10': f"{KG} on his throne extending a golden sceptre toward the queen, a hint of a smile" + STY,
 'c11': f"{ES} at a royal banquet table speaking boldly to the king, Haman in dark robes seated beside them looking startled" + STY,
 'c12': f"{ES} pointing across the banquet table at Haman, a nervous Persian official in dark robes who shrinks back afraid" + STY,
 'c13': "Jewish families in an ancient Persian city celebrating at night with lamps, dancing and embracing, joyful" + STY,
 'c14': f"{ES} and {MO} standing together on a palace balcony overlooking the city at sunrise" + STY,
 'c15': f"Portrait of {ES} looking toward camera with quiet courage, golden light" + STY,
}
MOTION = {
 'c01': "the horse gallops forward, dust rises behind, the gate passes by",
 'c02': "lamplight flickers across the scroll, slow push-in on the seal",
 'c03': "he lifts his hands and cries out, ashes fall, people turn to look",
 'c04': "she turns her head slowly, curtains move in the breeze",
 'c05': "he leans in and speaks urgently, the servant nods",
 'c06': "he slowly lifts his eyes toward the palace, firelight flickers",
 'c07': "they bow their heads lower, lamp flames flicker",
 'c08': "she rises and lifts her chin, robe settles",
 'c09': "she takes a slow step forward, guards turn their heads",
 'c10': "he slowly extends the sceptre, light glints on the gold",
 'c11': "she speaks and the king leans forward, Haman freezes",
 'c12': "she points, Haman pulls back in fear, lamps flicker",
 'c13': "people dance and embrace, lamps sway, sparks drift",
 'c14': "the sun rises over the city, wind moves their robes",
 'c15': "wind moves her hair, she lifts her eyes to camera",
}

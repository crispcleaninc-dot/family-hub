# God Sends a Deliverer, Ep. 2 — Deborah and Barak (Judges 4-5, KJV quotes word for word).
L = [
 ('n01', 'N', 'c01', "Nine hundred chariots of iron. And Israel did not have one."),
 ('n02', 'N', 'c02', "So God sent a woman who sat under a palm tree."),
 ('t0', 'T', 'TITLE', 2.2),
 ('n03', 'N', 'c03', "Jabin king of Canaan had mightily oppressed the children of Israel twenty years. His captain was Sisera."),
 ('n04', 'N', 'c02', "And Deborah, a prophetess, the wife of Lapidoth, she judged Israel at that time. She dwelt under the palm tree between Ramah and Bethel."),
 ('n05', 'N', 'c04', "She sent and called Barak."),
 ('d01', 'D', 'c04', "Hath not the Lord God of Israel commanded, saying, Go and draw toward mount Tabor, and take with thee ten thousand men?"),
 ('b01', 'B', 'c05', "If thou wilt go with me, then I will go: but if thou wilt not go with me, then I will not go."),
 ('d02', 'D', 'c04', "I will surely go with thee."),
 ('n06', 'N', 'c06', "So ten thousand men went up with Barak to mount Tabor. And below them, Sisera gathered all his chariots."),
 ('d03', 'D', 'c07', "Up; for this is the day in which the Lord hath delivered Sisera into thine hand: is not the Lord gone out before thee?"),
 ('n07', 'N', 'c08', "And the Lord discomfited Sisera, and all his chariots, and all his host."),
 ('n08', 'N', 'c09', "The song says the stars in their courses fought against Sisera. The river of Kishon swept them away.", {'slow': 1}),
 ('n09', 'N', 'c10', "And Sisera himself, the man with nine hundred chariots, fell by the hand of a woman named Jael."),
 ('n10', 'N', 'c11', "And the land had rest forty years."),
 ('n11', 'N', 'c02', "Chariots of iron could not stand against a God who could move the rain and the river. And He chose to deliver Israel through two women."),
 ('n12', 'N', 'c12', "Who has God used in your life that nobody expected? Tell me in the comments. And follow God Sends a Deliverer, a new story every week."),
]
TITLE = {"en": ("DEBORAH", "UNDER THE PALM TREE")}
CAND = {'D': ['en-US-AvaMultilingualNeural', 'he-IL-HilaNeural', 'en-GB-SoniaNeural'],
        'B': ['he-IL-AvriNeural', 'ar-JO-TaimNeural', 'en-US-AndrewMultilingualNeural']}
DB = "Deborah, a dignified Israelite woman about 45, deep brown skin, dark hair under a cream linen head covering, earth-colored robe"
BK = "Barak, a tall Israelite commander about 35, olive-brown skin, dark beard, bronze helmet and leather armor"
STY = (", ancient Israel around 1200 BC, epic biblical film still, dark moody cinematic lighting, mist and haze, "
       "desaturated earth tones with warm light, photorealistic, highly detailed, vertical composition, no text")
SHOTS = {
 'c01': "A massive line of iron war chariots with horses across a plain at dawn, Canaanite soldiers, dust and mist" + STY,
 'c02': f"{DB} sitting under a tall palm tree on a hill, people waiting to be heard, golden afternoon light" + STY,
 'c03': "Sisera, a fierce Canaanite captain with braided black beard in iron scale armor, standing in a war chariot" + STY,
 'c04': f"{DB} standing and speaking with authority to {BK} under the palm tree, pointing toward a distant mountain" + STY,
 'c05': f"Close-up of {BK}, hesitant uneasy eyes, wind in his cloak" + STY,
 'c06': "Ten thousand Israelite men gathered on the slopes of a rounded mountain, Mount Tabor, at dawn, mist in the valley below" + STY,
 'c07': f"{DB} on a mountainside with arm raised toward the valley, {BK} beside her drawing his sword, army behind them, long woven sleeves covering the wrists and forearms, strictly ancient clothing and gear" + STY,
 'c08': "Israelite army charging down a mountain toward iron chariots on a muddy plain under a dark stormy sky, long woven sleeves covering the wrists and forearms, strictly ancient clothing and gear" + STY,
 'c09': "Heavy rain and a flooding river sweeping away overturned chariots in the mud, lightning in the night sky" + STY,
 'c10': "A woman in a dark robe standing in the doorway of a goat-hair tent at dusk, calm and resolute, Jael, rain clearing" + STY,
 'c11': "Peaceful Israelite valley after the storm at sunrise, green fields, families walking, a river shining" + STY,
 'c12': f"{DB} looking up at the stars at night beneath the palm tree, peaceful, a small lamp beside her" + STY,
}
MOTION = {
 'c01': "the chariots roll forward, horses toss their heads, dust rises, slow push-in",
 'c02': "palm leaves sway, she listens and nods, people shift as they wait",
 'c03': "he grips the chariot rail and turns his head, banners whip in the wind",
 'c04': "she raises her arm and points, Barak turns to look, palm leaves move",
 'c05': "he swallows and looks down, wind moves his cloak",
 'c06': "the men move on the slopes, mist drifts in the valley, slow crane up",
 'c07': "she lifts her arm higher, Barak raises his sword, the army stirs",
 'c08': "the army runs downhill, rain begins, lightning flashes, camera tracks",
 'c09': "the water surges and rolls chariots over, rain pours, lightning flashes",
 'c10': "wind moves the tent flap, she lifts her chin, clouds drift away",
 'c11': "the sun rises, the river glints, people walk, slow camera crane up",
 'c12': "the lamp flickers, stars twinkle, she smiles slightly, palm leaves sway",
}

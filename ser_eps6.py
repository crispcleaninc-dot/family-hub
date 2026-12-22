"""Week 6 (Cover to Cover Days 64-70, Jan 24 - Jan 30): Auntie Bisi vs. the Devil 36-42, The Broken Hedge season 6 (Tobi: The Man Who Broke the Hedge).
Readings follow the Cover to Cover 365-day plan: Deut 17-20, 21-24, 25-27, 28-29, 30-32, 33-34 + Joshua 1, Joshua 2-6.
Week 6 upgrades: one reference picture per character (CHARS -> ep/refs), one character per comedy shot, armor/angel moments, more motion."""
import sys
sys.path.insert(0, '/home/claude/war')
from ser_eps import ep, BISI, DEVIL, VBIB, DRAMA, VUNSEEN, EMEKA, ADA, MAMA, CHIDI, VOICES
from ser_eps2 import TOBI
from ser_eps3 import NUM, NFR, NES, COM, B, D
import ser_eps4, ser_eps5  # extends the number lists and registers weeks 4-5
from ser_eps4 import AMAKA
if len(NUM) < 42:
    NUM.extend(['thirty-six', 'thirty-seven', 'thirty-eight', 'thirty-nine', 'forty', 'forty-one', 'forty-two'])
    NFR.extend(['trente-six', 'trente-sept', 'trente-huit', 'trente-neuf', 'quarante', 'quarante et un', 'quarante-deux'])
    NES.extend(['treinta y seis', 'treinta y siete', 'treinta y ocho', 'treinta y nueve', 'cuarenta', 'cuarenta y uno', 'cuarenta y dos'])

TOBI2 = "a thin worn-out Nigerian young man about twenty-four with faded bleached tips in his hair, wearing a plain gray t-shirt, no jewelry"
FOLAKE = "a proud Nigerian woman in her fifties with a short gray afro, wearing a purple lace blouse and gold earrings"
CHAINS = "a dark shadowy figure made of black smoke with faint ember eyes, holding heavy black iron chains"
ANGEL = "a towering warrior angel in full gleaming white and gold armor with great white wings and a sword of light, face calm and stern"
DEVILC = "the devil as a silver-tongued gentleman, an older man with a lean face and silver swept-back hair, long black horns curving back, gold eyes with slit pupils, a burgundy velvet suit, holding a black cane with a serpent-head handle"
CHARS = {'devilc': [DEVILC], 'bisi': [BISI], 'devil': [DEVIL], 'mama': [MAMA], 'emeka': [EMEKA], 'ada': [ADA], 'chidi': [CHIDI], 'amaka': [AMAKA],
         'tobi': [TOBI, TOBI2], 'folake': [FOLAKE], 'angel': [ANGEL]}
VOICES['en']['F'] = ('en-ZA-LeahNeural', '-6%', '-2Hz'); VOICES['fr']['F'] = ('fr-FR-VivienneMultilingualNeural', '-6%', '-2Hz'); VOICES['es']['F'] = ('es-ES-ElviraNeural', '-6%', '-2Hz')
MOTION = {}  # shot -> motion prompt (default chosen by mk_ser)

# ------------------------------------------------------------------ AUNTIE BISI vs. THE DEVIL 36-42
MKT = "in a busy open-air market on a sunny day"
COM(36, ('The Palm Reader', 'Le diseur de bonne aventure', 'El adivino'), [
 ('d1', 'c36_a', 'D', ("Auntie! Let me read your palm. Ah... I see a tall handsome man. I see money. I see a new car. Twenty dollars, please.",
                      "Tantie ! Laisse-moi lire ta main. Ah... Je vois un grand bel homme. Je vois de l'argent. Je vois une voiture neuve. Vingt dollars, s'il te plaît.",
                      "¡Tía! Déjame leerte la mano. Ah... Veo un hombre alto y guapo. Veo dinero. Veo un carro nuevo. Veinte dólares, por favor.")),
 ('b1', 'c36_b', 'B', ("You want to read my palm? Let me read you something first. Deuteronomy eighteen.",
                      "Tu veux lire ma main ? Laisse-moi d'abord te lire quelque chose. Deutéronome dix-huit.",
                      "¿Quieres leerme la mano? Déjame leerte algo primero. Deuteronomio dieciocho.")),
 ('v1', 'c36_c', 'N', 'V:Deuteronomy 18:10-11'),
 ('b2', 'c36_d', 'B', ("Now give me your hand. Ah. I see... fire. A lake. A very, very long stay.",
                      "Maintenant donne-moi ta main. Ah. Je vois... du feu. Un lac. Un très, très long séjour.",
                      "Ahora dame tu mano. Ah. Veo... fuego. Un lago. Una estancia muy, muy larga.")),
 ('d2', 'c36_e', 'D', ("Refund! I want a refund!", "Remboursement ! Je veux être remboursé !", "¡Reembolso! ¡Quiero mi reembolso!")),
], ('Deuteronomy seventeen to twenty', 'Deutéronome dix-sept à vingt', 'Deuteronomio diecisiete al veinte'), {
 'c36_a': D("sitting at a small fortune-teller's table with a beaded curtain behind him, holding out his open hand and grinning slyly, a crystal ball on the table", MKT),
 'c36_b': B("holding up her open palm like a stop sign, eyebrows raised, her other hand on her hip", MKT),
 'c36_c': "Moses standing before the assembly of Israel pointing sternly at a group of robed diviners with smoking incense bowls, warning them" + VBIB,
 'c36_d': B("squinting dramatically through her reading glasses at an open palm she holds up close, pretending to read it, theatrical face", MKT),
 'c36_e': D("knocking over his crystal ball and fleeing through a beaded curtain in panic, arms flailing", MKT),
})

CH_ = "in a church sanctuary on a weekday afternoon"
COM(37, ('Pay the Vow', 'Paie ton vœu', 'Paga tu voto'), [
 ('d1', 'c37_a', 'D', ("Psst. Auntie. You promised the pastor five hundred dollars for the new roof. That was October. He has forgotten. Buy yourself shoes.",
                      "Psst. Tantie. Tu as promis cinq cents dollars au pasteur pour le nouveau toit. C'était en octobre. Il a oublié. Achète-toi des chaussures.",
                      "Psst. Tía. Le prometiste al pastor quinientos dólares para el techo nuevo. Eso fue en octubre. Ya se le olvidó. Cómprate unos zapatos.")),
 ('b1', 'c37_b', 'B', ("Pastor may forget. Heaven has a very good memory.", "Le pasteur peut oublier. Le ciel a une très bonne mémoire.", "El pastor puede olvidar. El cielo tiene muy buena memoria.")),
 ('v1', 'c37_c', 'N', 'V:Deuteronomy 23:21'),
 ('b2', 'c37_d', 'B', ("Five hundred for the roof. And the shoe money too. God loves a cheerful giver.",
                      "Cinq cents pour le toit. Et l'argent des chaussures aussi. Dieu aime celui qui donne joyeusement.",
                      "Quinientos para el techo. Y el dinero de los zapatos también. Dios ama al dador alegre.")),
 ('d2', 'c37_e', 'D', ("You're not even sad! Why are you smiling?", "Tu n'es même pas triste ! Pourquoi tu souris ?", "¡Ni siquiera estás triste! ¿Por qué sonríes?")),
 ('b3', 'c37_f', 'B', ("Because I'm cheerful. Bye-bye.", "Parce que je donne joyeusement. Au revoir.", "Porque soy alegre. Adiós.")),
], ('Deuteronomy twenty-one to twenty-four', 'Deutéronome vingt et un à vingt-quatre', 'Deuteronomio veintiuno al veinticuatro'), {
 'c37_a': D("whispering slyly from behind a wooden church pew, holding up a pair of shiny new women's high heels", CH_),
 'c37_b': B("sitting in a church pew holding a fat envelope to her chest, eyes rolled up toward heaven", CH_),
 'c37_c': "an Israelite man leading a young lamb to a priest in white linen at the tabernacle to pay his vow, the priest receiving it" + VBIB,
 'c37_d': B("dropping a fat envelope into a wooden offering box with a huge smile, doing a little dance", CH_),
 'c37_e': D("tearing at his slicked-back hair in frustration as the high heels fall from his arms", CH_),
 'c37_f': B("waving bye-bye with her fingers over her shoulder as she walks down the church aisle, grinning", CH_),
})

COM(38, ('Two Weights', 'Deux poids', 'Dos pesas'), [
 ('d1', 'c38_a', 'D', ("Fresh tomatoes, Auntie! One kilo, very cheap. See? The scale doesn't lie.",
                      "Tomates fraîches, Tantie ! Un kilo, pas cher du tout. Tu vois ? La balance ne ment pas.",
                      "¡Tomates frescos, Tía! Un kilo, bien barato. ¿Ves? La báscula no miente.")),
 ('b1', 'c38_b', 'B', ("Mm. Your scale is very confident. Let me introduce it to my scale.",
                      "Mm. Ta balance est très sûre d'elle. Laisse-moi lui présenter ma balance.",
                      "Mm. Tu báscula está muy segura de sí misma. Déjame presentarle a mi báscula.")),
 ('d2', 'c38_c', 'D', ("You brought your own scale... to the market?", "Tu as apporté ta propre balance... au marché ?", "¿Trajiste tu propia báscula... al mercado?")),
 ('b2', 'c38_b', 'B', ("Since nineteen eighty-five. And Moses agrees with me.", "Depuis mille neuf cent quatre-vingt-cinq. Et Moïse est d'accord avec moi.",
                      "Desde mil novecientos ochenta y cinco. Y Moisés está de acuerdo conmigo.")),
 ('v1', 'c38_d', 'N', 'V:Deuteronomy 25:13'),
 ('b3', 'c38_e', 'B', ("Your one kilo is six hundred grams. Your scale has a magnet under it. And your tomatoes... are painted.",
                      "Ton kilo fait six cents grammes. Ta balance a un aimant en dessous. Et tes tomates... sont peintes.",
                      "Tu kilo pesa seiscientos gramos. Tu báscula tiene un imán abajo. Y tus tomates... están pintados.")),
 ('d3', 'c38_f', 'D', ("The paint was organic.", "La peinture était bio.", "La pintura era orgánica.")),
], ('Deuteronomy twenty-five to twenty-seven', 'Deutéronome vingt-cinq à vingt-sept', 'Deuteronomio veinticinco al veintisiete'), {
 'c38_a': D("standing behind a market stall piled high with very red tomatoes, pointing proudly at a rusty hanging scale", MKT),
 'c38_b': B("pulling a small brass kitchen scale out of her big handbag with a triumphant face", MKT),
 'c38_c': D("staring in disbelief with his mouth wide open behind a tomato stall", MKT),
 'c38_d': "an honest Israelite merchant weighing grain on a balance scale with stone weights in an ancient marketplace while a woman watches" + VBIB,
 'c38_e': B("holding up a tomato with a smear of red paint on her thumb, one eyebrow raised", MKT),
 'c38_f': D("sheepishly hiding a can of red paint and a brush behind his back, fake innocent smile", MKT),
})

HALL = "in a church fellowship hall with rows of folding chairs"
COM(39, ('The Head, Not the Tail', 'La tête, pas la queue', 'Cabeza, no cola'), [
 ('d1', 'c39_a', 'D', ("Auntie, the women's fellowship is choosing a new leader today. Sit at the back. You are always at the back. Some people are born to be tail.",
                      "Tantie, la fraternité des femmes choisit une nouvelle responsable aujourd'hui. Assieds-toi au fond. Tu es toujours au fond. Certaines personnes sont nées pour être la queue.",
                      "Tía, la sociedad de damas va a escoger una nueva líder hoy. Siéntate atrás. Siempre estás atrás. Hay gente que nace para ser cola.")),
 ('b1', 'c39_b', 'B', ("Tail? You want to talk to me about tail?", "La queue ? Tu veux me parler de queue, toi ?", "¿Cola? ¿Tú me quieres hablar a mí de cola?")),
 ('v1', 'c39_c', 'N', 'V:Deuteronomy 28:13'),
 ('b2', 'c39_d', 'B', ("Head. Not tail. I'm sitting in front. And you, my friend... you are the only one in this room with a tail.",
                      "La tête. Pas la queue. Je m'assois devant. Et toi, mon ami... tu es le seul dans cette salle à avoir une queue.",
                      "Cabeza. No cola. Me siento adelante. Y tú, amigo mío... eres el único en este salón que tiene cola.")),
 ('d2', 'c39_e', 'D', ("It's decorative.", "Elle est décorative.", "Es decorativa.")),
], ('Deuteronomy twenty-eight and twenty-nine', 'Deutéronome vingt-huit et vingt-neuf', 'Deuteronomio veintiocho y veintinueve'), {
 'c39_a': D("standing at the back of the hall gesturing smoothly toward an empty back row of folding chairs", HALL),
 'c39_b': B("stopping mid-step and turning slowly with a deeply offended look, handbag on her arm", HALL),
 'c39_c': "the tribes of Israel standing in great ranks on a mountainside, Moses at the head lifting his staff, sunlight breaking through the clouds" + VBIB,
 'c39_d': B("sitting proudly in the front row pointing back over her shoulder with a smug smile", HALL),
 'c39_e': D("looking down in embarrassment at his own thin pointed red tail, holding it in both hands", HALL),
})

KIT = "in a small home kitchen at night"
COM(40, ('Very Nigh', 'Tout près', 'Muy cerca'), [
 ('d1', 'c40_a', 'D', ("Looking for something, Auntie? Your Bible? Hmm. Maybe it's in the freezer. Behind the fish. The Word is very far away now.",
                      "Tu cherches quelque chose, Tantie ? Ta Bible ? Hmm. Peut-être dans le congélateur. Derrière le poisson. La Parole est très loin maintenant.",
                      "¿Buscas algo, Tía? ¿Tu Biblia? Mmm. A lo mejor está en el congelador. Detrás del pescado. La Palabra está muy lejos ahora.")),
 ('b1', 'c40_b', 'B', ("You hid my Bible behind the fish? My friend, you hid the book. You cannot hide the Word.",
                      "Tu as caché ma Bible derrière le poisson ? Mon ami, tu as caché le livre. Tu ne peux pas cacher la Parole.",
                      "¿Escondiste mi Biblia detrás del pescado? Amigo mío, escondiste el libro. No puedes esconder la Palabra.")),
 ('v1', 'c40_c', 'N', 'V:Deuteronomy 30:14'),
 ('b2', 'c40_d', 'B', ("Psalm twenty-three. John three sixteen. Romans eight twenty-eight. Shall I continue? I have all night.",
                      "Psaume vingt-trois. Jean trois, seize. Romains huit, vingt-huit. Je continue ? J'ai toute la nuit.",
                      "Salmo veintitrés. Juan tres dieciséis. Romanos ocho veintiocho. ¿Sigo? Tengo toda la noche.")),
 ('d2', 'c40_e', 'D', ("Please. Take the Bible. It's frozen anyway.", "S'il te plaît. Reprends la Bible. De toute façon, elle est gelée.", "Por favor. Llévate la Biblia. De todos modos está congelada.")),
], ('Deuteronomy thirty to thirty-two', 'Deutéronome trente à trente-deux', 'Deuteronomio treinta al treinta y dos'), {
 'c40_a': D("leaning against an open chest freezer full of frozen fish, smirking, cold mist swirling around him", KIT),
 'c40_b': B("tapping her temple and then her chest with one finger, calm and confident, standing by an open freezer", KIT),
 'c40_c': "an aged Moses gently touching a young Israelite boy's chest over his heart as the boy recites, the family gathered in a tent at evening, lamplight" + VBIB,
 'c40_d': B("reciting with her eyes closed and one hand raised, counting off verses on her fingers", KIT),
 'c40_e': D("holding out a book covered in white frost with both hands, shivering and defeated, icicles on his horns", KIT),
})

PARK = "on a park path during a church charity walk on a cold sunny morning"
COM(41, ('His Eye Was Not Dim', "Son œil n'était pas affaibli", 'Sus ojos nunca se oscurecieron'), [
 ('d1', 'c41_a', 'D', ("Auntie. A five kilometer church walk? At your age? Sit down. Take this cane. Your knees have retired.",
                      "Tantie. Une marche de cinq kilomètres avec l'église ? À ton âge ? Assieds-toi. Prends cette canne. Tes genoux sont à la retraite.",
                      "Tía. ¿Una caminata de cinco kilómetros con la iglesia? ¿A tu edad? Siéntate. Toma este bastón. Tus rodillas ya se jubilaron.")),
 ('b1', 'c41_b', 'B', ("Moses was one hundred and twenty. Listen to what God says about his knees.",
                      "Moïse avait cent vingt ans. Écoute ce que Dieu dit de ses genoux.", "Moisés tenía ciento veinte años. Escucha lo que Dios dice de sus rodillas.")),
 ('v1', 'c41_c', 'N', 'V:Deuteronomy 34:7'),
 ('b2', 'c41_b', 'B', ("I'm only sixty-five. I'm a baby. Tie your shoes.", "Je n'ai que soixante-cinq ans. Je suis un bébé. Attache tes lacets.", "Solo tengo sesenta y cinco. Soy una bebé. Amárrate los zapatos.")),
 ('d2', 'c41_d', 'D', ("Auntie, slow down! I have a cramp! In my tail!", "Tantie, ralentis ! J'ai une crampe ! Dans la queue !", "¡Tía, más despacio! ¡Tengo un calambre! ¡En la cola!")),
 ('b3', 'c41_e', 'B', ("Keep up. Joshua is waiting.", "Suis le rythme. Josué attend.", "Apúrate. Josué está esperando.")),
], ('Deuteronomy thirty-three and thirty-four, and Joshua one', 'Deutéronome trente-trois et trente-quatre, et Josué un', 'Deuteronomio treinta y tres y treinta y cuatro, y Josué uno'), {
 'c41_a': D("holding out a wooden walking cane and a cushion with exaggerated fake concern", PARK),
 'c41_b': B("doing warm-up stretches in her ankara dress and white sneakers, determined smile", PARK),
 'c41_c': "an aged Moses with flowing white hair and bright clear eyes standing strong on top of Mount Nebo looking out over the promised land" + VBIB,
 'c41_d': D("bent over with his hands on his knees gasping for breath and sweating, clutching his tail", PARK),
 'c41_e': B("power-walking toward the camera with her arms pumping and a huge grin, church walkers far behind her", PARK),
})

LOT = "outside a church on a sunny Sunday morning"
COM(42, ('The Wall Fell Down Flat', 'La muraille tomba', 'El muro cayó'), [
 ('d1', 'c42_a', 'D', ("Sorry, Auntie. New wall. Private property. No church parking today. Go home.",
                      "Désolé, Tantie. Nouveau mur. Propriété privée. Pas de parking à l'église aujourd'hui. Rentre chez toi.",
                      "Lo siento, Tía. Muro nuevo. Propiedad privada. Hoy no hay estacionamiento en la iglesia. Vete a tu casa.")),
 ('b1', 'c42_b', 'B', ("A wall. Okay. Ladies? You know what to do.", "Un mur. D'accord. Mesdames ? Vous savez ce qu'il faut faire.", "Un muro. Está bien. ¿Señoras? Ya saben qué hacer.")),
 ('b2', 'c42_c', 'B', ("Once around. Twice. Three times... Seven times! Choir! Now!", "Un tour. Deux. Trois... Sept tours ! La chorale ! Maintenant !",
                      "Una vuelta. Dos. Tres... ¡Siete vueltas! ¡Coro! ¡Ahora!")),
 ('d2', 'c42_d', 'D', ("Why are you walking in circles? Stop! You're making me dizzy!", "Pourquoi vous tournez en rond ? Arrêtez ! Vous me donnez le tournis !",
                      "¿Por qué caminan en círculos? ¡Ya! ¡Me están mareando!")),
 ('v1', 'c42_e', 'N', 'V:Joshua 6:20'),
 ('b3', 'c42_f', 'B', ("Wall is down. Parking is open. And somebody is lying under the bricks.", "Le mur est tombé. Le parking est ouvert. Et quelqu'un est couché sous les briques.",
                      "El muro se cayó. El estacionamiento está abierto. Y alguien está tirado debajo de los ladrillos.")),
], ('Joshua two to six', 'Josué deux à six', 'Josué dos al seis'), {
 'c42_a': D("standing smugly with his arms crossed in front of a brand new cinder block wall blocking a church parking lot", LOT),
 'c42_b': B("turning to a group of church women in colorful dresses behind her, raising one finger with a knowing smile", LOT),
 'c42_c': B("marching in a circle at the head of a line of church women holding tambourines, singing loudly", LOT),
 'c42_d': D("spinning dizzily with crossed eyes, his tail drooping, hands on his head", LOT),
 'c42_e': "the walls of ancient Jericho collapsing in great clouds of dust as priests blow rams' horn trumpets and the people of Israel shout" + VBIB,
 'c42_f': B("stepping over a pile of broken cinder blocks with her handbag held high, smiling, a thin pointed red tail sticking out from under the rubble", LOT),
})
MOTION.update({'c42_c': 'the women march and sing, tambourines shake, the camera circles with them', 'c42_d': 'he spins dizzily and wobbles, comedic motion',
               'c42_e': 'the great walls crumble and fall in billowing dust, people surge forward shouting', 'c36_e': 'he knocks the crystal ball over and dives through the beaded curtain, beads swinging',
               'c41_e': 'she power-walks briskly toward the camera, arms pumping, the camera tracks backward'})

# ------------------------------------------------------------------ THE BROKEN HEDGE season 6
HT6 = {36: ('The Man Who Broke the Hedge', 'Celui qui a brisé la haie', 'El que rompió el vallado'),
       37: ('He Shall Dwell with Thee', 'Il demeurera avec toi', 'Morará contigo'),
       38: ('The Lord Heard Our Voice', "L'Éternel entendit notre cri", 'Jehová oyó nuestra voz'),
       39: ('The Things Which Are Revealed', 'Les choses révélées', 'Las cosas reveladas'),
       40: ('He Will Turn Thy Captivity', 'Il rétablira tes captifs', 'Volverá tus cautivos'),
       41: ('I Will Not Fail Thee', 'Je ne te laisserai point', 'No te dejaré'),
       42: ('The Scarlet Line', 'Le cordon écarlate', 'El cordón de grana')}
def TH(n):
    t = HT6[n]; k = n - 35
    return ('n0', None, 'N', (f"The Broken Hedge. Season six. Episode {NUM[k-1]}. {t[0]}.", f"La haie brisée. Saison six. Épisode {NFR[k-1]}. {t[1]}.",
                              f"El vallado roto. Temporada seis. Episodio {NES[k-1]}. {t[2]}."))
def CH(n):
    if n == 42:
        return ('n9', None, 'N', ("The Broken Hedge will return. Comment Received if you are crying out for mercy for someone who hurt you. And read along every day, free, on Community Covenant.",
                                  "La haie brisée reviendra. Commente Reçu si tu cries miséricorde pour quelqu'un qui t'a fait du mal. Et lis avec nous chaque jour, gratuitement, sur Community Covenant.",
                                  "El vallado roto volverá. Comenta Recibido si clamas por misericordia por alguien que te hizo daño. Y lee con nosotros cada día, gratis, en Community Covenant."))
    t = HT6[n + 1]
    return ('n9', None, 'N', (f"Tomorrow, on The Broken Hedge: {t[0]}. Comment Received if you are crying out for mercy over your family. And read along every day, free, on Community Covenant.",
                              f"Demain, dans La haie brisée : {t[1]}. Commente Reçu si tu cries miséricorde pour ta famille. Et lis avec nous chaque jour, gratuitement, sur Community Covenant.",
                              f"Mañana, en El vallado roto: {t[2]}. Comenta Recibido si clamas por misericordia por tu familia. Y lee con nosotros cada día, gratis, en Community Covenant."))
def HED(n, rows, shots):
    ep(f'hed{n}', 'hed', n, HT6[n], [TH(n), *rows, CH(n)], shots)

HED(36, [
 ('n1', 'h36_a', 'N', ("Three years ago, a friend named Tobi broke the hedge around Chidi's life. Easy money. Laptops. Lies to lonely women overseas. Chidi got out. Tobi didn't.",
                      "Il y a trois ans, un ami nommé Tobi a brisé la haie autour de la vie de Chidi. L'argent facile. Les ordinateurs. Des mensonges à des femmes seules à l'étranger. Chidi s'en est sorti. Pas Tobi.",
                      "Hace tres años, un amigo llamado Tobi rompió el vallado alrededor de la vida de Chidi. Dinero fácil. Computadoras. Mentiras a mujeres solas en el extranjero. Chidi salió. Tobi no.")),
 ('n2', 'h36_b', 'N', ("On a Sunday night in Abuja, someone knocked on Chidi's door. Tobi. Thin. No chain. No car. A cut over his eye. He said, They're looking for me. I didn't know where else to go.",
                      "Un dimanche soir à Abuja, quelqu'un a frappé à la porte de Chidi. Tobi. Maigre. Pas de chaîne. Pas de voiture. Une coupure au-dessus de l'œil. Il a dit : Ils me cherchent. Je ne savais pas où aller.",
                      "Un domingo en la noche en Abuja, alguien tocó a la puerta de Chidi. Tobi. Flaco. Sin cadena. Sin carro. Con una cortada sobre el ojo. Dijo: Me están buscando. No sabía a dónde más ir.")),
 ('n3', 'h36_c', 'N', ("The boss he worked for said Tobi owed him four million naira. And the boss's boys had his address.",
                      "Le patron pour qui il travaillait disait que Tobi lui devait quatre millions de nairas. Et les hommes du patron avaient son adresse.",
                      "El jefe para el que trabajaba decía que Tobi le debía cuatro millones de nairas. Y los muchachos del jefe tenían su dirección.")),
 ('n4', 'h36_d', 'N', ("Chidi stood in the doorway and felt every old fear come back. If he let Tobi in, would the old life walk in with him?",
                      "Chidi est resté dans l'embrasure de la porte et a senti toutes ses vieilles peurs revenir. S'il laissait entrer Tobi, l'ancienne vie entrerait-elle avec lui ?",
                      "Chidi se quedó en la puerta y sintió que todos sus viejos miedos volvían. Si dejaba entrar a Tobi, ¿entraría con él la vida de antes?")),
 ('n5', 'h36_e', 'N', ("In tonight's Cover to Cover, before Israel went into battle, God reminded them who had already brought them out.",
                      "Dans le Cover to Cover de ce soir, avant qu'Israël parte au combat, Dieu leur a rappelé qui les avait déjà fait sortir.",
                      "En el Cover to Cover de esta noche, antes de que Israel saliera a la batalla, Dios les recordó quién ya los había sacado.")),
 ('v1', 'h36_e', 'N', 'V:Deuteronomy 20:1'),
 ('n6', 'h36_f', 'N', ("Chidi remembered his own Egypt. And who brought him out. He opened the door wider.",
                      "Chidi s'est souvenu de sa propre Égypte. Et de Celui qui l'en avait fait sortir. Il a ouvert la porte plus grand.",
                      "Chidi recordó su propio Egipto. Y quién lo sacó de ahí. Abrió más la puerta.")),
 ('c1', 'h36_f', 'C', ("Come in, Tobi. Eat first. We'll talk after.", "Entre, Tobi. Mange d'abord. On parlera après.", "Pasa, Tobi. Come primero. Después hablamos.")),
 ('n7', 'h36_g', 'N', ("In the unseen, something with chains had followed Tobi up the stairs. It stopped at the doorway. And it looked at Chidi like it remembered him.",
                      "Dans l'invisible, quelque chose avec des chaînes avait suivi Tobi dans l'escalier. Il s'est arrêté à la porte. Et il a regardé Chidi comme s'il se souvenait de lui.",
                      "En lo invisible, algo con cadenas había seguido a Tobi por las escaleras. Se detuvo en la puerta. Y miró a Chidi como si lo recordara.")),
], {
 'h36_a': f"{TOBI} leaning against a shiny car outside a university hostel at night, smirking, laptop under his arm" + DRAMA,
 'h36_b': f"{TOBI2} with a small cut over one eye standing at an apartment door at night, scared, hallway light" + DRAMA.replace('Lagos', 'Abuja'),
 'h36_c': f"{TOBI2} sitting on a couch with his head down in a small apartment at night, a plate of food untouched beside him" + DRAMA.replace('Lagos', 'Abuja'),
 'h36_d': f"{CHIDI} standing in an apartment doorway at night with his hand on the door, torn, hallway light on his face" + DRAMA.replace('Lagos', 'Abuja'),
 'h36_e': "Israelite soldiers with spears and shields facing an enemy army of horses and chariots across a plain, a priest raising his hands before them" + VBIB,
 'h36_f': f"{CHIDI} opening an apartment door wide with a welcoming outstretched arm, warm light pouring out" + DRAMA.replace('Lagos', 'Abuja'),
 'h36_g': f"{CHAINS} standing at the top of a dark apartment stairwell, stopped short at an open doorway full of warm light" + VUNSEEN,
})

HED(37, [
 ('n1', 'h37_a', 'N', ("Previously, Tobi showed up at Chidi's door, running from a scam boss. And Chidi let him in.",
                      "Précédemment, Tobi est arrivé à la porte de Chidi, en fuite devant un patron d'arnaques. Et Chidi l'a laissé entrer.",
                      "Anteriormente, Tobi llegó a la puerta de Chidi, huyendo de un jefe de estafas. Y Chidi lo dejó entrar.")),
 ('n2', 'h37_b', 'N', ("Amaka didn't sleep that night. In the morning she said, Chidi, I love your heart. But he brought this into your life once. What if they follow him here?",
                      "Amaka n'a pas dormi cette nuit-là. Le matin, elle a dit : Chidi, j'aime ton cœur. Mais il a déjà fait entrer ça dans ta vie une fois. Et s'ils le suivent jusqu'ici ?",
                      "Amaka no durmió esa noche. En la mañana dijo: Chidi, amo tu corazón. Pero él ya metió esto en tu vida una vez. ¿Y si lo siguen hasta aquí?")),
 ('n3', 'h37_c', 'N', ("So Chidi called the one man he knew who had stood in a gap like this. His father.",
                      "Alors Chidi a appelé le seul homme qu'il connaissait qui s'était tenu dans une brèche comme celle-ci. Son père.",
                      "Así que Chidi llamó al único hombre que conocía que se había parado en una brecha así. Su padre.")),
 ('n4', 'h37_d', 'N', ("Emeka drove up the same day. He listened to everything. Then he said, There is a room in the boys' quarters behind my house in Lagos. Nobody will look for him behind a deacon's house.",
                      "Emeka est venu le jour même. Il a tout écouté. Puis il a dit : Il y a une chambre dans la dépendance derrière ma maison à Lagos. Personne ne le cherchera derrière la maison d'un diacre.",
                      "Emeka llegó en carro ese mismo día. Escuchó todo. Luego dijo: Hay un cuarto en la casita de atrás de mi casa en Lagos. Nadie lo va a buscar detrás de la casa de un diácono.")),
 ('n5', 'h37_e', 'N', ("In tonight's Cover to Cover, God gave Israel a law that surprised them. A runaway who comes to you for refuge, you don't hand him back.",
                      "Dans le Cover to Cover de ce soir, Dieu a donné à Israël une loi qui les a surpris. Un fugitif qui vient chez toi pour trouver refuge, tu ne le livres pas.",
                      "En el Cover to Cover de esta noche, Dios le dio a Israel una ley que los sorprendió. Al que huye y llega a ti buscando refugio, no lo entregas.")),
 ('v1', 'h37_e', 'N', 'V:Deuteronomy 23:15-16'),
 ('n6', 'h37_f', 'N', ("Ada made up the bed in the boys' quarters with clean sheets. Tobi sat on the edge of it and said, Why are you people doing this? Ada said, Because somebody did it for our son.",
                      "Ada a fait le lit de la dépendance avec des draps propres. Tobi s'est assis au bord et a dit : Pourquoi vous faites ça ? Ada a dit : Parce que quelqu'un l'a fait pour notre fils.",
                      "Ada tendió la cama de la casita con sábanas limpias. Tobi se sentó en la orilla y dijo: ¿Por qué hacen esto? Ada dijo: Porque alguien lo hizo por nuestro hijo.")),
 ('n7', 'h37_g', 'N', ("In the unseen, the chains on Tobi's wrists were still there. But for the first time in three years, he slept through the night.",
                      "Dans l'invisible, les chaînes étaient encore aux poignets de Tobi. Mais pour la première fois en trois ans, il a dormi toute la nuit.",
                      "En lo invisible, las cadenas seguían en las muñecas de Tobi. Pero por primera vez en tres años, durmió toda la noche.")),
], {
 'h37_a': f"{TOBI2} standing in an apartment doorway at night, scared, looking back over his shoulder" + DRAMA.replace('Lagos', 'Abuja'),
 'h37_b': f"{AMAKA} sitting at a small kitchen table in the morning with a cup of tea, speaking seriously" + DRAMA.replace('Lagos', 'Abuja'),
 'h37_c': f"{CHIDI} on the phone on a small apartment balcony in the morning, worried, city behind him" + DRAMA.replace('Lagos', 'Abuja'),
 'h37_d': f"{EMEKA} sitting across a table from {TOBI2}, listening intently, hands folded, parlor" + DRAMA,
 'h37_e': "a weary runaway servant in torn clothes being welcomed into an Israelite family's tent by a kind father, the master's men searching far off in the distance" + VBIB,
 'h37_f': f"{ADA} spreading clean white sheets on a small bed in a simple back room while {TOBI2} watches from a chair" + DRAMA,
 'h37_g': f"{TOBI2} sleeping peacefully on a small bed, faint black chains around his wrists fading in soft golden light" + VUNSEEN,
})

HED(38, [
 ('n1', 'h38_a', 'N', ("Previously, Emeka and Ada hid Tobi in the room behind their house.",
                      "Précédemment, Emeka et Ada ont caché Tobi dans la chambre derrière leur maison.",
                      "Anteriormente, Emeka y Ada escondieron a Tobi en el cuarto de atrás de su casa.")),
 ('n2', 'h38_b', 'N', ("On the third night, Mama Nkechi came over with pepper soup. She sat across from Tobi and looked at him for a long time. Then she said, Who have you hurt, my son?",
                      "La troisième nuit, Maman Nkechi est venue avec de la soupe au poivre. Elle s'est assise en face de Tobi et l'a regardé longtemps. Puis elle a dit : Qui as-tu blessé, mon fils ?",
                      "La tercera noche, Mamá Nkechi llegó con sopa de pimienta. Se sentó frente a Tobi y lo miró un buen rato. Luego dijo: ¿A quién has lastimado, hijo mío?")),
 ('n3', 'h38_c', 'N', ("Tobi tried to laugh it off. Then he started counting. A widow in Texas. A soldier's wife in Germany. A pensioner in Manchester. Forty-one people. He knew every name.",
                      "Tobi a essayé d'en rire. Puis il s'est mis à compter. Une veuve au Texas. La femme d'un soldat en Allemagne. Un retraité à Manchester. Quarante et une personnes. Il connaissait chaque nom.",
                      "Tobi trató de reírse. Luego empezó a contar. Una viuda en Texas. La esposa de un soldado en Alemania. Un jubilado en Manchester. Cuarenta y una personas. Sabía cada nombre.")),
 ('n4', 'h38_d', 'N', ("Mama said, Then you will not only cry for yourself. You will cry for them.",
                      "Maman a dit : Alors tu ne crieras pas seulement pour toi. Tu crieras pour eux.",
                      "Mamá dijo: Entonces no vas a clamar solo por ti. Vas a clamar por ellos.")),
 ('n5', 'h38_e', 'N', ("In tonight's Cover to Cover, Israel was told what to say when they brought their firstfruits. Remember who you were. And remember the night you cried.",
                      "Dans le Cover to Cover de ce soir, Israël a appris quoi dire en apportant ses prémices. Souviens-toi de qui tu étais. Et souviens-toi de la nuit où tu as crié.",
                      "En el Cover to Cover de esta noche, a Israel se le dijo qué decir cuando trajera sus primicias. Recuerda quién eras. Y recuerda la noche en que clamaste.")),
 ('v1', 'h38_e', 'N', 'V:Deuteronomy 26:7'),
 ('n6', 'h38_f', 'N', ("That night, Tobi knelt on the concrete floor of the boys' quarters and cried out for mercy. Name by name. Forty-one names. Mama stayed beside him the whole time.",
                      "Cette nuit-là, Tobi s'est agenouillé sur le sol en béton de la dépendance et a crié miséricorde. Nom après nom. Quarante et un noms. Maman est restée à côté de lui tout le temps.",
                      "Esa noche, Tobi se arrodilló en el piso de cemento de la casita y clamó por misericordia. Nombre por nombre. Cuarenta y un nombres. Mamá se quedó a su lado todo el tiempo.")),
 ('m1', 'h38_f', 'M', ("Lord, have mercy on this boy. And have mercy on every person he hurt.", "Seigneur, aie pitié de ce garçon. Et aie pitié de chaque personne qu'il a blessée.",
                      "Señor, ten misericordia de este muchacho. Y ten misericordia de cada persona que lastimó.")),
 ('n7', 'h38_g', 'N', ("In the unseen, the chains rattled. And one link cracked.", "Dans l'invisible, les chaînes ont cliqueté. Et un maillon s'est fendu.",
                      "En lo invisible, las cadenas sonaron. Y un eslabón se rompió.")),
], {
 'h38_a': f"{EMEKA} locking a small back gate of a Lagos compound at night, glancing over his shoulder" + DRAMA,
 'h38_b': f"{MAMA} sitting at a small table across from {TOBI2}, a steaming bowl of pepper soup between them, studying his face" + DRAMA,
 'h38_c': f"{TOBI2} staring at an old notebook of handwritten names by lamplight, ashamed" + DRAMA,
 'h38_d': f"{MAMA} gently but firmly pointing at a young man's chest, kind and serious, lamplight" + DRAMA,
 'h38_e': "an Israelite farmer setting a basket of firstfruits before a priest at the altar, his family behind him, remembering" + VBIB,
 'h38_f': f"{TOBI2} kneeling on a concrete floor crying out with his hands lifted, {MAMA} kneeling beside him praying" + DRAMA,
 'h38_g': f"{CHAINS} straining as one link of a black chain around a kneeling young man's wrist cracks open with golden light" + VUNSEEN,
})

HED(39, [
 ('n1', 'h39_a', 'N', ("Previously, Tobi cried out for mercy for forty-one people he had robbed.",
                      "Précédemment, Tobi a crié miséricorde pour quarante et une personnes qu'il avait volées.",
                      "Anteriormente, Tobi clamó por misericordia por cuarenta y una personas a las que les robó.")),
 ('n2', 'h39_b', 'N', ("On Wednesday, a gray car stopped across from Emeka's gate. Two men. They didn't get out. They just sat there. All afternoon.",
                      "Mercredi, une voiture grise s'est arrêtée en face du portail d'Emeka. Deux hommes. Ils ne sont pas descendus. Ils sont restés là. Tout l'après-midi.",
                      "El miércoles, un carro gris se paró frente al portón de Emeka. Dos hombres. No se bajaron. Solo se quedaron ahí. Toda la tarde.")),
 ('n3', 'h39_c', 'N', ("Tobi watched them through the window. He said, They will keep coming. And you will all pay for my sin. Unless I stop hiding.",
                      "Tobi les regardait par la fenêtre. Il a dit : Ils vont continuer à venir. Et vous allez tous payer pour mon péché. Sauf si j'arrête de me cacher.",
                      "Tobi los miraba por la ventana. Dijo: Van a seguir viniendo. Y todos ustedes van a pagar por mi pecado. A menos que deje de esconderme.")),
 ('n4', 'h39_d', 'N', ("In tonight's Cover to Cover, Moses said the secret things belong to God. But what has been brought into the light belongs to us. To do something with.",
                      "Dans le Cover to Cover de ce soir, Moïse a dit que les choses cachées sont à Dieu. Mais ce qui a été mis en lumière est à nous. Pour en faire quelque chose.",
                      "En el Cover to Cover de esta noche, Moisés dijo que las cosas secretas son de Dios. Pero lo que ha salido a la luz es nuestro. Para hacer algo con ello.")),
 ('v1', 'h39_d', 'N', 'V:Deuteronomy 29:29'),
 ('n5', 'h39_e', 'N', ("Thursday morning, Tobi walked into the EFCC office in Lagos. Emeka on one side. Chidi on the other. Amaka's uncle, the lawyer, right behind them with a folder.",
                      "Jeudi matin, Tobi est entré dans les bureaux de l'EFCC à Lagos. Emeka d'un côté. Chidi de l'autre. L'oncle d'Amaka, l'avocat, juste derrière eux avec un dossier.",
                      "El jueves en la mañana, Tobi entró a la oficina de la EFCC en Lagos. Emeka de un lado. Chidi del otro. El tío de Amaka, el abogado, justo detrás de ellos con una carpeta.")),
 ('n6', 'h39_f', 'N', ("He gave them everything. The boss's name. The accounts. The house where the laptops were. And the notebook with forty-one names.",
                      "Il leur a tout donné. Le nom du patron. Les comptes. La maison où étaient les ordinateurs. Et le carnet avec les quarante et un noms.",
                      "Les dio todo. El nombre del jefe. Las cuentas. La casa donde estaban las computadoras. Y la libreta con los cuarenta y un nombres.")),
 ('n7', 'h39_g', 'N', ("In the unseen, the gray car pulled away from Emeka's gate. And the thing with the chains suddenly had nothing left to hold.",
                      "Dans l'invisible, la voiture grise a quitté le portail d'Emeka. Et la chose aux chaînes n'avait soudain plus rien à tenir.",
                      "En lo invisible, el carro gris se fue del portón de Emeka. Y la cosa de las cadenas de repente ya no tenía nada que sujetar.")),
], {
 'h39_a': f"{TOBI2} kneeling on a concrete floor at night with his hands lifted, lamplight" + DRAMA,
 'h39_b': "a gray sedan parked across the street from a black metal compound gate in Lagos in the afternoon heat, two shadowy men inside" + DRAMA,
 'h39_c': f"{TOBI2} peeking through window blinds, afraid but resolved, afternoon light striping his face" + DRAMA,
 'h39_d': "Moses placing scrolls of the law into the hands of the elders of Israel, light falling on them" + VBIB,
 'h39_e': f"{TOBI2} walking up the steps of a Nigerian government office building in the morning, {EMEKA} walking beside him" + DRAMA,
 'h39_f': f"{TOBI2} sliding an old notebook across a desk toward an official, serious, office light" + DRAMA,
 'h39_g': f"{CHAINS} holding empty broken chains, confused, in a dark street as a gray car drives away" + VUNSEEN,
})

HED(40, [
 ('n1', 'h40_a', 'N', ("Previously, Tobi turned himself in. And told the truth.", "Précédemment, Tobi s'est rendu. Et a dit la vérité.", "Anteriormente, Tobi se entregó. Y dijo la verdad.")),
 ('n2', 'h40_b', 'N', ("The boss was arrested on Friday. Tobi was charged too. Amaka's uncle stood up in court and asked for mercy. Tobi had come forward himself. He had given every name.",
                      "Le patron a été arrêté vendredi. Tobi a été inculpé aussi. L'oncle d'Amaka s'est levé au tribunal et a demandé la clémence. Tobi s'était présenté de lui-même. Il avait donné chaque nom.",
                      "Al jefe lo arrestaron el viernes. A Tobi también lo acusaron. El tío de Amaka se puso de pie en el tribunal y pidió clemencia. Tobi se había presentado solo. Había dado cada nombre.")),
 ('n3', 'h40_c', 'N', ("The judge ordered restitution and community service. Two years. Paying back every person he could find. And helping the EFCC warn young men like him.",
                      "Le juge a ordonné une restitution et des travaux d'intérêt général. Deux ans. Rembourser chaque personne qu'il pourrait retrouver. Et aider l'EFCC à avertir les jeunes comme lui.",
                      "El juez ordenó restitución y servicio comunitario. Dos años. Devolverle a cada persona que pudiera encontrar. Y ayudar a la EFCC a advertir a jóvenes como él.")),
 ('n4', 'h40_d', 'N', ("Tobi walked out of the courtroom, sat on the steps and couldn't stop shaking. He said, I should be in prison. Why am I outside?",
                      "Tobi est sorti de la salle d'audience, s'est assis sur les marches et n'arrivait pas à arrêter de trembler. Il a dit : Je devrais être en prison. Pourquoi je suis dehors ?",
                      "Tobi salió de la sala, se sentó en los escalones y no podía dejar de temblar. Dijo: Debería estar en la cárcel. ¿Por qué estoy afuera?")),
 ('n5', 'h40_e', 'N', ("In tonight's Cover to Cover, Moses told Israel what God would do when they turned back to Him. Even from the far ends of the earth.",
                      "Dans le Cover to Cover de ce soir, Moïse a dit à Israël ce que Dieu ferait quand ils reviendraient à Lui. Même depuis les extrémités de la terre.",
                      "En el Cover to Cover de esta noche, Moisés le dijo a Israel lo que Dios haría cuando volvieran a Él. Aun desde los confines de la tierra.")),
 ('v1', 'h40_e', 'N', 'V:Deuteronomy 30:3'),
 ('c1', 'h40_f', 'C', ("That's what mercy feels like, Tobi. It doesn't feel fair. That's how you know it's from God.",
                      "C'est ça, la miséricorde, Tobi. Ça ne paraît pas juste. C'est comme ça que tu sais que ça vient de Dieu.",
                      "Así se siente la misericordia, Tobi. No se siente justa. Así sabes que viene de Dios.")),
 ('n6', 'h40_g', 'N', ("But one thing still sat heavy on Tobi. His mother. She had not spoken to him in three years.",
                      "Mais une chose pesait encore sur Tobi. Sa mère. Elle ne lui avait pas parlé depuis trois ans.",
                      "Pero una cosa todavía le pesaba a Tobi. Su mamá. No le había hablado en tres años.")),
], {
 'h40_a': f"{TOBI2} walking up the steps of a Nigerian government office building in the morning, head up" + DRAMA,
 'h40_b': "a Nigerian courtroom with wooden benches, a lawyer in a black robe and white wig standing to address the judge" + DRAMA,
 'h40_c': f"{TOBI2} standing in a wooden courtroom dock with his head bowed, listening" + DRAMA,
 'h40_d': f"{TOBI2} sitting on the stone steps outside a courthouse, trembling, hands over his face" + DRAMA,
 'h40_e': "exiles of Israel walking home across golden hills at dawn, families carrying bundles, faces full of joy" + VBIB,
 'h40_f': f"{CHIDI} sitting beside {TOBI2} on courthouse steps with an arm around his shoulders" + DRAMA,
 'h40_g': f"{FOLAKE} standing alone at a window in a Lagos flat holding an old framed photo of a little boy, stern and sad" + DRAMA,
})

HED(41, [
 ('n1', 'h41_a', 'N', ("Previously, Tobi received mercy in court. But his mother still would not speak to him.",
                      "Précédemment, Tobi a reçu miséricorde au tribunal. Mais sa mère refusait toujours de lui parler.",
                      "Anteriormente, Tobi recibió misericordia en el tribunal. Pero su mamá todavía no le hablaba.")),
 ('n2', 'h41_b', 'N', ("Mama Nkechi did not call her. She went. Two buses and a long walk, with a bag of oranges. She knocked on the door of Mrs. Adebayo's flat in Yaba.",
                      "Maman Nkechi ne l'a pas appelée. Elle y est allée. Deux bus et une longue marche, avec un sac d'oranges. Elle a frappé à la porte de l'appartement de Mme Adebayo à Yaba.",
                      "Mamá Nkechi no le llamó. Fue. Dos autobuses y una larga caminata, con una bolsa de naranjas. Tocó a la puerta del departamento de la señora Adebayo en Yaba.")),
 ('n3', 'h41_c', 'N', ("Mrs. Adebayo said, That boy is dead to me. He shamed our name. Mama said, I know. My grandson shamed our name once too. And God gave him a new one.",
                      "Mme Adebayo a dit : Ce garçon est mort pour moi. Il a sali notre nom. Maman a dit : Je sais. Mon petit-fils a sali notre nom une fois, lui aussi. Et Dieu lui en a donné un nouveau.",
                      "La señora Adebayo dijo: Ese muchacho está muerto para mí. Avergonzó nuestro nombre. Mamá dijo: Lo sé. Mi nieto también avergonzó nuestro nombre una vez. Y Dios le dio uno nuevo.")),
 ('n4', 'h41_d', 'N', ("In tonight's Cover to Cover, Moses died, and Joshua had to lead. And God made him a promise. The same promise He makes to every mother who is afraid to hope again.",
                      "Dans le Cover to Cover de ce soir, Moïse est mort, et Josué a dû prendre la tête. Et Dieu lui a fait une promesse. La même promesse qu'Il fait à chaque mère qui a peur d'espérer à nouveau.",
                      "En el Cover to Cover de esta noche, Moisés murió, y Josué tuvo que guiar. Y Dios le hizo una promesa. La misma promesa que le hace a cada madre que tiene miedo de volver a esperar.")),
 ('v1', 'h41_d', 'N', 'V:Joshua 1:5'),
 ('n5', 'h41_e', 'N', ("Mrs. Adebayo didn't say yes. But on Sunday she was sitting in the back row of Emeka's church. Wearing purple. Watching the door.",
                      "Mme Adebayo n'a pas dit oui. Mais dimanche, elle était assise au dernier rang de l'église d'Emeka. En violet. Les yeux sur la porte.",
                      "La señora Adebayo no dijo que sí. Pero el domingo estaba sentada en la última fila de la iglesia de Emeka. Vestida de morado. Mirando la puerta.")),
 ('n6', 'h41_f', 'N', ("Tobi walked in late with Chidi. He saw her. He stopped in the aisle. Then he walked to the back row and knelt down at his mother's feet.",
                      "Tobi est arrivé en retard avec Chidi. Il l'a vue. Il s'est arrêté dans l'allée. Puis il est allé jusqu'au dernier rang et s'est agenouillé aux pieds de sa mère.",
                      "Tobi entró tarde con Chidi. La vio. Se detuvo en el pasillo. Luego caminó hasta la última fila y se arrodilló a los pies de su madre.")),
 ('f1', 'h41_g', 'F', ("Get up. Get up, my son. You are too thin. Come home and eat.", "Lève-toi. Lève-toi, mon fils. Tu es trop maigre. Rentre à la maison manger.",
                      "Levántate. Levántate, hijo mío. Estás muy flaco. Ven a casa a comer.")),
], {
 'h41_a': f"{FOLAKE} standing alone at a window in a Lagos flat, holding an old framed photo, stern" + DRAMA,
 'h41_b': f"{MAMA} knocking at a door in a Lagos apartment corridor, holding a plastic bag of oranges" + DRAMA,
 'h41_c': f"{FOLAKE} standing in a doorway with her arms folded and her face hard, facing {MAMA} who holds a bag of oranges" + DRAMA,
 'h41_d': "Joshua in bronze armor kneeling alone by the Jordan river at dawn, a beam of light falling on him from the sky" + VBIB,
 'h41_e': f"{FOLAKE} sitting in the back row of a Nigerian church, glancing toward the door, morning light" + DRAMA,
 'h41_f': f"{TOBI2} kneeling in a church aisle at the feet of {FOLAKE}, head bowed" + DRAMA,
 'h41_g': f"{FOLAKE} weeping and pulling {TOBI2} up into a tight hug in a church aisle" + DRAMA,
})

HED(42, [
 ('n1', 'h42_a', 'N', ("Previously, Tobi knelt at his mother's feet. And she took him home.", "Précédemment, Tobi s'est agenouillé aux pieds de sa mère. Et elle l'a ramené à la maison.",
                      "Anteriormente, Tobi se arrodilló a los pies de su madre. Y ella se lo llevó a casa.")),
 ('n2', 'h42_b', 'N', ("Two months later, Emeka's church held a thanksgiving service. And at the gate, greeting every guest, was Tobi. In a borrowed suit. No chain. Smiling.",
                      "Deux mois plus tard, l'église d'Emeka a tenu un culte d'action de grâce. Et au portail, accueillant chaque invité, il y avait Tobi. Dans un costume emprunté. Sans chaîne. Souriant.",
                      "Dos meses después, la iglesia de Emeka tuvo un culto de acción de gracias. Y en el portón, recibiendo a cada invitado, estaba Tobi. Con un traje prestado. Sin cadena. Sonriendo.")),
 ('a1', 'h42_c', 'A', ("Chidi, look. The man who broke your hedge is standing at your gate.", "Chidi, regarde. L'homme qui a brisé ta haie se tient à ton portail.",
                      "Chidi, mira. El hombre que rompió tu vallado está parado en tu portón.")),
 ('c1', 'h42_c', 'C', ("Guarding it.", "Il le garde.", "Cuidándolo.")),
 ('n3', 'h42_d', 'N', ("In tonight's Cover to Cover, Jericho fell. And everything inside was lost. Except one house. The one with a scarlet cord in the window.",
                      "Dans le Cover to Cover de ce soir, Jéricho est tombée. Et tout ce qui était à l'intérieur a été perdu. Sauf une maison. Celle qui avait un cordon écarlate à la fenêtre.",
                      "En el Cover to Cover de esta noche, Jericó cayó. Y todo lo que estaba adentro se perdió. Menos una casa. La que tenía un cordón de grana en la ventana.")),
 ('v1', 'h42_e', 'N', 'V:Joshua 6:25'),
 ('n4', 'h42_e', 'N', ("Rahab was an outsider. She became the great-great-grandmother of King David. Nobody is too far outside the hedge for mercy.",
                      "Rahab était une étrangère. Elle est devenue l'arrière-arrière-grand-mère du roi David. Personne n'est trop loin hors de la haie pour la miséricorde.",
                      "Rahab era una extranjera. Llegó a ser la tatarabuela del rey David. Nadie está demasiado lejos del vallado para la misericordia.")),
 ('n5', 'h42_f', 'N', ("In the unseen, the hedge around Emeka's family had grown. It didn't only keep things out anymore. It had a gate. And the gate stood open to anyone crying out for mercy.",
                      "Dans l'invisible, la haie autour de la famille d'Emeka avait grandi. Elle ne servait plus seulement à garder les choses dehors. Elle avait un portail. Et ce portail restait ouvert à quiconque crie miséricorde.",
                      "En lo invisible, el vallado alrededor de la familia de Emeka había crecido. Ya no solo mantenía las cosas afuera. Tenía un portón. Y el portón estaba abierto para cualquiera que clamara por misericordia.")),
 ('m1', 'h42_g', 'M', ("Father, thank You. You didn't only save my family. You saved the boy who broke it. Have mercy on the next one, Lord. We'll leave the gate open.",
                      "Père, merci. Tu n'as pas seulement sauvé ma famille. Tu as sauvé le garçon qui l'avait brisée. Aie pitié du suivant, Seigneur. Nous laisserons le portail ouvert.",
                      "Padre, gracias. No solo salvaste a mi familia. Salvaste al muchacho que la rompió. Ten misericordia del próximo, Señor. Dejaremos el portón abierto.")),
], {
 'h42_a': f"{FOLAKE} hugging {TOBI2} tightly in a church aisle, both in tears" + DRAMA,
 'h42_b': f"{TOBI2} in a slightly too big borrowed dark suit standing at a church compound gate in Lagos greeting guests with a big smile, sunny morning" + DRAMA,
 'h42_c': f"{AMAKA} laughing beside {CHIDI} at a church gate, both in festive Nigerian clothes, sunny morning" + DRAMA,
 'h42_d': "a scarlet cord hanging from a small window high in the great stone wall of ancient Jericho while the rest of the wall crumbles in dust" + VBIB,
 'h42_e': "Rahab and her family being led safely out of the smoking ruins of Jericho by two Israelite spies, dust and golden light" + VBIB,
 'h42_f': f"a Lagos family compound surrounded by a tall living hedge of golden light with a wide gate of light standing open, {ANGEL} standing beside the open gate" + VUNSEEN,
 'h42_g': f"{MAMA} standing at an open compound gate at sunset with her hands lifted, smiling peacefully" + DRAMA,
})
MOTION.update({'h36_g': 'the chained shadow halts at the doorway, chains swaying, smoke curling away from the light',
               'h38_g': 'the chain link cracks and bursts with golden light, sparks fly, the shadow recoils',
               'h42_f': 'the hedge of light grows and shimmers, the armored angel stands guard as the gate swings wide open, slow push in',
               'h42_d': 'the wall crumbles in billowing dust around the window while the scarlet cord sways untouched'})

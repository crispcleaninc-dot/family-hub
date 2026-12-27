"""Week 7 (Cover to Cover Days 71-77, Jan 31 - Feb 6): Auntie Bisi vs. the Devil 43-49, The Broken Hedge season 7 (Kelechi: Hide It Not from Me).
Readings follow the Cover to Cover 365-day plan: Joshua 7-8, 9-11, 12-14, 15-17, 18-20, 21-23, Joshua 24 + Judges 1-2.
The devil now has his new look (refs/devil.webp: bald, beard, black suit, ram horns, no tail), so no tail jokes from here on.
Week 6+ upgrades: one reference picture per character (ser_eps6.CHARS -> ep/refs), one character per comedy shot, angel moments, every shot moves."""
import sys
sys.path.insert(0, '/home/claude/war')
from ser_eps import ep, VBIB, DRAMA, VUNSEEN, EMEKA, MAMA, CHIDI, VOICES
from ser_eps3 import NUM, NFR, NES, COM, B, D
import ser_eps6
from ser_eps6 import TOBI2, ANGEL, AMAKA
if len(NUM) < 49:
    NUM.extend(['forty-three', 'forty-four', 'forty-five', 'forty-six', 'forty-seven', 'forty-eight', 'forty-nine'])
    NFR.extend(['quarante-trois', 'quarante-quatre', 'quarante-cinq', 'quarante-six', 'quarante-sept', 'quarante-huit', 'quarante-neuf'])
    NES.extend(['cuarenta y tres', 'cuarenta y cuatro', 'cuarenta y cinco', 'cuarenta y seis', 'cuarenta y siete', 'cuarenta y ocho', 'cuarenta y nueve'])

KELECHI = "a lanky Nigerian young man about nineteen with a neat low haircut and a thin face, wearing a plain olive green polo shirt, no jewelry"
HIDER = "a dark crouching shadowy figure made of black smoke with faint ember eyes and long thin fingers"
ser_eps6.CHARS.update({'kelechi': [KELECHI]})
VOICES['en']['K'] = ('en-NG-AbeoNeural', '+10%', '+6Hz'); VOICES['fr']['K'] = ('fr-FR-RemyMultilingualNeural', '+6%', '+2Hz'); VOICES['es']['K'] = ('es-ES-AlvaroNeural', '+6%', '+2Hz')
ABJ = DRAMA.replace('Lagos', 'Abuja')

# ------------------------------------------------------------------ AUNTIE BISI vs. THE DEVIL 43-49
LOST = "in a church lost-and-found room full of boxes of forgotten coats and umbrellas"
COM(43, ('The Goodly Garment', 'Le beau manteau', 'El manto muy bueno'), [
 ('d1', 'c43_a', 'D', ("Auntie. Look. A designer coat. Real leather. Somebody left it at the church harvest. Nobody will ever know. Take it.",
                      "Tantie. Regarde. Un manteau de créateur. Du vrai cuir. Quelqu'un l'a oublié à la fête des moissons de l'église. Personne ne le saura jamais. Prends-le.",
                      "Tía. Mira. Un abrigo de diseñador. Piel de verdad. Alguien lo dejó en la fiesta de la cosecha de la iglesia. Nadie se va a enterar nunca. Llévatelo.")),
 ('b1', 'c43_b', 'B', ("Somebody will know. A man named Achan said the same thing about a coat. Listen.",
                      "Quelqu'un le saura. Un homme appelé Acan a dit la même chose à propos d'un manteau. Écoute.",
                      "Alguien se va a enterar. Un hombre llamado Acán dijo lo mismo de un manto. Escucha.")),
 ('v1', 'c43_c', 'N', 'V:Joshua 7:21'),
 ('b2', 'c43_d', 'B', ("He saw. He coveted. He took. He hid. Four steps. And it ended in the valley of trouble. I'm not walking down that road for a coat.",
                      "Il a vu. Il a convoité. Il a pris. Il a caché. Quatre étapes. Et ça s'est terminé dans la vallée du trouble. Je ne prends pas ce chemin pour un manteau.",
                      "Vio. Codició. Tomó. Escondió. Cuatro pasos. Y terminó en el valle de la turbación. No voy a caminar por ese camino por un abrigo.")),
 ('d2', 'c43_e', 'D', ("Fine. Can I at least keep the hanger?", "Bon. Je peux au moins garder le cintre ?", "Está bien. ¿Por lo menos me puedo quedar con el gancho?")),
 ('b3', 'c43_f', 'B', ("Put it back.", "Remets-le.", "Devuélvelo.")),
], ('Joshua seven and eight', 'Josué sept et huit', 'Josué siete y ocho'), {
 'c43_a': D("holding up a luxurious brown leather coat with a sly smile, as if offering a great secret", LOST),
 'c43_b': B("raising one finger in warning with her eyebrows high, refusing firmly", LOST),
 'c43_c': "an Israelite man in a long-sleeved robe kneeling inside his tent at night, nervously burying a fine embroidered garment and a bar of gold in a hole in the earthen floor, lamplight" + VBIB,
 'c43_d': B("holding up four fingers of one empty hand with a serious schoolteacher face, nothing in her hands", LOST),
 'c43_e': D("clutching an empty wooden coat hanger to his chest with a pleading look", LOST),
 'c43_f': B("hanging a brown leather coat back on a rack with a satisfied nod", LOST),
})

GATE = "at the front gate of a Nigerian family house on a sunny afternoon"
COM(44, ('Old Shoes', 'Vieilles sandales', 'Zapatos viejos'), [
 ('d1', 'c44_a', 'D', ("Auntie! It's me! Your cousin! From the village! Very, very far away. Look at my old shoes. Look at my dry bread. Just sign here. Guarantor for my small loan.",
                      "Tantie ! C'est moi ! Ton cousin ! Du village ! Très, très loin. Regarde mes vieilles chaussures. Regarde mon pain sec. Signe juste ici. Garante pour mon petit prêt.",
                      "¡Tía! ¡Soy yo! ¡Tu primo! ¡Del pueblo! Muy, muy lejos. Mira mis zapatos viejos. Mira mi pan seco. Nada más firma aquí. Fiadora de mi prestamito.")),
 ('b1', 'c44_b', 'B', ("Old shoes. Dry bread. Very far away. Hmm. I have read this story before.",
                      "Vieilles chaussures. Pain sec. Très loin. Hmm. J'ai déjà lu cette histoire.",
                      "Zapatos viejos. Pan seco. Muy lejos. Mmm. Esta historia ya la leí.")),
 ('v1', 'c44_c', 'N', 'V:Joshua 9:5'),
 ('b2', 'c44_d', 'B', ("Joshua signed without asking God. I'm asking. And my friend... your mouldy bread is still warm.",
                      "Josué a signé sans interroger Dieu. Moi, je L'interroge. Et mon ami... ton pain moisi est encore chaud.",
                      "Josué firmó sin preguntarle a Dios. Yo sí le pregunto. Y amigo mío... tu pan mohoso todavía está calientito.")),
 ('d2', 'c44_e', 'D', ("I aged it myself! Do you know how long that takes?", "Je l'ai vieilli moi-même ! Tu sais combien de temps ça prend ?", "¡Yo mismo lo envejecí! ¿Sabes cuánto tiempo toma eso?")),
 ('b3', 'c44_f', 'B', ("About as long as it takes me to close this gate.", "À peu près le temps qu'il me faut pour fermer ce portail.", "Más o menos lo que me tardo en cerrar este portón.")),
], ('Joshua nine to eleven', 'Josué neuf à onze', 'Josué nueve al once'), {
 'c44_a': D("in a dusty, torn black suit, holding up one worn-out patched shoe in one hand and a moldy loaf of bread in the other, with a pitiful pleading face", GATE),
 'c44_b': B("peering over her reading glasses with deep suspicion, arms folded", GATE),
 'c44_c': "Gibeonite men in worn and patched long-sleeved robes with old cracked sandals, showing dry moldy bread and cracked old wineskins to Joshua and the elders of Israel in the camp" + VBIB,
 'c44_d': B("holding a loaf of bread up to her nose and sniffing it, one eyebrow raised", GATE),
 'c44_e': D("throwing his hands up in frustration, a patched shoe flying off his foot", GATE),
 'c44_f': B("swinging a black metal gate shut with a cheerful little wave", GATE),
})

VER = "on the veranda of a Nigerian house in the evening"
COM(45, ('Thirty and One', 'Trente et un', 'Treinta y uno'), [
 ('d1', 'c45_a', 'D', ("Auntie, let's be honest. The rent went up. Your knee is complaining. The neighbor's generator is loud. The landlord wants his money. Too many problems. Give up.",
                      "Tantie, soyons honnêtes. Le loyer a augmenté. Ton genou se plaint. Le générateur du voisin fait du bruit. Le propriétaire veut son argent. Trop de problèmes. Abandonne.",
                      "Tía, seamos honestos. Subió la renta. Tu rodilla se queja. La planta de luz del vecino hace mucho ruido. El casero quiere su dinero. Demasiados problemas. Ríndete.")),
 ('b1', 'c45_b', 'B', ("Problems? Joshua had a list too. Thirty-one kings. The king of Jericho. Gone. The king of Ai. Gone. The king of Jerusalem. Gone. The king of Hebron...",
                      "Des problèmes ? Josué aussi avait une liste. Trente et un rois. Le roi de Jéricho. Parti. Le roi d'Aï. Parti. Le roi de Jérusalem. Parti. Le roi d'Hébron...",
                      "¿Problemas? Josué también tenía una lista. Treinta y un reyes. El rey de Jericó. Fuera. El rey de Hai. Fuera. El rey de Jerusalén. Fuera. El rey de Hebrón...")),
 ('d2', 'c45_c', 'D', ("Auntie, please. Can you skip to the end?", "Tantie, s'il te plaît. Tu peux passer à la fin ?", "Tía, por favor. ¿Te puedes saltar al final?")),
 ('b2', 'c45_d', 'B', ("With pleasure.", "Avec plaisir.", "Con mucho gusto.")),
 ('v1', 'c45_e', 'N', 'V:Joshua 12:24'),
 ('b3', 'c45_f', 'B', ("Thirty-one kings. And you want me to worry about a generator? Next problem.",
                      "Trente et un rois. Et tu veux que je m'inquiète pour un générateur ? Problème suivant.",
                      "Treinta y un reyes. ¿Y quieres que me preocupe por una planta de luz? Siguiente problema.")),
 ('d3', 'c45_g', 'D', ("That was all of them.", "C'étaient tous.", "Eran todos.")),
], ('Joshua twelve to fourteen', 'Josué douze à quatorze', 'Josué doce al catorce'), {
 'c45_a': D("leaning on a veranda railing counting off problems on his fingers with a smug face", VER),
 'c45_b': B("reading aloud from a big open Bible with great drama, one hand raised high", VER),
 'c45_c': D("slumped in a plastic chair rubbing his temples, exhausted and bored", VER),
 'c45_d': B("flipping the pages of her Bible forward with a sweet smile", VER),
 'c45_e': "Joshua in bronze armor and a long-sleeved robe standing before a long line of defeated Canaanite kings kneeling and laying their crowns in the dust, Israelite soldiers behind him" + VBIB,
 'c45_f': B("closing her Bible with a snap and leaning back in her chair, triumphant", VER),
 'c45_g': D("staring at his empty hands with a stunned face, out of arguments", VER),
})

CHALL = "in a church hallway outside a meeting room"
COM(46, ('The Daughters Came Near', 'Les filles se présentèrent', 'Las hijas vinieron'), [
 ('d1', 'c46_a', 'D', ("Auntie, the church council is dividing the land behind the church. The men get the parking. The youth get the football field. The women's fellowship gets nothing. Don't even ask.",
                      "Tantie, le conseil de l'église partage le terrain derrière l'église. Les hommes auront le parking. Les jeunes auront le terrain de foot. La fraternité des femmes n'aura rien. Ne demande même pas.",
                      "Tía, el consejo de la iglesia está repartiendo el terreno de atrás. Los hombres se quedan con el estacionamiento. Los jóvenes con la cancha de fútbol. La sociedad de damas no recibe nada. Ni preguntes.")),
 ('b1', 'c46_b', 'B', ("Don't ask? My friend, five sisters already asked. Three thousand years ago.",
                      "Ne pas demander ? Mon ami, cinq sœurs ont déjà demandé. Il y a trois mille ans.",
                      "¿Que no pregunte? Amigo mío, cinco hermanas ya preguntaron. Hace tres mil años.")),
 ('v1', 'c46_c', 'N', 'V:Joshua 17:4'),
 ('b2', 'c46_d', 'B', ("Ladies! Seeds. Hoes. Follow me. We are coming near before the council.",
                      "Mesdames ! Les graines. Les houes. Suivez-moi. Nous allons nous présenter devant le conseil.",
                      "¡Señoras! Semillas. Azadones. Síganme. Vamos a presentarnos delante del consejo.")),
 ('d2', 'c46_e', 'D', ("Who are these Zelophehad girls? They are ruining everything for me.",
                      "C'est qui, ces filles de Tselophkhad ? Elles me gâchent tout.",
                      "¿Quiénes son esas hijas de Salphaad? Me lo arruinan todo.")),
 ('b3', 'c46_f', 'B', ("Tomatoes on the left. Peppers on the right. And a scarecrow... that looks exactly like you.",
                      "Les tomates à gauche. Les piments à droite. Et un épouvantail... qui te ressemble trait pour trait.",
                      "Tomates a la izquierda. Chiles a la derecha. Y un espantapájaros... idéntico a ti.")),
], ('Joshua fifteen to seventeen', 'Josué quinze à dix-sept', 'Josué quince al diecisiete'), {
 'c46_a': D("leaning against a hallway wall shaking his head slowly with a condescending smile", CHALL),
 'c46_b': B("adjusting her gele with fierce determination, chin up", CHALL),
 'c46_c': "five young Israelite sisters in long-sleeved robes and head coverings standing boldly before Eleazar the priest in white linen and Joshua in bronze armor at the door of the tabernacle, elders watching" + VBIB,
 'c46_d': B("marching forward with a garden hoe over her shoulder, waving behind her for others to follow", CHALL),
 'c46_e': D("burying his face in his hands in exasperation", CHALL),
 'c46_f': B("standing proudly in a fresh vegetable garden pointing at a scarecrow dressed in a black suit with two little horns", "in a church garden on a sunny morning"),
})

LUNCH = "at a church fellowship lunch with a long buffet table"
COM(47, ('Joshua Went Last', 'Josué passa le dernier', 'Josué fue el último'), [
 ('d1', 'c47_a', 'D', ("Auntie, why are you at the back of the line? Push! Push! By the time you reach the food, the jollof will be finished. Only the bones will remain.",
                      "Tantie, pourquoi tu es au fond de la file ? Pousse ! Pousse ! Le temps que tu arrives, il n'y aura plus de riz jollof. Il ne restera que les os.",
                      "Tía, ¿por qué estás al final de la fila? ¡Empuja! ¡Empuja! Para cuando llegues a la comida, ya no va a haber arroz jollof. Solo van a quedar los huesos.")),
 ('b1', 'c47_b', 'B', ("Let the children eat. Let the visitors eat. Joshua shared out the whole land before he took his own.",
                      "Laisse les enfants manger. Laisse les visiteurs manger. Josué a partagé tout le pays avant de prendre sa part.",
                      "Deja que coman los niños. Deja que coman las visitas. Josué repartió toda la tierra antes de tomar la suya.")),
 ('v1', 'c47_c', 'N', 'V:Joshua 19:49-50'),
 ('d2', 'c47_d', 'D', ("Ha! Look. Empty pots. Empty trays. I told you.", "Ha ! Regarde. Marmites vides. Plateaux vides. Je te l'avais dit.", "¡Ja! Mira. Ollas vacías. Charolas vacías. Te lo dije.")),
 ('b2', 'c47_e', 'B', ("Mama Chef? ... Ah. She saved me a whole pot. With the big pieces of meat.",
                      "Maman Chef ? ... Ah. Elle m'a gardé une marmite entière. Avec les gros morceaux de viande.",
                      "¿Mamá Chef? ... Ah. Me guardó una olla entera. Con los pedazos grandes de carne.")),
 ('d3', 'c47_f', 'D', ("Can I have a bone?", "Je peux avoir un os ?", "¿Me das un hueso?")),
], ('Joshua eighteen to twenty', 'Josué dix-huit à vingt', 'Josué dieciocho al veinte'), {
 'c47_a': D("standing near the front of a buffet line waving urgently and smirking, steaming trays of jollof rice behind him", LUNCH),
 'c47_b': B("standing calmly at the very end of a long buffet line with her hands folded and a peaceful smile", LUNCH),
 'c47_c': "the aged Joshua in a long-sleeved robe receiving a hill city from the elders of Israel, the green and golden hills of Ephraim behind him, workers building stone houses" + VBIB,
 'c47_d': D("pointing at a row of empty scraped-clean serving trays with a gleeful laugh", LUNCH),
 'c47_e': B("receiving a big steaming covered pot of jollof rice with both hands, overjoyed", LUNCH),
 'c47_f': D("holding out an empty paper plate with sad pleading eyes", LUNCH),
})

STREET = "on a quiet Nigerian residential street in the evening"
COM(48, ('One Shall Chase a Thousand', 'Un seul en poursuit mille', 'Uno perseguirá a mil'), [
 ('d1', 'c48_a', 'D', ("Auntie, look at me. I brought a thousand of my friends tonight. A thousand! And you are just one old woman with a handbag.",
                      "Tantie, regarde-moi. J'ai amené mille de mes amis ce soir. Mille ! Et toi, tu n'es qu'une vieille femme avec un sac à main.",
                      "Tía, mírame. Esta noche traje a mil de mis amigos. ¡Mil! Y tú eres solo una señora con una bolsa.")),
 ('b1', 'c48_b', 'B', ("Just one? Let me check my math with Joshua.", "Une seule ? Laisse-moi vérifier mes calculs avec Josué.", "¿Una sola? Déjame revisar mis cuentas con Josué.")),
 ('v1', 'c48_c', 'N', 'V:Joshua 23:10'),
 ('b2', 'c48_d', 'B', ("One chases a thousand. So. Who is first?", "Un seul en poursuit mille. Alors. Qui est le premier ?", "Uno persigue a mil. Entonces. ¿Quién es el primero?")),
 ('d2', 'c48_e', 'D', ("It says chase! Not catch!", "Ça dit poursuivre ! Pas attraper !", "¡Dice perseguir! ¡No atrapar!")),
 ('b3', 'c48_f', 'B', ("I'm still warming up.", "Je suis encore en train de m'échauffer.", "Apenas estoy calentando.")),
], ('Joshua twenty-one to twenty-three', 'Josué vingt et un à vingt-trois', 'Josué veintiuno al veintitrés'), {
 'c48_a': D("spreading his arms wide with a smug grin, a huge crowd of faint shadowy figures behind him in the dusk", STREET),
 'c48_b': B("squinting at a small calculator she has pulled out of her handbag", STREET),
 'c48_c': "a single Israelite warrior in bronze armor charging forward with a raised sword while a huge enemy army flees in panic before him across a dusty plain" + VBIB,
 'c48_d': B("pulling off one slipper and holding it up like a weapon, eyes narrowed, ready", STREET),
 'c48_e': D("running away down the street in a panic, looking back over his shoulder", STREET),
 'c48_f': B("jogging in place with her slipper raised, grinning, handbag swinging", STREET),
})

YARD = "in the front yard of a Nigerian house on a sunny morning"
COM(49, ('This Stone Shall Be a Witness', 'Cette pierre sera témoin', 'Esta piedra será testigo'), [
 ('d1', 'c49_a', 'D', ("Auntie, you said you will serve the Lord. Fine. But nobody wrote it down. No witness. You can change your mind. Nobody will know.",
                      "Tantie, tu as dit que tu servirais le Seigneur. D'accord. Mais personne ne l'a écrit. Pas de témoin. Tu peux changer d'avis. Personne ne le saura.",
                      "Tía, dijiste que servirías al Señor. Está bien. Pero nadie lo escribió. No hay testigo. Puedes cambiar de opinión. Nadie se va a enterar.")),
 ('b1', 'c49_b', 'B', ("No witness? Come. Meet my witness.", "Pas de témoin ? Viens. Je te présente mon témoin.", "¿No hay testigo? Ven. Te presento a mi testigo.")),
 ('d2', 'c49_c', 'D', ("It's... a rock.", "C'est... un caillou.", "Es... una piedra.")),
 ('b2', 'c49_d', 'B', ("Not a rock. A witness. Joshua did the same thing.", "Pas un caillou. Un témoin. Josué a fait la même chose.", "No es una piedra. Es un testigo. Josué hizo lo mismo.")),
 ('v1', 'c49_e', 'N', 'V:Joshua 24:27'),
 ('b3', 'c49_f', 'B', ("As for me and my house, we will serve the Lord. You want to argue? Argue with the stone.",
                      "Moi et ma maison, nous servirons l'Éternel. Tu veux discuter ? Discute avec la pierre.",
                      "Yo y mi casa serviremos a Jehová. ¿Quieres discutir? Discute con la piedra.")),
 ('d3', 'c49_g', 'D', ("Hello? ... It's not saying anything.", "Allô ? ... Elle ne dit rien.", "¿Hola? ... No dice nada.")),
 ('b4', 'c49_f', 'B', ("It heard everything. That's enough.", "Elle a tout entendu. Ça suffit.", "Lo oyó todo. Con eso basta.")),
], ('the last chapter of Joshua, and Judges one and two', 'le dernier chapitre de Josué, et Juges un et deux', 'el último capítulo de Josué, y Jueces uno y dos'), {
 'c49_a': D("leaning on a low garden wall with a sly smile, whispering conspiratorially", YARD),
 'c49_b': B("beckoning with one finger and a knowing smile", YARD),
 'c49_c': D("staring down blankly at a large gray boulder in a front yard, unimpressed", YARD),
 'c49_d': B("patting a large gray boulder affectionately like an old friend", YARD),
 'c49_e': "the aged Joshua in a long-sleeved robe beside a great standing stone under a large oak tree at Shechem, the people of Israel gathered around watching" + VBIB,
 'c49_f': B("sitting proudly on a large gray boulder with her handbag on her lap, smiling", YARD),
 'c49_g': D("crouching beside a large gray boulder with his hand cupped to his ear, listening, confused", YARD),
})
ser_eps6.MOTION.update({'c44_e': 'he throws his hands up and the shoe flies off his foot, comedic motion', 'c44_f': 'she swings the gate shut and waves, camera holds',
                        'c48_e': 'he runs away down the street in a panic, glancing back, the camera tracks after him', 'c48_f': 'she jogs in place, slipper raised, handbag swinging, grinning',
                        'c48_c': 'the warrior charges forward, the enemy army scatters in clouds of dust', 'c47_e': 'steam rises from the pot as she lifts the lid and beams',
                        'c43_c': 'he glances over his shoulder nervously as he scrapes earth over the hole, lamplight flickers'})

# ------------------------------------------------------------------ THE BROKEN HEDGE season 7
HT7 = {43: ('Hide It Not from Me', 'Ne me le cache pas', 'No me lo encubras'),
       44: ('They Asked Not Counsel', "On n'interrogea point l'Éternel", 'No preguntaron a Jehová'),
       45: ('If the Lord Be with Me', "Si l'Éternel est avec moi", 'Si Jehová es conmigo'),
       46: ('Springs of Water', "Des sources d'eau", 'Fuentes de aguas'),
       47: ('How Long?', "Jusques à quand ?", '¿Hasta cuándo?'),
       48: ('Not One Thing Hath Failed', "Pas un seul mot n'est tombé", 'No se ha perdido una palabra'),
       49: ('Another Generation', 'Une autre génération', 'Otra generación')}
def P(x): return x if x.endswith('?') else x + '.'
def TH(n):
    t = [P(x) for x in HT7[n]]; k = n - 42
    return ('n0', None, 'N', (f"The Broken Hedge. Season seven. Episode {NUM[k-1]}. {t[0]}", f"La haie brisée. Saison sept. Épisode {NFR[k-1]}. {t[1]}",
                              f"El vallado roto. Temporada siete. Episodio {NES[k-1]}. {t[2]}"))
def CH(n):
    if n == 49:
        return ('n9', None, 'N', ("The Broken Hedge will return. Comment Received if you are crying out for mercy for the next generation. And read along every day, free, on Community Covenant.",
                                  "La haie brisée reviendra. Commente Reçu si tu cries miséricorde pour la prochaine génération. Et lis avec nous chaque jour, gratuitement, sur Community Covenant.",
                                  "El vallado roto volverá. Comenta Recibido si clamas por misericordia por la próxima generación. Y lee con nosotros cada día, gratis, en Community Covenant."))
    t = [P(x) for x in HT7[n + 1]]
    return ('n9', None, 'N', (f"Tomorrow, on The Broken Hedge: {t[0]} Comment Received if you are crying out for mercy over your family. And read along every day, free, on Community Covenant.",
                              f"Demain, dans La haie brisée : {t[1]} Commente Reçu si tu cries miséricorde pour ta famille. Et lis avec nous chaque jour, gratuitement, sur Community Covenant.",
                              f"Mañana, en El vallado roto: {t[2]} Comenta Recibido si clamas por misericordia por tu familia. Y lee con nosotros cada día, gratis, en Community Covenant."))
def HED(n, rows, shots):
    ep(f'hed{n}', 'hed', n, HT7[n], [TH(n), *rows, CH(n)], shots)

HED(43, [
 ('n1', 'h43_a', 'N', ("Since the thanksgiving service, Amaka's little brother Kelechi had been living with her and Chidi in Abuja. Nineteen. First year at university. Always on his phone.",
                      "Depuis le culte d'action de grâce, Kelechi, le petit frère d'Amaka, vivait chez elle et Chidi à Abuja. Dix-neuf ans. Première année d'université. Toujours sur son téléphone.",
                      "Desde el culto de acción de gracias, Kelechi, el hermanito de Amaka, vivía con ella y con Chidi en Abuja. Diecinueve años. Primer año de universidad. Siempre en el teléfono.")),
 ('n2', 'h43_b', 'N', ("On Tuesday, Amaka opened her jewelry box. Her wedding gold was gone. The necklace her mother gave her. The bangles from Chidi's family. All of it.",
                      "Mardi, Amaka a ouvert sa boîte à bijoux. L'or de son mariage avait disparu. Le collier que sa mère lui avait donné. Les bracelets de la famille de Chidi. Tout.",
                      "El martes, Amaka abrió su joyero. El oro de su boda ya no estaba. El collar que le regaló su mamá. Las pulseras de la familia de Chidi. Todo.")),
 ('n3', 'h43_c', 'N', ("She wanted to blame the cleaner. Chidi said, Wait. We pray before we accuse anybody. So that night the three of them prayed in the parlor. And Kelechi couldn't lift his head.",
                      "Elle voulait accuser la femme de ménage. Chidi a dit : Attends. On prie avant d'accuser qui que ce soit. Alors ce soir-là, ils ont prié tous les trois au salon. Et Kelechi n'arrivait pas à lever la tête.",
                      "Ella quería echarle la culpa a la muchacha de la limpieza. Chidi dijo: Espera. Oramos antes de acusar a nadie. Así que esa noche los tres oraron en la sala. Y Kelechi no podía levantar la cabeza.")),
 ('n4', 'h43_d', 'N', ("In tonight's Cover to Cover, Israel lost a battle they should have won. Because something was hidden in one man's tent. And Joshua said to him,",
                      "Dans le Cover to Cover de ce soir, Israël a perdu une bataille qu'il aurait dû gagner. Parce que quelque chose était caché dans la tente d'un homme. Et Josué lui a dit :",
                      "En el Cover to Cover de esta noche, Israel perdió una batalla que debió ganar. Porque algo estaba escondido en la tienda de un hombre. Y Josué le dijo:")),
 ('v1', 'h43_d', 'N', 'V:Joshua 7:19'),
 ('n5', 'h43_e', 'N', ("In the unseen, something was crouched under Kelechi's bed. Holding on tight to whatever was hidden there.",
                      "Dans l'invisible, quelque chose était accroupi sous le lit de Kelechi. Agrippé à ce qui y était caché.",
                      "En lo invisible, algo estaba agazapado debajo de la cama de Kelechi. Aferrado a lo que estaba escondido ahí.")),
 ('a1', 'h43_f', 'A', ("Kelechi. My brother. Look at me. Whatever it is, hide it not from me.", "Kelechi. Mon frère. Regarde-moi. Quoi que ce soit, ne me le cache pas.",
                      "Kelechi. Hermano. Mírame. Sea lo que sea, no me lo escondas.")),
 ('n6', 'h43_g', 'N', ("He didn't answer. Amaka walked into his room and lifted the mattress. Under it was a pawn ticket. And a phone full of messages from loan apps.",
                      "Il n'a pas répondu. Amaka est entrée dans sa chambre et a soulevé le matelas. Dessous, il y avait un reçu de prêteur sur gages. Et un téléphone plein de messages d'applications de prêt.",
                      "No contestó. Amaka entró a su cuarto y levantó el colchón. Debajo había una boleta de empeño. Y un teléfono lleno de mensajes de aplicaciones de préstamos.")),
], {
 'h43_a': f"{KELECHI} lying on a couch scrolling on his phone in a small apartment parlor in the evening" + ABJ,
 'h43_b': f"{AMAKA} staring in shock into an empty open jewelry box on a bedroom dresser, morning light" + ABJ,
 'h43_c': f"{CHIDI} praying with his eyes closed in a small apartment parlor at night, {KELECHI} beside him with his head hanging low, guilty" + ABJ,
 'h43_d': "Joshua in bronze armor over a long-sleeved robe speaking gently but firmly to a trembling Israelite man in front of his tent, the people of Israel watching" + VBIB,
 'h43_e': f"{HIDER} crouched under a small bed in a dark bedroom, clutching something hidden beneath the mattress" + VUNSEEN,
 'h43_f': f"{AMAKA} standing in a bedroom doorway at night with tears in her eyes, speaking firmly and lovingly" + ABJ,
 'h43_g': f"{AMAKA} lifting a mattress in a small bedroom at night, finding a crumpled slip of paper and a phone underneath, shocked" + ABJ,
})

HED(44, [
 ('n1', 'h44_a', 'N', ("Previously, Amaka found a pawn ticket under her brother's mattress. Her wedding gold was gone.",
                      "Précédemment, Amaka a trouvé un reçu de prêteur sur gages sous le matelas de son frère. L'or de son mariage avait disparu.",
                      "Anteriormente, Amaka encontró una boleta de empeño debajo del colchón de su hermano. El oro de su boda ya no estaba.")),
 ('n2', 'h44_b', 'N', ("Kelechi finally talked. It started with a betting app. Small bets. Then a loan app to cover the losses. Then another app to pay the first one. The interest doubled every week.",
                      "Kelechi a fini par parler. Ça a commencé avec une application de paris. De petits paris. Puis une application de prêt pour couvrir les pertes. Puis une autre pour rembourser la première. Les intérêts doublaient chaque semaine.",
                      "Kelechi por fin habló. Empezó con una aplicación de apuestas. Apuestas chiquitas. Luego una aplicación de préstamos para cubrir lo perdido. Luego otra para pagar la primera. Los intereses se duplicaban cada semana.")),
 ('n3', 'h44_c', 'N', ("The loan apps were friendly at first. Easy money, no questions. Now they were threatening to message everyone in his phone. His lecturers. His pastor. His father.",
                      "Au début, les applications de prêt étaient aimables. De l'argent facile, sans questions. Maintenant, elles menaçaient d'écrire à tous ses contacts. Ses professeurs. Son pasteur. Son père.",
                      "Al principio las aplicaciones de préstamos eran amables. Dinero fácil, sin preguntas. Ahora lo amenazaban con escribirles a todos sus contactos. Sus maestros. Su pastor. Su papá.")),
 ('n4', 'h44_d', 'N', ("In tonight's Cover to Cover, men came to Joshua in worn-out shoes with mouldy bread, pretending to be from far away. They looked harmless. And Israel made one mistake.",
                      "Dans le Cover to Cover de ce soir, des hommes sont venus voir Josué avec des sandales usées et du pain moisi, en prétendant venir de loin. Ils avaient l'air inoffensifs. Et Israël a fait une erreur.",
                      "En el Cover to Cover de esta noche, unos hombres llegaron con Josué con zapatos gastados y pan mohoso, fingiendo que venían de lejos. Parecían inofensivos. E Israel cometió un error.")),
 ('v1', 'h44_d', 'N', 'V:Joshua 9:14'),
 ('k1', 'h44_e', 'K', ("I didn't ask anybody. I didn't ask God. I just wanted it to stop. I'm sorry, Sister. I'm so sorry.",
                      "Je n'ai demandé à personne. Je n'ai pas demandé à Dieu. Je voulais juste que ça s'arrête. Pardon, grande sœur. Pardon.",
                      "No le pregunté a nadie. No le pregunté a Dios. Solo quería que se acabara. Perdóname, hermana. Perdóname.")),
 ('n5', 'h44_f', 'N', ("Amaka was angry. She had every right to be. But Chidi picked up the phone and called the one person he knew who understood men who prey on the desperate. Tobi.",
                      "Amaka était en colère. Elle en avait tous les droits. Mais Chidi a pris son téléphone et a appelé la seule personne qu'il connaissait qui comprenait les hommes qui profitent des désespérés. Tobi.",
                      "Amaka estaba enojada. Tenía todo el derecho. Pero Chidi tomó el teléfono y llamó a la única persona que conocía que entendía a los hombres que se aprovechan de los desesperados. Tobi.")),
 ('n6', 'h44_g', 'N', ("In the unseen, the shadow under the bed had let go of the hiding place. Now it stood in the corner of the parlor. Waiting to see what this family would do.",
                      "Dans l'invisible, l'ombre sous le lit avait lâché la cachette. Maintenant, elle se tenait dans le coin du salon. Elle attendait de voir ce que cette famille allait faire.",
                      "En lo invisible, la sombra de debajo de la cama había soltado el escondite. Ahora estaba parada en la esquina de la sala. Esperando a ver qué iba a hacer esta familia.")),
], {
 'h44_a': f"{AMAKA} holding up a crumpled slip of paper in a small bedroom at night, staring across the room, hurt and stunned" + ABJ,
 'h44_b': f"{KELECHI} sitting on the edge of a bed at night with a glowing phone in his hands, his face lit by the screen, despairing" + ABJ,
 'h44_c': f"{KELECHI} flinching as his phone buzzes again and again on a table at night, frightened" + ABJ,
 'h44_d': "Gibeonite men in worn and patched long-sleeved robes with old cracked sandals and dry moldy bread in their sacks, bowing before Joshua and the elders of Israel at the camp" + VBIB,
 'h44_e': f"{KELECHI} weeping with his face in his hands on a couch in a small apartment parlor at night" + ABJ,
 'h44_f': f"{CHIDI} on the phone on a small apartment balcony at night, determined, city lights behind him" + ABJ,
 'h44_g': f"{HIDER} standing in the dark corner of a small apartment parlor at night, watching a family sitting together under a lamp" + VUNSEEN,
})

HED(45, [
 ('n1', 'h45_a', 'N', ("Previously, Kelechi confessed. Betting apps. Loan apps. And the gold was in a pawn shop.",
                      "Précédemment, Kelechi a avoué. Les applications de paris. Les applications de prêt. Et l'or chez un prêteur sur gages.",
                      "Anteriormente, Kelechi confesó. Aplicaciones de apuestas. Aplicaciones de préstamos. Y el oro en una casa de empeño.")),
 ('n2', 'h45_b', 'N', ("Tobi came that weekend. He looked through Kelechi's phone and said, I know these people. I used to write messages like these. They count on you being too ashamed to fight.",
                      "Tobi est venu ce week-end-là. Il a regardé le téléphone de Kelechi et a dit : Je connais ces gens. J'écrivais des messages comme ça. Ils comptent sur ta honte pour que tu ne te battes pas.",
                      "Tobi llegó ese fin de semana. Revisó el teléfono de Kelechi y dijo: Conozco a esta gente. Yo escribía mensajes así. Cuentan con que te dé demasiada vergüenza para pelear.")),
 ('n3', 'h45_c', 'N', ("The loan company had an office in Lagos. Mama Nkechi announced she was going. Seventy-eight years old. Two buses. Emeka said, Mama, please. She said, I was fighting giants before you were born.",
                      "La société de prêt avait un bureau à Lagos. Maman Nkechi a annoncé qu'elle y allait. Soixante-dix-huit ans. Deux bus. Emeka a dit : Maman, je t'en prie. Elle a dit : Je combattais des géants avant ta naissance.",
                      "La compañía de préstamos tenía una oficina en Lagos. Mamá Nkechi anunció que iba a ir. Setenta y ocho años. Dos autobuses. Emeka dijo: Mamá, por favor. Ella dijo: Yo peleaba con gigantes antes de que tú nacieras.")),
 ('n4', 'h45_d', 'N', ("In tonight's Cover to Cover, Caleb was eighty-five. The mountain he wanted was full of giants. And he still said,",
                      "Dans le Cover to Cover de ce soir, Caleb avait quatre-vingt-cinq ans. La montagne qu'il voulait était pleine de géants. Et il a quand même dit :",
                      "En el Cover to Cover de esta noche, Caleb tenía ochenta y cinco años. El monte que quería estaba lleno de gigantes. Y aun así dijo:")),
 ('v1', 'h45_d', 'N', 'V:Joshua 14:12'),
 ('n5', 'h45_e', 'N', ("At the office, a young man behind the desk started talking fast. Mama sat down, opened her Bible on his desk and said, Calm down, my son. We have all day. Then Tobi laid out every illegal charge. One by one.",
                      "Au bureau, un jeune homme derrière le guichet s'est mis à parler vite. Maman s'est assise, a ouvert sa Bible sur son bureau et a dit : Calme-toi, mon fils. Nous avons toute la journée. Puis Tobi a exposé chaque frais illégal. Un par un.",
                      "En la oficina, un muchacho detrás del escritorio empezó a hablar rápido. Mamá se sentó, abrió su Biblia sobre el escritorio y dijo: Cálmate, hijo mío. Tenemos todo el día. Luego Tobi expuso cada cargo ilegal. Uno por uno.")),
 ('n6', 'h45_f', 'N', ("By evening, the company had cancelled the fake fees. Kelechi still owed the real money. Every naira of it. But the threats stopped.",
                      "Le soir, la société avait annulé les faux frais. Kelechi devait encore le vrai argent. Jusqu'au dernier naira. Mais les menaces ont cessé.",
                      "Para la tarde, la compañía había cancelado los cargos falsos. Kelechi todavía debía el dinero real. Hasta el último naira. Pero las amenazas pararon.")),
 ('m1', 'h45_g', 'M', ("You see? The giants are big. But they are not God. Now, Kelechi. You will work. And you will pay back your sister.",
                      "Tu vois ? Les géants sont grands. Mais ils ne sont pas Dieu. Maintenant, Kelechi. Tu vas travailler. Et tu vas rembourser ta sœur.",
                      "¿Ves? Los gigantes son grandes. Pero no son Dios. Ahora, Kelechi. Vas a trabajar. Y le vas a pagar a tu hermana.")),
], {
 'h45_a': f"{KELECHI} sitting with his head down on a couch at night while {AMAKA} stands nearby with her arms folded" + ABJ,
 'h45_b': f"{TOBI2} sitting beside {KELECHI} on a couch looking at a phone together, serious, explaining, apartment parlor" + ABJ,
 'h45_c': f"{MAMA} tying her headscarf firmly and picking up her handbag and Bible, determined, morning light" + DRAMA,
 'h45_d': "the aged Caleb with a long white beard in bronze armor over a long-sleeved robe, standing on a rocky slope and pointing up at a great mountain where giant warriors stand on high stone walls" + VBIB,
 'h45_e': f"{MAMA} sitting calmly at an office desk with an open Bible in front of her, facing a nervous young clerk across the desk, office light" + DRAMA,
 'h45_f': f"{KELECHI} walking out of a Lagos office building in the evening, exhaling with relief, {TOBI2} patting his back" + DRAMA,
 'h45_g': f"{MAMA} pointing a finger at a young man with a kind but firm smile, evening light" + DRAMA,
})

HED(46, [
 ('n1', 'h46_a', 'N', ("Previously, Mama Nkechi faced down a loan company. The threats stopped. But Kelechi still owed every naira.",
                      "Précédemment, Maman Nkechi a tenu tête à une société de prêt. Les menaces ont cessé. Mais Kelechi devait encore chaque naira.",
                      "Anteriormente, Mamá Nkechi le hizo frente a una compañía de préstamos. Las amenazas pararon. Pero Kelechi todavía debía cada naira.")),
 ('n2', 'h46_b', 'N', ("Kelechi looked for work. Three weeks. Nothing. Nobody hires a first-year student with no experience. He came home quieter every night.",
                      "Kelechi a cherché du travail. Trois semaines. Rien. Personne n'embauche un étudiant de première année sans expérience. Il rentrait chaque soir un peu plus silencieux.",
                      "Kelechi buscó trabajo. Tres semanas. Nada. Nadie contrata a un estudiante de primer año sin experiencia. Cada noche llegaba más callado.")),
 ('n3', 'h46_c', 'N', ("Amaka watched him, and something in her softened. She was still hurt. But he was still her brother. So she did something she had never done before. She went to her father-in-law and asked.",
                      "Amaka le regardait, et quelque chose en elle s'est adouci. Elle avait encore mal. Mais c'était toujours son frère. Alors elle a fait une chose qu'elle n'avait jamais faite. Elle est allée voir son beau-père et lui a demandé.",
                      "Amaka lo miraba, y algo en ella se ablandó. Todavía le dolía. Pero seguía siendo su hermano. Así que hizo algo que nunca había hecho. Fue con su suegro y le pidió.")),
 ('n4', 'h46_d', 'N', ("In tonight's Cover to Cover, Caleb's daughter Achsah was given dry land in the south. She didn't stay quiet. She went to her father and said,",
                      "Dans le Cover to Cover de ce soir, Acsa, la fille de Caleb, a reçu une terre sèche au midi. Elle ne s'est pas tue. Elle est allée voir son père et lui a dit :",
                      "En el Cover to Cover de esta noche, Axa, la hija de Caleb, recibió tierra seca en el sur. No se quedó callada. Fue con su padre y le dijo:")),
 ('v1', 'h46_d', 'N', 'V:Joshua 15:19'),
 ('a1', 'h46_e', 'A', ("Daddy, you gave me a husband from a good house. Give me one more blessing. Give my brother a chance to work.",
                      "Papa, tu m'as donné un mari d'une bonne maison. Donne-moi encore une bénédiction. Donne à mon frère une chance de travailler.",
                      "Papá, me diste un esposo de una buena casa. Dame una bendición más. Dale a mi hermano una oportunidad de trabajar.")),
 ('n5', 'h46_f', 'N', ("Emeka looked at her a long time. Then he made one phone call. Brother Sunday will take him at his building supply store in Abuja. Monday. Six o'clock. If he is late once, it is finished. Kelechi was there at half past five.",
                      "Emeka l'a regardée longtemps. Puis il a passé un coup de fil. Frère Sunday le prendra à son magasin de matériaux à Abuja. Lundi. Six heures. S'il arrive en retard une seule fois, c'est fini. Kelechi était là à cinq heures et demie.",
                      "Emeka la miró un buen rato. Luego hizo una llamada. El hermano Sunday lo va a recibir en su tienda de materiales en Abuja. El lunes. A las seis. Si llega tarde una sola vez, se acabó. Kelechi estaba ahí a las cinco y media.")),
 ('n6', 'h46_g', 'N', ("In the unseen, the shadow that had followed Kelechi for months stopped outside the gate of the store. It didn't know how to follow a boy who was working.",
                      "Dans l'invisible, l'ombre qui suivait Kelechi depuis des mois s'est arrêtée devant le portail du magasin. Elle ne savait pas comment suivre un garçon qui travaillait.",
                      "En lo invisible, la sombra que había seguido a Kelechi por meses se detuvo afuera del portón de la tienda. No sabía cómo seguir a un muchacho que estaba trabajando.")),
], {
 'h46_a': f"{MAMA} walking out of an office building with her Bible under her arm, smiling with quiet satisfaction" + DRAMA,
 'h46_b': f"{KELECHI} walking alone along a dusty Abuja roadside in the evening heat holding a folder, discouraged" + ABJ,
 'h46_c': f"{AMAKA} watching through a doorway as her younger brother sits alone at a table, her face softening, evening light" + ABJ,
 'h46_d': "Achsah, a young Israelite woman in a long-sleeved robe and head covering, seated on a donkey and speaking to her father Caleb, a gray-bearded warrior in a long robe, beside a dry southern field with springs of water glistening in the distance" + VBIB,
 'h46_e': f"{AMAKA} speaking respectfully with her hands clasped to {EMEKA} in a parlor, hopeful" + DRAMA,
 'h46_f': f"{KELECHI} arriving at the gate of a building supply yard in Abuja at dawn carrying a lunch bag, eager, stacks of cement bags and timber inside" + ABJ,
 'h46_g': f"{HIDER} stopped outside the gate of a building supply yard at dawn, confused, while a young man works inside in warm golden light" + VUNSEEN,
})

HED(47, [
 ('n1', 'h47_a', 'N', ("Previously, Amaka asked for a blessing. And her brother got a job.",
                      "Précédemment, Amaka a demandé une bénédiction. Et son frère a trouvé du travail.",
                      "Anteriormente, Amaka pidió una bendición. Y su hermano consiguió trabajo.")),
 ('n2', 'h47_b', 'N', ("Then one loan app the family didn't know about did what it threatened. It messaged every contact in Kelechi's phone. Kelechi is a thief. Kelechi is a fraud. His lecturers. His church. His father.",
                      "Puis une application de prêt que la famille ne connaissait pas a mis sa menace à exécution. Elle a écrit à tous les contacts de Kelechi. Kelechi est un voleur. Kelechi est un escroc. Ses professeurs. Son église. Son père.",
                      "Luego una aplicación de préstamos que la familia no conocía cumplió su amenaza. Les escribió a todos los contactos de Kelechi. Kelechi es un ladrón. Kelechi es un estafador. Sus maestros. Su iglesia. Su papá.")),
 ('n3', 'h47_c', 'N', ("Kelechi stopped going to work. He stopped going to class. For four days he didn't leave his room. He said, Everybody knows. I can never face anybody again.",
                      "Kelechi a arrêté d'aller au travail. Il a arrêté d'aller en cours. Pendant quatre jours, il n'est pas sorti de sa chambre. Il a dit : Tout le monde sait. Je ne pourrai plus jamais regarder personne en face.",
                      "Kelechi dejó de ir al trabajo. Dejó de ir a clases. Por cuatro días no salió de su cuarto. Dijo: Todos lo saben. Nunca voy a poder ver a nadie a la cara.")),
 ('n4', 'h47_d', 'N', ("In tonight's Cover to Cover, seven tribes still hadn't gone in to take their land. They were just sitting there. And Joshua asked them,",
                      "Dans le Cover to Cover de ce soir, sept tribus n'étaient toujours pas allées prendre leur terre. Elles restaient là, assises. Et Josué leur a demandé :",
                      "En el Cover to Cover de esta noche, siete tribus todavía no habían ido a tomar su tierra. Solo estaban ahí sentadas. Y Josué les preguntó:")),
 ('v1', 'h47_d', 'N', 'V:Joshua 18:3'),
 ('n5', 'h47_e', 'N', ("On the fifth day, Tobi knocked on his door. He said, Every word they sent about me once was true. It's not even true about you anymore. You're paying it back. Get up.",
                      "Le cinquième jour, Tobi a frappé à sa porte. Il a dit : Tout ce qu'on a dit sur moi un jour était vrai. Pour toi, ce n'est même plus vrai. Tu rembourses. Lève-toi.",
                      "Al quinto día, Tobi tocó a su puerta. Dijo: Todo lo que una vez dijeron de mí era verdad. De ti ya ni siquiera es verdad. Estás pagando. Levántate.")),
 ('n6', 'h47_f', 'N', ("And Kelechi's phone started buzzing again. Not threats. Messages from his church. Brother, we are praying for you. One lecturer wrote, Come and see me on Monday. I want to help.",
                      "Et le téléphone de Kelechi s'est remis à vibrer. Pas des menaces. Des messages de son église. Frère, nous prions pour toi. Un professeur a écrit : Viens me voir lundi. Je veux t'aider.",
                      "Y el teléfono de Kelechi empezó a vibrar otra vez. No eran amenazas. Eran mensajes de su iglesia. Hermano, estamos orando por ti. Un maestro escribió: Ven a verme el lunes. Quiero ayudarte.")),
 ('n7', 'h47_g', 'N', ("In the unseen, every message was a small light. And the shadow in the corner of his room had nowhere left to stand.",
                      "Dans l'invisible, chaque message était une petite lumière. Et l'ombre dans le coin de sa chambre n'avait plus nulle part où se tenir.",
                      "En lo invisible, cada mensaje era una lucecita. Y la sombra en la esquina de su cuarto ya no tenía dónde pararse.")),
], {
 'h47_a': f"{KELECHI} carrying a bag of cement on his shoulder in a building supply yard in the morning, sweating, determined" + ABJ,
 'h47_b': f"{KELECHI} staring at his phone in horror in a bedroom, the screen glowing on his face" + ABJ,
 'h47_c': f"{KELECHI} lying curled on his bed facing the wall in a dark bedroom with the curtains drawn in the daytime" + ABJ,
 'h47_d': "Joshua in bronze armor over a long-sleeved robe standing before idle Israelite men sitting under their tents at Shiloh, pointing out toward the unclaimed hills" + VBIB,
 'h47_e': f"{TOBI2} with one hand on a closed bedroom door in a small apartment, speaking through it with compassion" + ABJ,
 'h47_f': f"{KELECHI} sitting up on his bed reading messages on his phone with tears of relief, soft window light" + ABJ,
 'h47_g': f"{HIDER} shrinking into the corner of a dark bedroom as dozens of small floating golden lights fill the room around a young man on the bed" + VUNSEEN,
})

HED(48, [
 ('n1', 'h48_a', 'N', ("Previously, a loan app shamed Kelechi in front of everyone. And his church answered with love.",
                      "Précédemment, une application de prêt a humilié Kelechi devant tout le monde. Et son église a répondu avec amour.",
                      "Anteriormente, una aplicación de préstamos avergonzó a Kelechi delante de todos. Y su iglesia respondió con amor.")),
 ('n2', 'h48_b', 'N', ("Kelechi went back to work. Every payday he brought his envelope straight to Amaka. He kept nothing for himself but transport money.",
                      "Kelechi est retourné au travail. Chaque jour de paie, il apportait son enveloppe directement à Amaka. Il ne gardait rien pour lui, sauf l'argent du transport.",
                      "Kelechi volvió al trabajo. Cada día de pago le llevaba su sobre directo a Amaka. No se quedaba con nada, solo con lo del pasaje.")),
 ('n3', 'h48_c', 'N', ("Twelve weeks. Then on a Saturday morning, Kelechi and Tobi walked into the pawn shop with the last payment. The man behind the counter brought out a small red cloth bundle.",
                      "Douze semaines. Puis un samedi matin, Kelechi et Tobi sont entrés chez le prêteur sur gages avec le dernier paiement. L'homme derrière le comptoir a sorti un petit paquet de tissu rouge.",
                      "Doce semanas. Luego un sábado en la mañana, Kelechi y Tobi entraron a la casa de empeño con el último pago. El hombre detrás del mostrador sacó un pequeño bulto de tela roja.")),
 ('n4', 'h48_d', 'N', ("In tonight's Cover to Cover, Joshua was old. He gathered Israel and reminded them of every promise God had made. And how many had failed.",
                      "Dans le Cover to Cover de ce soir, Josué était vieux. Il a rassemblé Israël et leur a rappelé chaque promesse que Dieu avait faite. Et combien avaient failli.",
                      "En el Cover to Cover de esta noche, Josué ya era viejo. Reunió a Israel y les recordó cada promesa que Dios había hecho. Y cuántas habían fallado.")),
 ('v1', 'h48_d', 'N', 'V:Joshua 23:14'),
 ('k1', 'h48_e', 'K', ("Sister. It's all here. The necklace. The bangles. All of it. I'm sorry it took so long.",
                      "Grande sœur. Tout est là. Le collier. Les bracelets. Tout. Pardon d'avoir mis si longtemps.",
                      "Hermana. Aquí está todo. El collar. Las pulseras. Todo. Perdón por tardar tanto.")),
 ('n5', 'h48_f', 'N', ("Amaka didn't put the gold on. She put her arms around her brother. Chidi said it was the first time he had seen her cry since their wedding day.",
                      "Amaka n'a pas mis l'or. Elle a serré son frère dans ses bras. Chidi a dit que c'était la première fois qu'il la voyait pleurer depuis le jour de leur mariage.",
                      "Amaka no se puso el oro. Abrazó a su hermano. Chidi dijo que era la primera vez que la veía llorar desde el día de su boda.")),
 ('n6', 'h48_g', 'N', ("In the unseen, the shadow that had followed Kelechi up from the betting apps was left standing outside the pawn shop. And the hedge closed around him with a sound like a gate locking.",
                      "Dans l'invisible, l'ombre qui suivait Kelechi depuis les applications de paris est restée plantée devant chez le prêteur. Et la haie s'est refermée autour de lui avec le bruit d'un portail qu'on verrouille.",
                      "En lo invisible, la sombra que había seguido a Kelechi desde las aplicaciones de apuestas se quedó parada afuera de la casa de empeño. Y el vallado se cerró alrededor de él con un sonido como de portón que se cierra con llave.")),
], {
 'h48_a': f"{KELECHI} sitting at a table reading kind messages on his phone, smiling for the first time in days, morning light" + ABJ,
 'h48_b': f"{KELECHI} handing a brown envelope to {AMAKA} in a small apartment kitchen in the evening, humble" + ABJ,
 'h48_c': f"{KELECHI} and {TOBI2} standing at a pawn shop counter in Abuja, a small red cloth bundle on the counter, morning light" + ABJ,
 'h48_d': "the aged Joshua with long white hair in a long-sleeved robe addressing the elders of Israel gathered before him in golden evening light, his arms inside wide sleeves" + VBIB,
 'h48_e': f"{KELECHI} holding out an open red cloth with a gold necklace and gold bangles inside, tearful, apartment parlor" + ABJ,
 'h48_f': f"{AMAKA} hugging {KELECHI} tightly in a small apartment parlor, both in tears, warm light" + ABJ,
 'h48_g': f"a young man walking out of a small shop into sunlight in the unseen realm, a hedge of golden light closing around him like a gate, {HIDER} left outside" + VUNSEEN,
})

HED(49, [
 ('n1', 'h49_a', 'N', ("Previously, Kelechi paid back every naira. And Amaka got her gold back.",
                      "Précédemment, Kelechi a remboursé chaque naira. Et Amaka a retrouvé son or.",
                      "Anteriormente, Kelechi pagó hasta el último naira. Y Amaka recuperó su oro.")),
 ('n2', 'h49_b', 'N', ("Then Kelechi got a call from the university chaplain. Three more boys in his hostel were trapped in the same apps. One had stopped eating. Another hadn't slept in days.",
                      "Puis Kelechi a reçu un appel de l'aumônier de l'université. Trois autres garçons de sa résidence étaient pris dans les mêmes applications. L'un ne mangeait plus. Un autre ne dormait plus depuis des jours.",
                      "Luego a Kelechi le llamó el capellán de la universidad. Otros tres muchachos de su residencia estaban atrapados en las mismas aplicaciones. Uno había dejado de comer. Otro no dormía desde hacía días.")),
 ('n3', 'h49_c', 'N', ("Kelechi called Tobi. Tobi called Chidi. And on Friday night, eleven young men sat on plastic chairs in Chidi and Amaka's parlor. Tobi at the front. Kelechi beside him.",
                      "Kelechi a appelé Tobi. Tobi a appelé Chidi. Et vendredi soir, onze jeunes hommes étaient assis sur des chaises en plastique dans le salon de Chidi et Amaka. Tobi devant. Kelechi à côté de lui.",
                      "Kelechi llamó a Tobi. Tobi llamó a Chidi. Y el viernes en la noche, once muchachos estaban sentados en sillas de plástico en la sala de Chidi y Amaka. Tobi al frente. Kelechi a su lado.")),
 ('n4', 'h49_d', 'N', ("In tonight's Cover to Cover, Joshua's generation passed away. And the Bible says something that should keep every family awake at night.",
                      "Dans le Cover to Cover de ce soir, la génération de Josué s'en est allée. Et la Bible dit une chose qui devrait empêcher chaque famille de dormir.",
                      "En el Cover to Cover de esta noche, la generación de Josué se fue. Y la Biblia dice algo que debería quitarle el sueño a cada familia.")),
 ('v1', 'h49_d', 'N', 'V:Judges 2:10'),
 ('n5', 'h49_e', 'N', ("Emeka drove up from Lagos for the first meeting. He stood at the back and listened to the boy who once broke his son's hedge, teaching the next generation how to keep theirs.",
                      "Emeka est venu de Lagos pour la première réunion. Il est resté au fond et a écouté le garçon qui avait autrefois brisé la haie de son fils apprendre à la génération suivante comment garder la sienne.",
                      "Emeka manejó desde Lagos para la primera reunión. Se quedó atrás y escuchó al muchacho que una vez rompió el vallado de su hijo enseñarle a la siguiente generación a cuidar el suyo.")),
 ('c1', 'h49_f', 'C', ("Every one of us in this room was somebody's broken hedge. Now we get to be somebody's gate.",
                      "Chacun de nous dans cette pièce a été la haie brisée de quelqu'un. Maintenant, nous pouvons être le portail de quelqu'un.",
                      "Cada uno de nosotros en este cuarto fue el vallado roto de alguien. Ahora podemos ser el portón de alguien.")),
 ('n6', 'h49_g', 'N', ("In the unseen, the hedge of light around Emeka's house had sent out roots. All the way to Abuja. And in that little parlor, eleven young men were crying out for mercy. Together.",
                      "Dans l'invisible, la haie de lumière autour de la maison d'Emeka avait poussé des racines. Jusqu'à Abuja. Et dans ce petit salon, onze jeunes hommes criaient miséricorde. Ensemble.",
                      "En lo invisible, el vallado de luz alrededor de la casa de Emeka había echado raíces. Hasta Abuja. Y en esa salita, once muchachos clamaban por misericordia. Juntos.")),
], {
 'h49_a': f"{AMAKA} wearing a gold necklace, smiling across a kitchen table in the morning light" + ABJ,
 'h49_b': f"{KELECHI} on the phone outside a university hostel in Abuja in the afternoon, concerned" + ABJ,
 'h49_c': f"{TOBI2} standing at the front of a small apartment parlor speaking to young men seated on plastic chairs, {KELECHI} beside him, evening lamplight" + ABJ,
 'h49_d': "young Israelites in long-sleeved robes dancing around a carved stone idol on a hilltop at dusk while an old elder's stone tomb lies forgotten below" + VBIB,
 'h49_e': f"{EMEKA} standing at the back of a crowded apartment parlor with his arms folded, listening with quiet pride, lamplight" + ABJ,
 'h49_f': f"{CHIDI} speaking with passion to a room of young men on plastic chairs, evening lamplight" + ABJ,
 'h49_g': f"an apartment building in Abuja at night in the unseen realm, glowing roots of golden light running into it from far away, warm light pouring from one window, {ANGEL} standing guard at the door" + VUNSEEN,
})
ser_eps6.MOTION.update({'h43_e': 'the crouching shadow clutches tighter beneath the bed, smoke seeping out, slow push in',
                        'h47_g': 'small golden lights drift in and multiply, the shadow shrinks back into the corner, slow push in',
                        'h48_g': 'the hedge of golden light sweeps closed behind him like a gate, the shadow is shut outside',
                        'h49_g': 'golden roots of light pulse toward the building, the angel stands guard, light glows from the window, slow push in'})

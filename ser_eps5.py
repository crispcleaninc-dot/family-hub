"""Week 5 (Cover to Cover Days 57-63, Jan 17 - Jan 23): Auntie Bisi vs. the Devil 29-35, The Broken Hedge season 5 (Mama Nkechi: The Widow's Portion)."""
import sys
sys.path.insert(0, '/home/claude/war')
from ser_eps import ep, VBIB, DRAMA, VUNSEEN, EMEKA, ADA, MAMA, CHIDI
from ser_eps3 import NUM, NFR, NES, TC, COM, B, D
import ser_eps4  # extends the number lists
from ser_eps4 import AMAKA

COM(29, ('Drive Them Out', 'Chasse-les', 'Échalos'), [
 ('d1', 'c29_a', 'D', ("Auntie, why are you emptying the whole house? Leave the junk drawer. It's small things. Small things never hurt anybody.",
                      "Tantie, pourquoi tu vides toute la maison ? Laisse le tiroir à bazar. Ce sont des petites choses. Les petites choses n'ont jamais fait de mal à personne.",
                      "Tía, ¿por qué estás vaciando toda la casa? Deja el cajón de los cachivaches. Son cositas. Las cositas nunca le hicieron daño a nadie.")),
 ('b1', 'c29_b', 'B', ("Small things? Let me see. A charm from the market. A bitter text I never deleted. A lottery ticket. And... you. Hiding under the rubber bands.",
                      "Des petites choses ? Voyons. Un grigri du marché. Un message amer que je n'ai jamais effacé. Un billet de loterie. Et... toi. Caché sous les élastiques.",
                      "¿Cositas? A ver. Un amuleto del mercado. Un mensaje amargo que nunca borré. Un billete de lotería. Y... tú. Escondido debajo de las ligas.")),
 ('v1', 'c29_c', 'N', 'V:Numbers 33:55'),
 ('b2', 'c29_d', 'B', ("What you let remain becomes a thorn. Out. All of it. You first.", "Ce que tu laisses rester devient une épine. Dehors. Tout. Toi en premier.",
                      "Lo que dejas quedarse se vuelve espina. Fuera. Todo. Tú primero.")),
 ('d2', 'c29_e', 'D', ("Not the rubbish bin! It smells like fish!", "Pas la poubelle ! Ça sent le poisson !", "¡El bote de basura no! ¡Huele a pescado!")),
], ('Numbers thirty-three and thirty-four', 'Nombres trente-trois et trente-quatre', 'Números treinta y tres y treinta y cuatro'), {
 'c29_a': D("leaning against a kitchen counter piled with boxes, pointing nervously at an open drawer", "in a cluttered kitchen during spring cleaning"),
 'c29_b': B("holding up items from an open kitchen drawer one by one with a suspicious face, rubber gloves on", "in a cluttered kitchen during spring cleaning"),
 'c29_c': "the camp of Israel on the plains of Moab, Moses pointing across the Jordan river toward the hills of Canaan, warning the people" + VBIB,
 'c29_d': B("pointing firmly at the back door with a rubber-gloved hand, a trash bag in the other", "in a cluttered kitchen during spring cleaning"),
 'c29_e': D("being dumped headfirst into a big green trash bin with his legs sticking out", "behind a house in daylight"),
})

COM(30, ('City of Refuge', 'Ville de refuge', 'Ciudad de refugio'), [
 ('b1', 'c30_a', 'B', ("Thief! Come back here with my meat pie!", "Voleur ! Reviens ici avec ma tourte à la viande !", "¡Ladrón! ¡Regresa aquí con mi empanada de carne!")),
 ('d1', 'c30_b', 'D', ("Sanctuary! I'm in the church! This is a city of refuge! Numbers thirty-five! You can't touch me!",
                      "Asile ! Je suis dans l'église ! C'est une ville de refuge ! Nombres trente-cinq ! Tu ne peux pas me toucher !",
                      "¡Santuario! ¡Estoy en la iglesia! ¡Esta es una ciudad de refugio! ¡Números treinta y cinco! ¡No me puedes tocar!")),
 ('b2', 'c30_c', 'B', ("Ah, so now you read the Bible. Read it properly.", "Ah, alors maintenant tu lis la Bible. Lis-la correctement.", "Ah, así que ahora lees la Biblia. Léela bien.")),
 ('v1', 'c30_d', 'N', 'V:Numbers 35:11'),
 ('b3', 'c30_e', 'B', ("At unawares. By accident. You took my meat pie on purpose, with two hands, while looking at me.",
                      "Par mégarde. Par accident. Toi, tu as pris ma tourte exprès, à deux mains, en me regardant.",
                      "Por yerro. Sin querer. Tú te llevaste mi empanada a propósito, con las dos manos, mirándome a los ojos.")),
 ('d2', 'c30_f', 'D', ("Can I at least keep the crust?", "Je peux au moins garder la croûte ?", "¿Por lo menos me quedo con la orilla?")),
 ('b4', 'c30_e', 'B', ("The usher will escort you out.", "Le placier va te raccompagner.", "El ujier te va a acompañar a la salida.")),
], ('Numbers thirty-five and thirty-six', 'Nombres trente-cinq et trente-six', 'Números treinta y cinco y treinta y seis'), {
 'c30_a': B("running down a church aisle with her arms out and her gele tilted, shouting", "in a church sanctuary"),
 'c30_b': D("clinging to a church altar rail with one arm, clutching a golden meat pie, panting", "in a church sanctuary"),
 'c30_c': B("standing at the altar rail with her arms folded, catching her breath, unimpressed", "in a church sanctuary"),
 'c30_d': "a man running up a road toward an ancient walled city of refuge on a hill, elders waiting at the open gate" + VBIB,
 'c30_e': B("holding out her hand palm up, demanding, eyebrows raised", "in a church sanctuary"),
 'c30_f': D("holding out half a meat pie with puppy eyes, crumbs on his chin", "in a church sanctuary"),
})

COM(31, ('Long Enough', 'Assez longtemps', 'Bastante tiempo'), [
 ('d1', 'c31_a', 'D', ("Auntie, it's January. It's cold. Stay in bed. Learn to drive next year. You've been saying next year for twelve years. What's one more?",
                      "Tantie, c'est janvier. Il fait froid. Reste au lit. Apprends à conduire l'année prochaine. Tu dis l'année prochaine depuis douze ans. Une de plus, qu'est-ce que ça change ?",
                      "Tía, es enero. Hace frío. Quédate en la cama. Aprende a manejar el año que viene. Llevas doce años diciendo el año que viene. ¿Qué es uno más?")),
 ('b1', 'c31_b', 'B', ("Twelve years. Israel went around the same mountain for forty. And God said...", "Douze ans. Israël a tourné autour de la même montagne pendant quarante ans. Et Dieu a dit...",
                      "Doce años. Israel le dio vueltas al mismo monte por cuarenta. Y Dios dijo...")),
 ('v1', 'c31_c', 'N', 'V:Deuteronomy 1:6'),
 ('b2', 'c31_d', 'B', ("Driving school. Nine A.M. I already paid.", "Auto-école. Neuf heures. J'ai déjà payé.", "Escuela de manejo. Nueve de la mañana. Ya pagué.")),
 ('d2', 'c31_e', 'D', ("God help the other drivers.", "Que Dieu protège les autres conducteurs.", "Que Dios ayude a los otros conductores.")),
 ('b3', 'c31_f', 'B', ("He will. Seat belt on. You're riding with me.", "Il le fera. Ceinture. Tu montes avec moi.", "Lo hará. Ponte el cinturón. Vienes conmigo.")),
], ('Deuteronomy one and two', 'Deutéronome un et deux', 'Deuteronomio uno y dos'), {
 'c31_a': D("tucking a thick blanket around a bed and fluffing a pillow invitingly with a sly smile", "in a cozy bedroom on a snowy morning"),
 'c31_b': B("sitting up in bed in a satin bonnet throwing off the blanket with determination", "in a cozy bedroom on a snowy morning"),
 'c31_c': "the people of Israel breaking camp and moving away from a great mountain, tents being rolled up, Moses leading" + VBIB,
 'c31_d': B("holding up a driving school receipt proudly, wearing a coat over her ankara dress", "in a cozy bedroom on a snowy morning"),
 'c31_e': D("covering his eyes with both hands in dread", "in a cozy bedroom on a snowy morning"),
 'c31_f': B("gripping the steering wheel of a driving school car with a big confident grin, a student driver sign on the dash", "inside a small car on a quiet snowy street"),
})

COM(32, ('He Shall Fight', 'Il combattra', 'Él peleará'), [
 ('d1', 'c32_a', 'D', ("Arm wrestle. Right now. You and me. If I win, you skip prayer meeting for a month.",
                      "Bras de fer. Tout de suite. Toi et moi. Si je gagne, tu sautes la réunion de prière pendant un mois.",
                      "Pulseadas. Ahora mismo. Tú y yo. Si gano, faltas a la reunión de oración un mes.")),
 ('b1', 'c32_b', 'B', ("Me? Fight you? I'm sixty-five with arthritis.", "Moi ? Me battre contre toi ? J'ai soixante-cinq ans et de l'arthrite.", "¿Yo? ¿Pelear contigo? Tengo sesenta y cinco años y artritis.")),
 ('v1', 'c32_c', 'N', 'V:Deuteronomy 3:22'),
 ('b2', 'c32_d', 'B', ("So I'll put my elbow on the table. And the Lord will put His.", "Alors je pose mon coude sur la table. Et l'Éternel pose le sien.",
                      "Así que yo pongo mi codo en la mesa. Y el Señor pone el suyo.")),
 ('d2', 'c32_e', 'D', ("Why is your arm so heavy? Why is it HOT?", "Pourquoi ton bras est si lourd ? Pourquoi il est BRÛLANT ?", "¿Por qué tu brazo pesa tanto? ¿Por qué está CALIENTE?")),
 ('b3', 'c32_f', 'B', ("Prayer meeting. Tuesday. Seven. Bring a chair.", "Réunion de prière. Mardi. Dix-neuf heures. Apporte une chaise.", "Reunión de oración. Martes. Siete. Trae una silla.")),
], ('Deuteronomy three and four', 'Deutéronome trois et quatre', 'Deuteronomio tres y cuatro'), {
 'c32_a': D("planting his elbow on a kitchen table, rolling up his sleeve with a cocky grin, ready to arm wrestle", "in a home kitchen"),
 'c32_b': B("pointing at herself in disbelief, holding her elbow", "in a home kitchen"),
 'c32_c': "Joshua standing with a spear before the army of Israel as Moses points toward the giant kings' fortified cities, courage on their faces" + VBIB,
 'c32_d': B("calmly resting her elbow on a kitchen table, hand open, eyes closed, smiling peacefully", "in a home kitchen"),
 'c32_e': D("straining and sweating with his arm being pushed down to a kitchen table, horns smoking", "in a home kitchen"),
 'c32_f': B("dusting off her hands with a satisfied smile", "in a home kitchen"),
})

COM(33, ('Teach Them', 'Enseigne-les', 'Enséñalas'), [
 ('d1', 'c33_a', 'D', ("Auntie, your grandchildren are learning the new TikTok dance. Twelve million views. Don't interrupt. Culture is culture.",
                      "Tantie, tes petits-enfants apprennent la nouvelle danse TikTok. Douze millions de vues. Ne les dérange pas. La culture, c'est la culture.",
                      "Tía, tus nietos están aprendiendo el baile nuevo de TikTok. Doce millones de vistas. No los interrumpas. La cultura es la cultura.")),
 ('b1', 'c33_b', 'B', ("Oh, they can dance. But Deuteronomy six says teach them when you sit, when you walk, when you lie down, and when you rise up.",
                      "Oh, ils peuvent danser. Mais Deutéronome six dit : enseigne-les quand tu es assis, quand tu marches, quand tu te couches et quand tu te lèves.",
                      "Ah, sí pueden bailar. Pero Deuteronomio seis dice que las enseñes cuando estés sentado, cuando andes, cuando te acuestes y cuando te levantes.")),
 ('v1', 'c33_c', 'N', 'V:Deuteronomy 6:7'),
 ('b2', 'c33_d', 'B', ("So we're dancing. Psalm twenty-three. Step left, the Lord is my shepherd. Step right, I shall not want. Spin!",
                      "Alors on danse. Psaume vingt-trois. Pas à gauche, l'Éternel est mon berger. Pas à droite, je ne manquerai de rien. On tourne !",
                      "Así que vamos a bailar. Salmo veintitrés. Paso a la izquierda, Jehová es mi pastor. Paso a la derecha, nada me faltará. ¡Vuelta!")),
 ('d2', 'c33_e', 'D', ("Why is it catchy? Why is it stuck in MY head?", "Pourquoi c'est entraînant ? Pourquoi ça me reste dans la tête, à MOI ?", "¿Por qué es pegajoso? ¿Por qué se me quedó a MÍ en la cabeza?")),
], ('Deuteronomy five to seven', 'Deutéronome cinq à sept', 'Deuteronomio cinco al siete'), {
 'c33_a': D("holding up a smartphone filming, nodding along to music with a smug face", "in a bright family living room"),
 'c33_b': B("raising one finger to interrupt, smiling, holding a Bible", "in a bright family living room"),
 'c33_c': "an Israelite grandmother teaching scripture to her grandchildren as they walk along a path in the evening, the children repeating after her" + VBIB,
 'c33_d': B("dancing joyfully with arms out mid-spin, her gele bouncing", "in a bright family living room"),
 'c33_e': D("unwillingly bobbing his head and tapping his foot with a horrified face", "in a bright family living room"),
})

COM(34, ('Bread Alone', 'Pas seulement de pain', 'No solo de pan'), [
 ('d1', 'c34_a', 'D', ("Smell that, Auntie? Fresh agege bread. Soft. Warm. With butter. Your fast ends at six. It's only two. Nobody will know.",
                      "Tu sens ça, Tantie ? Du pain agege tout frais. Moelleux. Chaud. Avec du beurre. Ton jeûne finit à dix-huit heures. Il n'est que quatorze heures. Personne ne saura.",
                      "¿Hueles eso, Tía? Pan agege recién hecho. Suave. Calientito. Con mantequilla. Tu ayuno termina a las seis. Apenas son las dos. Nadie se va a enterar.")),
 ('b1', 'c34_b', 'B', ("You tried this already. In the wilderness. With Jesus. Stones into bread.", "Tu as déjà essayé ça. Dans le désert. Avec Jésus. Des pierres en pain.",
                      "Ya intentaste esto. En el desierto. Con Jesús. Piedras en pan.")),
 ('b2', 'c34_c', 'B', ("And He answered you with Deuteronomy eight. So I'll answer you the same way.", "Et il t'a répondu avec Deutéronome huit. Alors je te réponds pareil.",
                      "Y Él te respondió con Deuteronomio ocho. Así que yo te respondo igual.")),
 ('v1', 'c34_d', 'N', 'V:Deuteronomy 8:3'),
 ('d2', 'c34_e', 'D', ("Fine. I'll eat it myself.", "D'accord. Je vais le manger moi-même.", "Está bien. Me lo como yo.")),
 ('b3', 'c34_f', 'B', ("Six o'clock. That bread is mine. Don't touch the butter.", "Dix-huit heures. Ce pain est à moi. Ne touche pas au beurre.", "A las seis. Ese pan es mío. No toques la mantequilla.")),
], ('Deuteronomy eight to ten', 'Deutéronome huit à dix', 'Deuteronomio ocho al diez'), {
 'c34_a': D("waving a big soft loaf of bread under someone's nose with a tempting grin", "in a sunny kitchen"),
 'c34_b': B("sitting at a kitchen table with her eyes shut and her Bible open, holding up one hand to block", "in a sunny kitchen"),
 'c34_c': B("tapping her open Bible with a confident smile", "in a sunny kitchen"),
 'c34_d': "Israelites in the wilderness at dawn gathering white manna from the ground into baskets, a gentle golden sunrise" + VBIB,
 'c34_e': D("opening his mouth wide to bite a big loaf of bread", "in a sunny kitchen"),
 'c34_f': B("snatching a loaf of bread back with a fierce look, pointing at a butter dish", "in a sunny kitchen"),
})

COM(35, ('Write It on the Gate', 'Écris-le sur le portail', 'Escríbelo en la puerta'), [
 ('d1', 'c35_a', 'D', ("Auntie, what are you painting on your gate? The neighbors will talk.", "Tantie, qu'est-ce que tu peins sur ton portail ? Les voisins vont jaser.",
                      "Tía, ¿qué estás pintando en tu portón? Los vecinos van a hablar.")),
 ('b1', 'c35_b', 'B', ("Let them talk. Let them read too.", "Qu'ils jasent. Et qu'ils lisent aussi.", "Que hablen. Y que lean también.")),
 ('v1', 'c35_c', 'N', 'V:Deuteronomy 11:20'),
 ('b2', 'c35_d', 'B', ("As for me and my house, we will serve the Lord. In gold paint. Big letters. So you can read it from the road.",
                      "Moi et ma maison, nous servirons l'Éternel. En peinture dorée. En grosses lettres. Pour que tu puisses le lire depuis la route.",
                      "Yo y mi casa serviremos a Jehová. Con pintura dorada. Letras grandes. Para que lo puedas leer desde la calle.")),
 ('d2', 'c35_e', 'D', ("I can't come in. Why can't I come in?", "Je ne peux pas entrer. Pourquoi je ne peux pas entrer ?", "No puedo entrar. ¿Por qué no puedo entrar?")),
 ('b3', 'c35_f', 'B', ("Because the gate is written on. And so is my heart. See you next season.", "Parce que le portail est écrit. Et mon cœur aussi. À la saison prochaine.",
                      "Porque la puerta está escrita. Y mi corazón también. Nos vemos la próxima temporada.")),
], ('Deuteronomy eleven to thirteen', 'Deutéronome onze à treize', 'Deuteronomio once al trece'), {
 'c35_a': D("peeking over a metal compound gate with a suspicious face", "outside a Lagos house on a sunny day"),
 'c35_b': B("holding a paintbrush and a can of gold paint in front of a tall black metal gate, smiling", "outside a Lagos house on a sunny day"),
 'c35_c': "an Israelite man painting on the wooden doorposts of his house with a brush while his family watches in morning light" + VBIB,
 'c35_d': B("stepping back proudly from a black gate with fresh gold brush strokes, paintbrush raised like a sword", "outside a Lagos house on a sunny day"),
 'c35_e': D("pushing against an invisible wall in front of a black gate with gold paint, straining", "outside a Lagos house on a sunny day"),
 'c35_f': B("waving goodbye from behind her gold-painted gate with a big grin", "outside a Lagos house on a sunny day"),
})

# ---------------- The Broken Hedge, Season 5: Mama Nkechi, The Widow's Portion ----------------
BIL1 = "a stern Nigerian man in his sixties with a gray beard, wearing a brown kaftan and a black fila cap"
BIL2 = "a heavyset Nigerian man in his late fifties with a bald head, wearing a cream agbada"
GREED = "a dark shadowy figure made of black smoke with faint ember eyes and long grasping fingers, hovering over a land document"
HT5 = {29: ('Thorns in Your Sides', 'Des épines dans vos côtés', 'Espinas en vuestros costados'),
       30: ('The Inheritance of the Fathers', "L'héritage des pères", 'La herencia de los padres'),
       31: ('The Judgment Is God\'s', 'Le jugement est à Dieu', 'El juicio es de Dios'),
       32: ('Teach Thy Sons\' Sons', 'Enseigne les fils de tes fils', 'Enséñalas a los hijos de tus hijos'),
       33: ('The Faithful God', 'Le Dieu fidèle', 'El Dios fiel'),
       34: ('The Judgment of the Widow', 'Le droit de la veuve', 'El derecho de la viuda'),
       35: ('My House', 'Ma maison', 'Mi casa')}
def TH(n):
    t = HT5[n]; k = n - 28
    return ('n0', None, 'N', (f"The Broken Hedge. Season five. Episode {NUM[k-1]}. {t[0]}.", f"La haie brisée. Saison cinq. Épisode {NFR[k-1]}. {t[1]}.",
                              f"El vallado roto. Temporada cinco. Episodio {NES[k-1]}. {t[2]}."))
def CH(n):
    if n == 35:
        return ('n9', None, 'N', ("The Broken Hedge will return. Comment Received if God has defended you. And read along every day, free, on Community Covenant.",
                                  "La haie brisée reviendra. Commente Reçu si Dieu t'a défendu. Et lis avec nous chaque jour, gratuitement, sur Community Covenant.",
                                  "El vallado roto volverá. Comenta Recibido si Dios te ha defendido. Y lee con nosotros cada día, gratis, en Community Covenant."))
    t = HT5[n + 1]
    return ('n9', None, 'N', (f"Tomorrow, on The Broken Hedge: {t[0]}. Comment Received if you are crying out for mercy over your family. And read along every day, free, on Community Covenant.",
                              f"Demain, dans La haie brisée : {t[1]}. Commente Reçu si tu cries miséricorde pour ta famille. Et lis avec nous chaque jour, gratuitement, sur Community Covenant.",
                              f"Mañana, en El vallado roto: {t[2]}. Comenta Recibido si clamas por misericordia por tu familia. Y lee con nosotros cada día, gratis, en Community Covenant."))
def HED(n, rows, shots):
    ep(f'hed{n}', 'hed', n, HT5[n], [TH(n), *rows, CH(n)], shots)

HED(29, [
 ('n1', 'h29_a', 'N', ("Mama Nkechi had prayed for everyone's hedge. Her son's. Her grandson's. Even Amaka's father's. But no one was watching hers.",
                      "Maman Nkechi avait prié pour la haie de tout le monde. Celle de son fils. Celle de son petit-fils. Même celle du père d'Amaka. Mais personne ne veillait sur la sienne.",
                      "Mamá Nkechi había orado por el vallado de todos. El de su hijo. El de su nieto. Hasta el del padre de Amaka. Pero nadie cuidaba el suyo.")),
 ('n2', 'h29_b', 'N', ("On a Monday morning, two men stood at her gate. Her late husband's brothers. Uncle Obiora and Uncle Ikenna. They had not visited in eleven years.",
                      "Un lundi matin, deux hommes se tenaient à son portail. Les frères de son défunt mari. Oncle Obiora et Oncle Ikenna. Ils n'étaient pas venus depuis onze ans.",
                      "Un lunes en la mañana, dos hombres estaban en su portón. Los hermanos de su difunto esposo. El tío Obiora y el tío Ikenna. No la habían visitado en once años.")),
 ('n3', 'h29_c', 'N', ("They did not come to greet her. They came with a paper. Our brother's house belongs to the family. A widow cannot own it. You have ninety days.",
                      "Ils ne venaient pas la saluer. Ils venaient avec un papier. La maison de notre frère appartient à la famille. Une veuve ne peut pas la posséder. Tu as quatre-vingt-dix jours.",
                      "No vinieron a saludarla. Vinieron con un papel. La casa de nuestro hermano le pertenece a la familia. Una viuda no puede ser dueña. Tienes noventa días.")),
 ('n4', 'h29_d', 'N', ("For years she had let their small insults go. A remark at the funeral. A cold shoulder at Christmas. In tonight's Cover to Cover, God warned what happens when you let things remain.",
                      "Pendant des années, elle avait laissé passer leurs petites insultes. Une remarque à l'enterrement. Une froideur à Noël. Dans le Cover to Cover de ce soir, Dieu a averti de ce qui arrive quand on laisse les choses rester.",
                      "Por años había dejado pasar sus pequeños insultos. Un comentario en el funeral. Un desaire en Navidad. En el Cover to Cover de esta noche, Dios advirtió lo que pasa cuando dejas que las cosas se queden.")),
 ('v1', 'h29_e', 'N', 'V:Numbers 33:55'),
 ('n5', 'h29_f', 'N', ("In the unseen, something with long fingers had followed the brothers through the gate. It sat on the paper in Mama's hands. And it was hungry for the house.",
                      "Dans l'invisible, quelque chose aux longs doigts avait suivi les frères par le portail. Il était posé sur le papier dans les mains de Maman. Et il avait faim de la maison.",
                      "En lo invisible, algo con dedos largos había seguido a los hermanos por el portón. Estaba sentado sobre el papel en las manos de Mamá. Y tenía hambre de la casa.")),
 ('m1', 'h29_g', 'M', ("Lord, I have stood in the gap for everyone. Now I am the one in the gap. Stand for me.",
                      "Seigneur, je me suis tenue à la brèche pour tout le monde. Maintenant, c'est moi qui suis dans la brèche. Tiens-toi pour moi.",
                      "Señor, me he parado en la brecha por todos. Ahora soy yo la que está en la brecha. Párate por mí.")),
], {
 'h29_a': f"{MAMA} watering potted plants in the small courtyard of her modest Lagos house in the morning, peaceful" + DRAMA,
 'h29_b': f"{BIL1} and {BIL2} standing at a black metal compound gate in Lagos, unsmiling, morning light" + DRAMA,
 'h29_c': f"{MAMA} holding a typed document with an official stamp, her hands trembling, two stern men in front of her at her gate" + DRAMA,
 'h29_d': f"{MAMA} sitting alone on her front step holding a folded paper, looking at an old framed wedding photo, sad" + DRAMA,
 'h29_e': "the camp of Israel on the plains of Moab, Moses pointing toward Canaan in warning, thorny bushes in the foreground" + VBIB,
 'h29_f': f"{GREED}, sitting on a paper in an old woman's hands in a small Lagos courtyard" + VUNSEEN,
 'h29_g': f"{MAMA} kneeling beside her bed with her oil lamp, both hands lifted, face full of tears and resolve" + DRAMA,
})

HED(30, [
 ('n1', 'h30_a', 'N', ("Previously, her late husband's brothers came to take Mama Nkechi's house. Ninety days.",
                      "Précédemment, les frères de son défunt mari sont venus prendre la maison de Maman Nkechi. Quatre-vingt-dix jours.",
                      "Anteriormente, los hermanos de su difunto esposo llegaron a quitarle la casa a Mamá Nkechi. Noventa días.")),
 ('n2', 'h30_b', 'N', ("Emeka was furious. He wanted to drive to the village and shout. Ada stopped him at the door. She said, That's how your father's family fights. That's not how we fight.",
                      "Emeka était furieux. Il voulait aller au village et crier. Ada l'a arrêté à la porte. Elle a dit : C'est comme ça que la famille de ton père se bat. Ce n'est pas comme ça que nous nous battons.",
                      "Emeka estaba furioso. Quería manejar al pueblo y gritar. Ada lo detuvo en la puerta. Le dijo: Así pelea la familia de tu papá. Así no peleamos nosotros.")),
 ('n3', 'h30_c', 'N', ("In tonight's Cover to Cover, the daughters of Zelophehad came back to Moses about their father's land. And God protected the inheritance so it would not be carried away.",
                      "Dans le Cover to Cover de ce soir, les filles de Tselophchad sont revenues voir Moïse au sujet de la terre de leur père. Et Dieu a protégé l'héritage pour qu'il ne soit pas emporté.",
                      "En el Cover to Cover de esta noche, las hijas de Zelofehad volvieron con Moisés por la tierra de su padre. Y Dios protegió la herencia para que no se la llevaran.")),
 ('v1', 'h30_c', 'N', 'V:Numbers 36:7'),
 ('n4', 'h30_d', 'N', ("Chidi called from Abuja. Amaka was on the line too. She said, Mama, my uncle is a lawyer in Lagos. He handles widows' cases. He's already looking at your papers.",
                      "Chidi a appelé d'Abuja. Amaka était aussi en ligne. Elle a dit : Maman, mon oncle est avocat à Lagos. Il s'occupe des affaires de veuves. Il regarde déjà tes papiers.",
                      "Chidi llamó desde Abuya. Amaka también estaba en la llamada. Dijo: Mamá, mi tío es abogado en Lagos. Lleva casos de viudas. Ya está revisando tus papeles.")),
 ('m1', 'h30_e', 'M', ("The girl I prayed for at three in the morning is now praying for me. God, You do not waste anything.",
                      "La fille pour qui j'ai prié à trois heures du matin prie maintenant pour moi. Dieu, tu ne gaspilles rien.",
                      "La muchacha por la que oré a las tres de la mañana ahora ora por mí. Dios, Tú no desperdicias nada.")),
 ('n5', 'h30_f', 'N', ("In the unseen, the long-fingered thing still sat on the document. But now there were hands laid on it too. Many hands.",
                      "Dans l'invisible, la chose aux longs doigts était toujours posée sur le document. Mais maintenant, des mains y étaient posées aussi. Beaucoup de mains.",
                      "En lo invisible, la cosa de dedos largos seguía sentada sobre el documento. Pero ahora también había manos puestas encima. Muchas manos.")),
], {
 'h30_a': f"{GREED}, perched on a stamped document on a small table in a dim Lagos living room" + VUNSEEN,
 'h30_b': f"{ADA} holding her husband back at a front door with both hands on his chest, {EMEKA} angry with car keys in hand" + DRAMA,
 'h30_c': "five Israelite sisters in robes and veils standing before Moses and the elders again, an elder holding a scroll of tribal land boundaries" + VBIB,
 'h30_d': f"{CHIDI} and {AMAKA} sitting together on a couch in an Abuja apartment on a speakerphone call, Amaka speaking earnestly" + DRAMA,
 'h30_e': f"{MAMA} on an old mobile phone in her living room, her other hand pressed to her heart, smiling through tears" + DRAMA,
 'h30_f': "many glowing hands laid on top of a stamped document on a table, a smoky creature with long fingers recoiling" + VUNSEEN,
})

HED(31, [
 ('n1', 'h31_a', 'N', ("Previously, Amaka found Mama Nkechi a lawyer. The girl she once prayed for was now praying for her.",
                      "Précédemment, Amaka a trouvé un avocat pour Maman Nkechi. La fille pour qui elle priait priait maintenant pour elle.",
                      "Anteriormente, Amaka le consiguió un abogado a Mamá Nkechi. La muchacha por la que oraba ahora oraba por ella.")),
 ('n2', 'h31_b', 'N', ("The family meeting was set for Saturday. In the village. All the elders. Twenty men. And one widow in a blue wrapper.",
                      "La réunion de famille était fixée à samedi. Au village. Tous les anciens. Vingt hommes. Et une veuve en pagne bleu.",
                      "La reunión familiar quedó para el sábado. En el pueblo. Todos los ancianos. Veinte hombres. Y una viuda con un wrapper azul.")),
 ('n3', 'h31_c', 'N', ("Uncle Obiora spoke first. Loudly. Our custom says the house returns to the brothers. Everyone nodded. In the unseen, Greed smiled.",
                      "Oncle Obiora a parlé le premier. Fort. Notre coutume dit que la maison revient aux frères. Tout le monde a hoché la tête. Dans l'invisible, la Convoitise a souri.",
                      "El tío Obiora habló primero. Fuerte. Nuestra costumbre dice que la casa regresa a los hermanos. Todos asintieron. En lo invisible, la Codicia sonrió.")),
 ('n4', 'h31_d', 'N', ("In tonight's Cover to Cover, Moses told the judges of Israel how to judge. Small and great the same. Without fear.",
                      "Dans le Cover to Cover de ce soir, Moïse a dit aux juges d'Israël comment juger. Le petit et le grand de la même manière. Sans crainte.",
                      "En el Cover to Cover de esta noche, Moisés les dijo a los jueces de Israel cómo juzgar. Al pequeño y al grande por igual. Sin temor.")),
 ('v1', 'h31_d', 'N', 'V:Deuteronomy 1:17'),
 ('m1', 'h31_e', 'M', ("My fathers, I did not come to fight. I came to tell you what your brother told me before he died. And then I will let God judge.",
                      "Mes pères, je ne suis pas venue me battre. Je suis venue vous dire ce que votre frère m'a dit avant de mourir. Et ensuite je laisserai Dieu juger.",
                      "Padres míos, no vine a pelear. Vine a decirles lo que su hermano me dijo antes de morir. Y luego dejaré que Dios juzgue.")),
 ('n5', 'h31_f', 'N', ("She told them. He built the house with her money from selling fabric for twenty years. He said, Nkechi, this is yours. But she had no paper to prove it. Only his words. The elders said they would decide in two weeks.",
                      "Elle le leur a dit. Il avait construit la maison avec l'argent qu'elle avait gagné en vendant du tissu pendant vingt ans. Il avait dit : Nkechi, c'est à toi. Mais elle n'avait aucun papier pour le prouver. Seulement ses paroles. Les anciens ont dit qu'ils décideraient dans deux semaines.",
                      "Se los dijo. Él construyó la casa con el dinero de ella, de veinte años vendiendo telas. Él le dijo: Nkechi, esto es tuyo. Pero ella no tenía ningún papel para probarlo. Solo sus palabras. Los ancianos dijeron que decidirían en dos semanas.")),
], {
 'h31_a': f"{AMAKA} sitting beside {MAMA} at a dining table, sorting through old papers and folders together" + DRAMA,
 'h31_b': f"twenty elderly Nigerian men in traditional caps and wrappers seated in a wide circle under a large tree in a village square, {MAMA} standing alone in a blue wrapper before them" + DRAMA,
 'h31_c': f"{BIL1} standing and speaking loudly with a raised hand in a village circle of elders, men nodding" + DRAMA,
 'h31_d': "Moses speaking to a group of appointed judges of Israel seated at the city gate, a poor man and a rich man standing before them" + VBIB,
 'h31_e': f"{MAMA} standing calm and dignified before a circle of village elders, one hand open, speaking softly" + DRAMA,
 'h31_f': f"close-up of {MAMA}'s face, eyes wet but steady, a village tree and elders blurred behind her" + DRAMA,
})

HED(32, [
 ('n1', 'h32_a', 'N', ("Previously, Mama Nkechi stood alone before twenty elders. She had only her husband's words. No paper.",
                      "Précédemment, Maman Nkechi s'est tenue seule devant vingt anciens. Elle n'avait que les paroles de son mari. Pas de papier.",
                      "Anteriormente, Mamá Nkechi se paró sola delante de veinte ancianos. Solo tenía las palabras de su esposo. Ningún papel.")),
 ('n2', 'h32_b', 'N', ("That Sunday, the whole family came to Mama's house for lunch. Emeka. Ada. The children. Chidi and Amaka on the video call. And Mama decided it was time.",
                      "Ce dimanche-là, toute la famille est venue déjeuner chez Maman. Emeka. Ada. Les enfants. Chidi et Amaka en appel vidéo. Et Maman a décidé que c'était le moment.",
                      "Ese domingo, toda la familia fue a almorzar a casa de Mamá. Emeka. Ada. Los niños. Chidi y Amaka por videollamada. Y Mamá decidió que era el momento.")),
 ('n3', 'h32_c', 'N', ("She told her grandchildren the story they had never heard. How she and their grandfather prayed under a mango tree for this house. How God provided brick by brick.",
                      "Elle a raconté à ses petits-enfants l'histoire qu'ils n'avaient jamais entendue. Comment elle et leur grand-père priaient sous un manguier pour cette maison. Comment Dieu avait pourvu brique après brique.",
                      "Les contó a sus nietos la historia que nunca habían oído. Cómo ella y su abuelo oraban bajo un árbol de mango por esta casa. Cómo Dios proveyó ladrillo por ladrillo.")),
 ('n4', 'h32_d', 'N', ("In tonight's Cover to Cover, Moses said, Do not forget what your eyes have seen. Tell your sons. And your sons' sons.",
                      "Dans le Cover to Cover de ce soir, Moïse a dit : N'oublie pas ce que tes yeux ont vu. Dis-le à tes fils. Et aux fils de tes fils.",
                      "En el Cover to Cover de esta noche, Moisés dijo: No olvides lo que tus ojos han visto. Cuéntaselo a tus hijos. Y a los hijos de tus hijos.")),
 ('v1', 'h32_d', 'N', 'V:Deuteronomy 4:9'),
 ('n5', 'h32_e', 'N', ("Her youngest granddaughter, Kosi, asked, Grandma, where is Grandpa's Bible? The big one? Mama hadn't opened it since the funeral. It was still on the top shelf of his wardrobe.",
                      "Sa plus jeune petite-fille, Kosi, a demandé : Grand-mère, où est la Bible de Grand-père ? La grande ? Maman ne l'avait pas ouverte depuis l'enterrement. Elle était toujours sur l'étagère du haut de son armoire.",
                      "Su nieta más pequeña, Kosi, preguntó: Abuela, ¿dónde está la Biblia del abuelo? ¿La grande? Mamá no la había abierto desde el funeral. Seguía en la repisa de arriba de su ropero.")),
 ('n6', 'h32_f', 'N', ("In the unseen, the angel who had guarded that house for thirty years turned his head toward the wardrobe.",
                      "Dans l'invisible, l'ange qui gardait cette maison depuis trente ans a tourné la tête vers l'armoire.",
                      "En lo invisible, el ángel que había guardado esa casa por treinta años volteó la cabeza hacia el ropero.")),
], {
 'h32_a': f"{MAMA} riding home alone in the back of a taxi through Lagos traffic at dusk, looking out the window" + DRAMA,
 'h32_b': f"a Nigerian family Sunday lunch around a table in a modest Lagos living room, {EMEKA}, {ADA}, three teenagers and {MAMA} at the head, a phone propped up on a video call" + DRAMA,
 'h32_c': f"{MAMA} telling a story with her hands to three grandchildren sitting close around her on a couch, all listening intently" + DRAMA,
 'h32_d': "an elderly Israelite grandmother telling a story to her grandchildren by a fire outside a tent at night, the children wide-eyed" + VBIB,
 'h32_e': "a young Nigerian girl about twelve with braided hair pointing up at an old wooden wardrobe, a large worn family Bible visible on the top shelf" + DRAMA,
 'h32_f': "a towering warrior angel in white and gold armor standing in a small Lagos bedroom, turning his head toward an old wooden wardrobe, soft golden light" + VUNSEEN,
})

HED(33, [
 ('n1', 'h33_a', 'N', ("Previously, Mama told her grandchildren the story of the house. And Kosi asked for Grandpa's big Bible.",
                      "Précédemment, Maman a raconté à ses petits-enfants l'histoire de la maison. Et Kosi a demandé la grande Bible de Grand-père.",
                      "Anteriormente, Mamá les contó a sus nietos la historia de la casa. Y Kosi pidió la Biblia grande del abuelo.")),
 ('n2', 'h33_b', 'N', ("Emeka lifted it down. Dust everywhere. And when Kosi opened the back cover, a brown envelope slid out onto the floor.",
                      "Emeka l'a descendue. De la poussière partout. Et quand Kosi a ouvert la couverture arrière, une enveloppe brune a glissé sur le sol.",
                      "Emeka la bajó. Polvo por todos lados. Y cuando Kosi abrió la contraportada, un sobre café se deslizó al piso.")),
 ('n3', 'h33_c', 'N', ("Inside, a deed of assignment. Signed. Stamped. Dated nineteen ninety-four. The house. In one name. Nkechi Okafor. And a note in his handwriting. So my brothers will not trouble you. I know them.",
                      "À l'intérieur, un acte de cession. Signé. Tamponné. Daté de mille neuf cent quatre-vingt-quatorze. La maison. À un seul nom. Nkechi Okafor. Et un mot de sa main. Pour que mes frères ne te tourmentent pas. Je les connais.",
                      "Adentro, una escritura de cesión. Firmada. Sellada. Fechada en mil novecientos noventa y cuatro. La casa. A un solo nombre. Nkechi Okafor. Y una nota con su letra. Para que mis hermanos no te molesten. Los conozco.")),
 ('n4', 'h33_d', 'N', ("Mama sat down on the bed and laughed and cried at the same time. Thirty years later, her husband was still standing in the gap for her.",
                      "Maman s'est assise sur le lit et a ri et pleuré en même temps. Trente ans plus tard, son mari se tenait encore à la brèche pour elle.",
                      "Mamá se sentó en la cama y rió y lloró al mismo tiempo. Treinta años después, su esposo seguía parado en la brecha por ella.")),
 ('n5', 'h33_e', 'N', ("In tonight's Cover to Cover, Moses said, Know this. God keeps His covenant. To a thousand generations.",
                      "Dans le Cover to Cover de ce soir, Moïse a dit : Sache-le. Dieu garde son alliance. Jusqu'à mille générations.",
                      "En el Cover to Cover de esta noche, Moisés dijo: Sepan esto. Dios guarda Su pacto. Hasta mil generaciones.")),
 ('v1', 'h33_e', 'N', 'V:Deuteronomy 7:9'),
 ('n6', 'h33_f', 'N', ("In the unseen, Greed let go of the document. Its long fingers were burning.",
                      "Dans l'invisible, la Convoitise a lâché le document. Ses longs doigts brûlaient.",
                      "En lo invisible, la Codicia soltó el documento. Sus dedos largos estaban ardiendo.")),
], {
 'h33_a': "a young Nigerian girl about twelve with braided hair standing on tiptoe in a small bedroom, reaching toward an old wardrobe" + DRAMA,
 'h33_b': f"{EMEKA} holding a huge dusty old leather family Bible while a young girl with braids opens the back cover and a brown envelope falls out, small Lagos bedroom" + DRAMA,
 'h33_c': f"close-up of old hands holding a yellowed stamped legal document and a handwritten note beside an open old Bible, warm light" + DRAMA,
 'h33_d': f"{MAMA} sitting on the edge of a bed laughing and crying at once, holding a yellowed document to her chest, her family around her" + DRAMA,
 'h33_e': "Moses holding up the stone tablets of the covenant before a vast multitude of Israel stretching to the horizon, rays of light" + VBIB,
 'h33_f': f"{GREED}, recoiling with smoking fingers from a glowing document" + VUNSEEN,
})

HED(34, [
 ('n1', 'h34_a', 'N', ("Previously, a deed fell out of Grandpa's Bible. The house was in Mama's name. Thirty years ago.",
                      "Précédemment, un acte est tombé de la Bible de Grand-père. La maison était au nom de Maman. Depuis trente ans.",
                      "Anteriormente, una escritura cayó de la Biblia del abuelo. La casa estaba a nombre de Mamá. Desde hace treinta años.")),
 ('n2', 'h34_b', 'N', ("Two weeks later, the elders gathered under the tree again. Amaka's uncle came in a suit and read the deed aloud. Every word. Then he passed it around the circle.",
                      "Deux semaines plus tard, les anciens se sont réunis à nouveau sous l'arbre. L'oncle d'Amaka est venu en costume et a lu l'acte à voix haute. Chaque mot. Puis il l'a fait passer dans le cercle.",
                      "Dos semanas después, los ancianos se reunieron otra vez bajo el árbol. El tío de Amaka llegó de traje y leyó la escritura en voz alta. Cada palabra. Luego la pasó por el círculo.")),
 ('n3', 'h34_c', 'N', ("The oldest elder, ninety-one, held the note in his trembling hand. He said, I knew your brother. This is his writing. The matter is finished. The house is hers.",
                      "Le plus âgé des anciens, quatre-vingt-onze ans, a tenu le mot dans sa main tremblante. Il a dit : J'ai connu votre frère. C'est son écriture. L'affaire est close. La maison est à elle.",
                      "El anciano mayor, de noventa y un años, sostuvo la nota en su mano temblorosa. Dijo: Conocí a su hermano. Esta es su letra. El asunto está terminado. La casa es de ella.")),
 ('n4', 'h34_d', 'N', ("In tonight's Cover to Cover, Moses described the God who stands up for the ones with no one to stand up for them.",
                      "Dans le Cover to Cover de ce soir, Moïse a décrit le Dieu qui prend la défense de ceux que personne ne défend.",
                      "En el Cover to Cover de esta noche, Moisés describió al Dios que se levanta por los que no tienen quién se levante por ellos.")),
 ('v1', 'h34_d', 'N', 'V:Deuteronomy 10:18'),
 ('n5', 'h34_e', 'N', ("Uncle Ikenna looked at the ground. Uncle Obiora stood up and walked away from the circle without a word.",
                      "Oncle Ikenna a baissé les yeux. Oncle Obiora s'est levé et a quitté le cercle sans un mot.",
                      "El tío Ikenna bajó la mirada. El tío Obiora se levantó y se alejó del círculo sin decir una palabra.")),
 ('m1', 'h34_f', 'M', ("Obiora. Wait. Come to my house on Sunday. I will cook the soup your brother loved. You are still family.",
                      "Obiora. Attends. Viens chez moi dimanche. Je préparerai la soupe que ton frère aimait. Tu fais toujours partie de la famille.",
                      "Obiora. Espera. Ven a mi casa el domingo. Cocinaré la sopa que le encantaba a tu hermano. Sigues siendo familia.")),
], {
 'h34_a': f"{MAMA} holding a yellowed deed carefully in both hands at a window, morning light" + DRAMA,
 'h34_b': "a Nigerian lawyer in a dark suit standing in the center of a circle of seated village elders under a big tree, reading aloud from a yellowed document" + DRAMA,
 'h34_c': "a very old frail Nigerian village elder with a white beard and walking stick holding a small handwritten note close to his eyes, other elders watching" + DRAMA,
 'h34_d': "Moses lifting up a poor widow and an orphan child at the city gate before the elders of Israel, compassionate light" + VBIB,
 'h34_e': f"{BIL1} rising and turning his back on a village circle, walking away down a red dirt path" + DRAMA,
 'h34_f': f"{MAMA} calling out with an open hand toward a man walking away down a red dirt path, her face gentle" + DRAMA,
})

HED(35, [
 ('n1', 'h35_a', 'N', ("Previously, the elders ruled the house belonged to Mama Nkechi. And she invited the brother who tried to take it to Sunday dinner.",
                      "Précédemment, les anciens ont décidé que la maison appartenait à Maman Nkechi. Et elle a invité à dîner dimanche le frère qui avait essayé de la prendre.",
                      "Anteriormente, los ancianos decidieron que la casa era de Mamá Nkechi. Y ella invitó a cenar el domingo al hermano que trató de quitársela.")),
 ('n2', 'h35_b', 'N', ("Everybody said he would not come. On Sunday at two o'clock, there was a knock on the gate. Uncle Obiora. Alone. Holding a bag of oranges.",
                      "Tout le monde disait qu'il ne viendrait pas. Dimanche à quatorze heures, on a frappé au portail. Oncle Obiora. Seul. Avec un sac d'oranges.",
                      "Todos decían que no iba a venir. El domingo a las dos, tocaron el portón. El tío Obiora. Solo. Con una bolsa de naranjas.")),
 ('n3', 'h35_c', 'N', ("He ate two plates of ofe onugbu. And then he cried. He said, My brother was a better man than me. I was jealous of him all my life.",
                      "Il a mangé deux assiettes d'ofe onugbu. Et puis il a pleuré. Il a dit : Mon frère était meilleur que moi. J'ai été jaloux de lui toute ma vie.",
                      "Se comió dos platos de ofe onugbu. Y luego lloró. Dijo: Mi hermano era mejor hombre que yo. Le tuve envidia toda mi vida.")),
 ('n4', 'h35_d', 'N', ("In tonight's Cover to Cover, God told Israel to write His words on the doorposts and on the gates. So the house would remember even when the people forgot.",
                      "Dans le Cover to Cover de ce soir, Dieu a dit à Israël d'écrire ses paroles sur les poteaux des portes et sur les portails. Pour que la maison se souvienne même quand les gens oublient.",
                      "En el Cover to Cover de esta noche, Dios le dijo a Israel que escribiera Sus palabras en los postes y en las puertas. Para que la casa recordara aun cuando la gente olvidara.")),
 ('v1', 'h35_d', 'N', 'V:Deuteronomy 11:20'),
 ('n5', 'h35_e', 'N', ("The next morning, Kosi and Chidi painted one verse on Mama's gate in blue. Joshua twenty-four fifteen. As for me and my house. The same verse Grandpa wrote on the envelope.",
                      "Le lendemain matin, Kosi et Chidi ont peint un verset sur le portail de Maman, en bleu. Josué vingt-quatre, quinze. Moi et ma maison. Le même verset que Grand-père avait écrit sur l'enveloppe.",
                      "A la mañana siguiente, Kosi y Chidi pintaron un versículo en el portón de Mamá, en azul. Josué veinticuatro quince. Yo y mi casa. El mismo versículo que el abuelo escribió en el sobre.")),
 ('n6', 'h35_f', 'N', ("In the unseen, the gate was no longer just metal. It was a hedge. And the thing with long fingers never came back.",
                      "Dans l'invisible, le portail n'était plus seulement du métal. C'était une haie. Et la chose aux longs doigts n'est jamais revenue.",
                      "En lo invisible, el portón ya no era solo metal. Era un vallado. Y la cosa de dedos largos nunca regresó.")),
 ('m1', 'h35_g', 'M', ("I stood in the gap for all of them. And God stood in the gap for me. Thank You, Father. It's already done.",
                      "Je me suis tenue à la brèche pour eux tous. Et Dieu s'est tenu à la brèche pour moi. Merci, Père. C'est déjà fait.",
                      "Me paré en la brecha por todos ellos. Y Dios se paró en la brecha por mí. Gracias, Padre. Ya está hecho.")),
], {
 'h35_a': f"{MAMA} stirring a big pot of soup in her small Lagos kitchen, humming" + DRAMA,
 'h35_b': f"{BIL1} standing alone at a black metal gate holding a plastic bag of oranges, looking humble, {MAMA} opening the gate" + DRAMA,
 'h35_c': f"{BIL1} weeping at a small dining table over an empty plate, {MAMA} sitting beside him with her hand on his arm" + DRAMA,
 'h35_d': "an Israelite family painting on the wooden doorposts and gate of their house in morning light, children holding the paint" + VBIB,
 'h35_e': f"{CHIDI} and a young girl with braids painting blue brush strokes on a black metal compound gate in Lagos, laughing, morning sun" + DRAMA,
 'h35_f': "a Lagos compound gate glowing with golden light in the unseen realm, a living hedge of light growing around the whole house" + VUNSEEN,
 'h35_g': f"{MAMA} standing at her gate at sunset with her hands lifted, smiling peacefully, her family behind her" + DRAMA,
})

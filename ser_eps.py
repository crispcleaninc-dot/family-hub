"""Two vertical Short series tied to Cover to Cover Days 29-35 (Dec 20-26, 2026), in English, French and Spanish.
com1-7  Auntie Bisi vs. the Devil (comedy)
hed1-7  The Broken Hedge (drama: cry out for mercy)
Rows: (id, shot, speaker, (en, fr, es)) or (id, shot, speaker, 'V:<KJV ref>') or ('t0',) title card.
Speaker N = narrator (her F5 voice in English). Others are character voices."""

BISI = "a heavyset Nigerian auntie in her sixties wearing a bright orange and purple ankara wrapper dress and a tall matching gele headwrap, reading glasses low on her nose"
DEVIL = "the devil as a smooth deceiver, a polished bald dark-skinned man with a neatly trimmed black beard, two short black ram horns curling back from his temples, a sleek black tailored suit with a blood-red pocket square, cold calm eyes and a quiet smug expression"
FUN = ", warm lighting, lighthearted comedic moment, cinematic film still, photorealistic, highly detailed, vertical 9:16 composition, no text, no logos"
VBIB = ", ancient Israel in the wilderness around 1400 BC, long-sleeved robes, hands hidden in wide sleeves, epic biblical film still, photorealistic, highly detailed, vertical 9:16 composition, no text, no lettering, no logos, no wristwatch, no bracelet, no modern objects"
DRAMA = ", Lagos Nigeria, cinematic film still, moody dramatic lighting, photorealistic, highly detailed, vertical 9:16 composition, no text, no logos"
VUNSEEN = ", the unseen spiritual realm, dark blue and ember tones with shafts of golden light, cinematic film still, photorealistic, highly detailed, vertical 9:16 composition, no text, no logos"
EMEKA = "a Nigerian man in his early fifties with a short graying beard wearing a navy blue agbada"
ADA = "an elegant Nigerian woman in her late forties wearing a green ankara blouse and matching headwrap"
MAMA = "an elderly Nigerian grandmother in her seventies with short white hair wearing a simple white wrapper and blouse"
CHIDI = "a slim Nigerian young man about twenty wearing a plain white t-shirt"

E = {}
def ep(key, series, n, title, L, shots):
    E[key] = dict(series=series, n=n, title=title, L=L, shots=shots)

def CCOM(n, reading):
    en, fr, es = reading
    last = n == 7
    return ('n9', None, 'N', (
        f"Tonight in Cover to Cover, {en}. Comment Received if Auntie said it right. " + ("Auntie Bisi will be back." if last else "And follow for tomorrow's round."),
        f"Ce soir dans Cover to Cover, {fr}. Commente Reçu si Tantie a bien parlé. " + ("Tantie Bisi reviendra." if last else "Et abonne-toi pour la suite demain."),
        f"Esta noche en Cover to Cover, {es}. Comenta Recibido si la Tía lo dijo bien. " + ("La Tía Bisi volverá." if last else "Y síguenos para la próxima ronda mañana.")))
def TCOM(n, t):
    num = ['one', 'two', 'three', 'four', 'five', 'six', 'seven'][n - 1]
    nfr = ['un', 'deux', 'trois', 'quatre', 'cinq', 'six', 'sept'][n - 1]
    nes = ['uno', 'dos', 'tres', 'cuatro', 'cinco', 'seis', 'siete'][n - 1]
    return ('n0', None, 'N', (f"Auntie Bisi versus the Devil. Episode {num}. {t[0]}.",
                              f"Tantie Bisi contre le Diable. Épisode {nfr}. {t[1]}.",
                              f"La Tía Bisi contra el Diablo. Episodio {nes}. {t[2]}."))

# ------------------------------------------------------------------ AUNTIE BISI vs. THE DEVIL
T = ('The Faster God', 'Le dieu plus rapide', 'El dios más rápido')
ep('com1', 'com', 1, T, [
 TCOM(1, T),
 ('d1', 'c1_a', 'D', ("Good evening, Mama. You have been praying for that promotion for how long? Three years? Look. This one is gold. It answers in twenty-four hours.",
                      "Bonsoir, Maman. Ça fait combien de temps que tu pries pour cette promotion ? Trois ans ? Regarde. Celui-ci est en or. Il répond en vingt-quatre heures.",
                      "Buenas noches, Mamá. ¿Cuánto tiempo llevas orando por ese ascenso? ¿Tres años? Mira. Este es de oro. Responde en veinticuatro horas.")),
 ('b1', 'c1_b', 'B', ("Ehen? Twenty-four hours? Let me see it.", "Ehen ? Vingt-quatre heures ? Fais voir.", "¿Ah, sí? ¿Veinticuatro horas? A ver.")),
 ('b2', 'c1_b', 'B', ("This thing is hollow. Like your promises. Do you know what Moses did to the last one?",
                      "Ce truc est creux. Comme tes promesses. Tu sais ce que Moïse a fait au dernier ?",
                      "Esta cosa está hueca. Como tus promesas. ¿Sabes lo que Moisés le hizo al último?")),
 ('v1', 'c1_c', 'N', 'V:Exodus 32:20'),
 ('b3', 'c1_d', 'B', ("So sit down. I am making you tea.", "Alors assieds-toi. Je te prépare du thé.", "Así que siéntate. Te voy a preparar un té.")),
 ('d2', 'c1_d', 'D', ("Mama, please. I am not thirsty.", "Maman, s'il te plaît. Je n'ai pas soif.", "Mamá, por favor. No tengo sed.")),
 CCOM(1, ('Exodus thirty to thirty-two', 'Exode trente à trente-deux', 'Éxodo treinta al treinta y dos')),
], {
 'c1_a': f"{DEVIL} standing in a cozy Detroit kitchen at night holding out a small shiny gold calf statue toward the camera with a salesman smile" + FUN,
 'c1_b': f"{BISI} in her kitchen holding a small gold calf statue up to the light, squinting at it with deep suspicion, one eyebrow raised" + FUN,
 'c1_c': "Moses grinding a golden calf to powder and scattering it on water while Israelites watch at the foot of a mountain" + VBIB,
 'c1_d': f"{BISI} sweetly offering a teacup with gold dust floating in it to {DEVIL}, who leans far back in his chair horrified, kitchen table" + FUN,
})

T = ('The Shortcut', 'Le raccourci', 'El atajo')
ep('com2', 'com', 2, T, [
 TCOM(2, T),
 ('d1', 'c2_a', 'D', ("Mama, you are late for church. I know a shortcut. Just you and me. No need to wait for God.",
                      "Maman, tu es en retard pour l'église. Je connais un raccourci. Juste toi et moi. Pas besoin d'attendre Dieu.",
                      "Mamá, vas tarde a la iglesia. Conozco un atajo. Solo tú y yo. No hace falta esperar a Dios.")),
 ('b1', 'c2_b', 'B', ("Just you and me? You think I will move one step without Him? Let me tell you what Moses said.",
                      "Juste toi et moi ? Tu crois que je vais faire un seul pas sans Lui ? Écoute ce que Moïse a dit.",
                      "¿Solo tú y yo? ¿Crees que voy a dar un solo paso sin Él? Escucha lo que dijo Moisés.")),
 ('v1', 'c2_c', 'N', 'V:Exodus 33:15'),
 ('d2', 'c2_d', 'D', ("Fine. But why are you wearing sunglasses? It is night.", "D'accord. Mais pourquoi tu portes des lunettes de soleil ? Il fait nuit.", "Está bien. ¿Pero por qué llevas lentes de sol? Es de noche.")),
 ('b2', 'c2_d', 'B', ("I have been praying since five o'clock. My face is shining like Moses. I am protecting your eyes.",
                      "Je prie depuis cinq heures. Mon visage brille comme celui de Moïse. Je protège tes yeux.",
                      "Llevo orando desde las cinco. Mi cara brilla como la de Moisés. Estoy protegiendo tus ojos.")),
 ('d3', 'c2_d', 'D', ("Mama, it is too bright! It is too bright!", "Maman, c'est trop lumineux ! C'est trop lumineux !", "¡Mamá, brilla demasiado! ¡Brilla demasiado!")),
 CCOM(2, ('Exodus thirty-three and thirty-four', 'Exode trente-trois et trente-quatre', 'Éxodo treinta y tres y treinta y cuatro')),
], {
 'c2_a': f"{DEVIL} leaning on an old car at night outside a small Detroit house, holding up a folded paper map and winking" + FUN,
 'c2_b': f"{BISI} in a church dress standing in her front doorway holding a big Bible, one hand raised to stop someone, unimpressed expression" + FUN,
 'c2_c': "Moses coming down the mountain holding two blank smooth stone tablets with no writing, his face shining with radiant light" + VBIB,
 'c2_d': f"{BISI} wearing huge dark sunglasses with her face glowing softly, while {DEVIL} shields his eyes with both arms and stumbles backward, porch at night" + FUN,
})

T = ('More Than Enough', 'Plus que suffisant', 'Más que suficiente')
ep('com3', 'com', 3, T, [
 TCOM(3, T),
 ('d1', 'c3_a', 'D', ("Mama, don't put that money in the offering. They will just waste it. Keep it. Buy yourself a new gele.",
                      "Maman, ne mets pas cet argent dans l'offrande. Ils vont le gaspiller. Garde-le. Achète-toi un nouveau foulard.",
                      "Mamá, no pongas ese dinero en la ofrenda. Lo van a desperdiciar. Guárdalo. Cómprate un turbante nuevo.")),
 ('b1', 'c3_b', 'B', ("You want to talk about giving? Let me tell you how God's people gave.",
                      "Tu veux parler de donner ? Laisse-moi te dire comment le peuple de Dieu a donné.",
                      "¿Quieres hablar de dar? Déjame contarte cómo dio el pueblo de Dios.")),
 ('v1', 'c3_c', 'N', 'V:Exodus 36:6'),
 ('b2', 'c3_b', 'B', ("Moses had to beg them to stop. That is my target. When the pastor begs me to stop, then you can talk.",
                      "Moïse a dû les supplier d'arrêter. Voilà mon objectif. Quand le pasteur me suppliera d'arrêter, là tu pourras parler.",
                      "Moisés tuvo que rogarles que pararan. Esa es mi meta. Cuando el pastor me ruegue que pare, entonces hablas.")),
 ('d2', 'c3_d', 'D', ("Mama, nobody has ever been begged to stop giving.", "Maman, personne n'a jamais été supplié d'arrêter de donner.", "Mamá, a nadie le han rogado nunca que deje de dar.")),
 ('b3', 'c3_d', 'B', ("Then pray for me. I am about to be the first.", "Alors prie pour moi. Je vais être la première.", "Entonces ora por mí. Voy a ser la primera.")),
 CCOM(3, ('Exodus thirty-five to thirty-seven', 'Exode trente-cinq à trente-sept', 'Éxodo treinta y cinco al treinta y siete')),
], {
 'c3_a': f"{DEVIL} crouching behind a church pew whispering into the ear of {BISI}, who holds an offering envelope, Sunday service" + FUN,
 'c3_b': f"{BISI} turning around in a church pew wagging her finger sternly at someone behind her, other churchgoers trying not to laugh" + FUN,
 'c3_c': "Israelites joyfully carrying piles of gold, fine linen and wood to Moses, the heap overflowing, craftsmen raising their hands to stop them" + VBIB,
 'c3_d': f"{BISI} proudly dropping a very thick envelope into a church offering basket while {DEVIL} faints dramatically in the aisle behind her" + FUN,
})

T = ('Read My Forehead', 'Lis mon front', 'Lee mi frente')
ep('com4', 'com', 4, T, [
 TCOM(4, T),
 ('d1', 'c4_a', 'D', ("Mama, have you heard what Sister Funke's daughter did? Come, let me tell you. Just between us.",
                      "Maman, tu as entendu ce que la fille de Sœur Funke a fait ? Viens, je vais te raconter. Juste entre nous.",
                      "Mamá, ¿oíste lo que hizo la hija de la hermana Funke? Ven, te cuento. Solo entre nosotros.")),
 ('b1', 'c4_b', 'B', ("Stop there. Read my forehead.", "Arrête-toi là. Lis mon front.", "Para ahí. Lee mi frente.")),
 ('d2', 'c4_b', 'D', ("There is nothing on your forehead.", "Il n'y a rien sur ton front.", "No hay nada en tu frente.")),
 ('b2', 'c4_b', 'B', ("You cannot see it because you are not holy. The high priest wore it on his head. Listen.",
                      "Tu ne peux pas le voir parce que tu n'es pas saint. Le souverain sacrificateur le portait sur sa tête. Écoute.",
                      "No lo puedes ver porque no eres santo. El sumo sacerdote lo llevaba en la cabeza. Escucha.")),
 ('v1', 'c4_c', 'N', 'V:Exodus 39:30'),
 ('b3', 'c4_d', 'B', ("It is written on me too. No space for gossip. Go and tell your story to the wall.",
                      "C'est écrit sur moi aussi. Pas de place pour les commérages. Va raconter ton histoire au mur.",
                      "Está escrito en mí también. No hay lugar para chismes. Ve a contarle tu historia a la pared.")),
 ('d3', 'c4_d', 'D', ("Even the wall is saying holiness, Mama.", "Même le mur dit sainteté, Maman.", "Hasta la pared dice santidad, Mamá.")),
 CCOM(4, ('Exodus thirty-eight and thirty-nine', 'Exode trente-huit et trente-neuf', 'Éxodo treinta y ocho y treinta y nueve')),
], {
 'c4_a': f"{DEVIL} leaning over a backyard fence whispering eagerly toward {BISI}, who is hanging colorful laundry on a line, sunny day" + FUN,
 'c4_b': f"{BISI} pointing firmly at her own forehead with one finger, eyes wide and stern, backyard laundry line behind her" + FUN,
 'c4_c': "an Israelite high priest in white linen robes and a white turban with a plain shining gold plate tied on the front with a blue cord, standing before a tent of meeting" + VBIB,
 'c4_d': f"{DEVIL} standing alone facing a plain brick wall, talking to it sadly, while {BISI} walks away in the background laughing" + FUN,
})

T = ('The Cloud Has Not Moved', "La nuée n'a pas bougé", 'La nube no se ha movido')
ep('com5', 'com', 5, T, [
 TCOM(5, T),
 ('d1', 'c5_a', 'D', ("Mama, hurry! The big sale ends in one hour! Seventy percent off! Take your rent money and run!",
                      "Maman, vite ! Les grandes soldes finissent dans une heure ! Moins soixante-dix pour cent ! Prends l'argent du loyer et cours !",
                      "¡Mamá, apúrate! ¡La gran oferta termina en una hora! ¡Setenta por ciento de descuento! ¡Agarra el dinero de la renta y corre!")),
 ('b1', 'c5_b', 'B', ("Has the cloud moved?", "Est-ce que la nuée a bougé ?", "¿Se ha movido la nube?")),
 ('d2', 'c5_b', 'D', ("What cloud?", "Quelle nuée ?", "¿Qué nube?")),
 ('b2', 'c5_b', 'B', ("Israel did not move until the cloud moved. Listen.", "Israël ne bougeait pas tant que la nuée ne bougeait pas. Écoute.", "Israel no se movía hasta que la nube se movía. Escucha.")),
 ('v1', 'c5_c', 'N', 'V:Exodus 40:36-37'),
 ('b3', 'c5_d', 'B', ("The cloud has not moved. My rent money has not moved. And I am not moving.",
                      "La nuée n'a pas bougé. L'argent du loyer n'a pas bougé. Et moi, je ne bouge pas.",
                      "La nube no se ha movido. El dinero de la renta no se ha movido. Y yo no me muevo.")),
 ('d3', 'c5_d', 'D', ("Mama, the sale!", "Maman, les soldes !", "¡Mamá, la oferta!")),
 ('b4', 'c5_d', 'B', ("Let it end.", "Qu'elles finissent.", "Que se acabe.")),
 CCOM(5, ('Exodus forty and Leviticus one to three', 'Exode quarante et Lévitique un à trois', 'Éxodo cuarenta y Levítico uno al tres')),
], {
 'c5_a': f"{DEVIL} sweating and running toward the camera on a sidewalk holding a big blank bright red sign, shopping bags in his other hand" + FUN,
 'c5_b': f"{BISI} sitting calmly in a white plastic chair on her front porch with arms folded, completely unbothered, looking up at the sky" + FUN,
 'c5_c': "a great pillar of white cloud resting over the tabernacle tent in the middle of a vast Israelite desert camp" + VBIB,
 'c5_d': f"{DEVIL} on his knees pleading on a porch while {BISI} sits in a plastic chair sipping tea from a mug, ignoring him" + FUN,
})

T = ('Plus a Fifth', 'Plus un cinquième', 'Más una quinta parte')
ep('com6', 'com', 6, T, [
 TCOM(6, T),
 ('d1', 'c6_a', 'D', ("Mama, the cashier gave you twenty dollars extra. She didn't notice. Keep it. God is blessing you.",
                      "Maman, la caissière t'a rendu vingt dollars de trop. Elle n'a rien vu. Garde-les. Dieu te bénit.",
                      "Mamá, la cajera te dio veinte dólares de más. No se dio cuenta. Quédatelos. Dios te está bendiciendo.")),
 ('b1', 'c6_b', 'B', ("God is blessing me through a cashier's mistake? That is not a blessing. That is your handwriting.",
                      "Dieu me bénit par l'erreur d'une caissière ? Ce n'est pas une bénédiction. C'est ton écriture.",
                      "¿Dios me bendice con el error de una cajera? Eso no es bendición. Esa es tu letra.")),
 ('b2', 'c6_b', 'B', ("God said give it back. And add to it.", "Dieu a dit de le rendre. Et d'y ajouter.", "Dios dijo devuélvelo. Y añádele.")),
 ('v1', 'c6_c', 'N', 'V:Leviticus 6:5'),
 ('b3', 'c6_d', 'B', ("My daughter, here is your twenty dollars. And four more.", "Ma fille, voici tes vingt dollars. Et quatre de plus.", "Hija, aquí tienes tus veinte dólares. Y cuatro más.")),
 ('d2', 'c6_d', 'D', ("Four more? Why four more?", "Quatre de plus ? Pourquoi quatre de plus ?", "¿Cuatro más? ¿Por qué cuatro más?")),
 ('b4', 'c6_d', 'B', ("A fifth part. You know the verse. That is why you are sweating.", "Un cinquième. Tu connais le verset. C'est pour ça que tu transpires.", "La quinta parte. Tú conoces el versículo. Por eso estás sudando.")),
 CCOM(6, ('Leviticus four to six', 'Lévitique quatre à six', 'Levítico cuatro al seis')),
], {
 'c6_a': f"{DEVIL} peeking over the shoulder of {BISI} at a grocery store checkout as she counts paper money in her hand" + FUN,
 'c6_b': f"{BISI} giving a long sideways glare over her glasses at someone beside her, grocery store checkout" + FUN,
 'c6_c': "an Israelite man handing a bag of silver and a sheep back to his surprised neighbor outside a tent" + VBIB,
 'c6_d': f"{BISI} handing paper money back to a surprised young cashier across the counter, while {DEVIL} clutches his head in the background" + FUN,
})

T = ('The Hot Altar', "L'autel brûlant", 'El altar encendido')
ep('com7', 'com', 7, T, [
 TCOM(7, T),
 ('d1', 'c7_a', 'D', ("Mama, your prayers are cold. Nobody is listening. Go back to bed.", "Maman, tes prières sont froides. Personne n'écoute. Retourne te coucher.", "Mamá, tus oraciones están frías. Nadie te escucha. Vuelve a la cama.")),
 ('b1', 'c7_b', 'B', ("Cold? My prayers are cold? Aaron offered everything God commanded. And see what God did.",
                      "Froides ? Mes prières sont froides ? Aaron a offert tout ce que Dieu avait commandé. Et regarde ce que Dieu a fait.",
                      "¿Frías? ¿Mis oraciones están frías? Aarón ofreció todo lo que Dios mandó. Y mira lo que hizo Dios.")),
 ('v1', 'c7_c', 'N', 'V:Leviticus 9:24'),
 ('b2', 'c7_b', 'B', ("Sit close. Let me pray small.", "Approche-toi. Laisse-moi prier un peu.", "Acércate. Déjame orar un poquito.")),
 ('d2', 'c7_d', 'D', ("Mama! Mama! Something is burning!", "Maman ! Maman ! Quelque chose brûle !", "¡Mamá! ¡Mamá! ¡Algo se está quemando!")),
 ('b3', 'c7_d', 'B', ("That is not me. That is the altar. It is hot.", "Ce n'est pas moi. C'est l'autel. Il est brûlant.", "No soy yo. Es el altar. Está encendido.")),
 CCOM(7, ('Leviticus seven to nine', 'Lévitique sept à neuf', 'Levítico siete al nueve')),
], {
 'c7_a': f"{BISI} kneeling beside her bed in a dim bedroom at five in the morning, while {DEVIL} leans in the doorway yawning and pointing at the bed" + FUN,
 'c7_b': f"{BISI} kneeling with both hands lifted high, praying fervently with her eyes shut, warm lamp light, bedroom" + FUN,
 'c7_c': "fire bursting down onto a bronze altar before the tabernacle as Aaron lifts his hands and the people fall on their faces" + VBIB,
 'c7_d': f"{DEVIL} hopping in panic in a bedroom doorway as a wisp of smoke rises from the tip of his tail, while {BISI} keeps praying with her hands raised" + FUN,
})

# ------------------------------------------------------------------ THE BROKEN HEDGE
NEXT = {1: ('Show Me Thy Way', 'Montre-moi Ton chemin', 'Muéstrame Tu camino'), 2: ('The Mercy Seat', 'Le propitiatoire', 'El propiciatorio'),
        3: ('Names on His Shoulders', 'Des noms sur ses épaules', 'Nombres sobre sus hombros'), 4: ('Come Near', 'Approche-toi', 'Acércate'),
        5: ('Make It Right', 'Réparer', 'Hacer lo correcto'), 6: ('Fire on the Altar', "Le feu sur l'autel", 'Fuego sobre el altar')}
HT = {1: ('The Gap', 'La brèche', 'La brecha')}
HT.update({k + 1: v for k, v in NEXT.items()})
def THED(n):
    num = ['one', 'two', 'three', 'four', 'five', 'six', 'seven'][n - 1]
    nfr = ['un', 'deux', 'trois', 'quatre', 'cinq', 'six', 'sept'][n - 1]
    nes = ['uno', 'dos', 'tres', 'cuatro', 'cinco', 'seis', 'siete'][n - 1]
    t = HT[n]
    return ('n0', None, 'N', (f"The Broken Hedge. Episode {num}. {t[0]}.", f"La haie brisée. Épisode {nfr}. {t[1]}.", f"El vallado roto. Episodio {nes}. {t[2]}."))
def CHED(n):
    if n == 7:
        return ('n9', None, 'N', ("That is the end of The Broken Hedge. If there is a gap in your hedge, cry out for mercy today. Comment Received. And read with us every day, free, on Community Covenant.",
                                  "C'est la fin de La haie brisée. S'il y a une brèche dans ta haie, crie miséricorde aujourd'hui. Commente Reçu. Et lis avec nous chaque jour, gratuitement, sur Community Covenant.",
                                  "Este es el final de El vallado roto. Si hay una brecha en tu vallado, clama por misericordia hoy. Comenta Recibido. Y lee con nosotros cada día, gratis, en Community Covenant."))
    t = NEXT[n]; fin = n == 6
    return ('n9', None, 'N', (f"Tomorrow, {'the finale of' if fin else 'on'} The Broken Hedge: {t[0]}. Comment Received if you are crying out for mercy over your family. And read along every day, free, on Community Covenant.",
                              f"Demain, {'la finale de' if fin else 'dans'} La haie brisée : {t[1]}. Commente Reçu si tu cries miséricorde pour ta famille. Et lis avec nous chaque jour, gratuitement, sur Community Covenant.",
                              f"Mañana, {'el final de' if fin else 'en'} El vallado roto: {t[2]}. Comenta Recibido si estás clamando misericordia por tu familia. Y lee con nosotros cada día, gratis, en Community Covenant."))

ep('hed1', 'hed', 1, HT[1], [
 THED(1),
 ('n1', 'h1_a', 'N', ("Chief Emeka Obi had everything. A big house in Lagos. Three shops. A wife who loved him. And a mother who prayed for him every morning at four.",
                      "Le chef Emeka Obi avait tout. Une grande maison à Lagos. Trois boutiques. Une femme qui l'aimait. Et une mère qui priait pour lui chaque matin à quatre heures.",
                      "El jefe Emeka Obi lo tenía todo. Una casa grande en Lagos. Tres tiendas. Una esposa que lo amaba. Y una madre que oraba por él cada mañana a las cuatro.")),
 ('n2', 'h1_b', 'N', ("But the business was sinking. And one night he went to a man in a back street who promised quick help. All it would cost was a small charm, buried under the shop door.",
                      "Mais les affaires coulaient. Et un soir, il est allé voir un homme dans une ruelle qui promettait une aide rapide. Tout ce que ça coûtait, c'était un petit charme, enterré sous la porte de la boutique.",
                      "Pero el negocio se hundía. Y una noche fue a ver a un hombre en un callejón que le prometió ayuda rápida. Solo le costaría un pequeño amuleto, enterrado bajo la puerta de la tienda.")),
 ('e1', 'h1_c', 'E', ("Nobody will know. It is just for business.", "Personne ne saura. C'est juste pour les affaires.", "Nadie lo sabrá. Es solo por el negocio.")),
 ('n3', 'h1_d', 'N', ("That same night his mother dreamed of the family compound. The hedge around it had a gap. And something was sliding through.",
                      "Cette même nuit, sa mère a rêvé de la concession familiale. La haie qui l'entourait avait une brèche. Et quelque chose se glissait à travers.",
                      "Esa misma noche su madre soñó con el patio de la familia. El vallado que lo rodeaba tenía una brecha. Y algo se deslizaba por ella.")),
 ('v1', 'h1_d', 'N', 'V:Ecclesiastes 10:8'),
 ('n4', 'h1_e', 'N', ("Three days later, his son Chidi collapsed at the dinner table. And the doctors could find nothing wrong.",
                      "Trois jours plus tard, son fils Chidi s'est effondré à table. Et les médecins n'ont rien trouvé.",
                      "Tres días después, su hijo Chidi se desplomó en la mesa. Y los médicos no encontraron nada.")),
 ('n5', 'h1_f', 'N', ("That night Mama Nkechi went to her knees. And she prayed the way Moses prayed in tonight's Cover to Cover, after the golden calf.",
                      "Cette nuit-là, Maman Nkechi s'est mise à genoux. Et elle a prié comme Moïse a prié dans le Cover to Cover de ce soir, après le veau d'or.",
                      "Esa noche Mamá Nkechi se puso de rodillas. Y oró como oró Moisés en el Cover to Cover de esta noche, después del becerro de oro.")),
 ('v2', 'h1_f', 'N', 'V:Exodus 32:31-32'),
 ('m1', 'h1_f', 'M', ("Lord, whatever my son has opened, have mercy. Close the gap.", "Seigneur, quoi que mon fils ait ouvert, aie pitié. Ferme la brèche.", "Señor, lo que sea que mi hijo haya abierto, ten misericordia. Cierra la brecha.")),
 CHED(1),
], {
 'h1_a': f"{EMEKA} standing alone in his half-empty shop at night under a flickering fluorescent light, worried, shelves nearly bare" + DRAMA,
 'h1_b': f"{EMEKA} in a dim narrow back alley at night receiving a small cloth pouch from a hooded man whose face is hidden in shadow" + DRAMA,
 'h1_c': f"{EMEKA} kneeling at a shop doorway at night burying a small cloth pouch in the dirt, glancing over his shoulder" + DRAMA,
 'h1_d': "a large dark serpent made of shadow sliding through a gap in a broken green hedge around a family compound at night" + VUNSEEN,
 'h1_e': f"{CHIDI} collapsed on a dining room table at dinner while his mother and father rush to him in alarm" + DRAMA,
 'h1_f': f"{MAMA} kneeling beside her bed at night with a worn Bible open, tears on her face, hands clasped, single lamp" + DRAMA,
})

ep('hed2', 'hed', 2, HT[2], [
 THED(2),
 ('n1', 'h2_a', 'N', ("Previously, Chief Emeka buried a charm under his shop to save his business. And his son Chidi collapsed.",
                      "Précédemment, le chef Emeka a enterré un charme sous sa boutique pour sauver ses affaires. Et son fils Chidi s'est effondré.",
                      "Anteriormente, el jefe Emeka enterró un amuleto bajo su tienda para salvar su negocio. Y su hijo Chidi se desplomó.")),
 ('n2', 'h2_a', 'N', ("For five days Chidi lay in a hospital bed in Ikeja. Every test came back clean. But he would not wake up.",
                      "Pendant cinq jours, Chidi est resté dans un lit d'hôpital à Ikeja. Tous les examens étaient normaux. Mais il ne se réveillait pas.",
                      "Durante cinco días Chidi estuvo en una cama de hospital en Ikeja. Todas las pruebas salieron bien. Pero no despertaba.")),
 ('a1', 'h2_a', 'A', ("Emeka, the doctors say there is nothing wrong. Then what is wrong?", "Emeka, les médecins disent qu'il n'a rien. Alors qu'est-ce qui ne va pas ?", "Emeka, los médicos dicen que no tiene nada. ¿Entonces qué le pasa?")),
 ('e1', 'h2_b', 'E', ("I don't know. Just pray.", "Je ne sais pas. Prie, c'est tout.", "No lo sé. Solo ora.")),
 ('n3', 'h2_b', 'N', ("But he did know. And every time his mother prayed, he walked out of the room.",
                      "Mais il savait. Et chaque fois que sa mère priait, il sortait de la pièce.",
                      "Pero sí lo sabía. Y cada vez que su madre oraba, él salía del cuarto.")),
 ('n4', 'h2_c', 'N', ("Mama Nkechi did not pray about the hospital. She prayed about the hedge. Because in tonight's Cover to Cover, God showed Moses who He is.",
                      "Maman Nkechi n'a pas prié pour l'hôpital. Elle a prié pour la haie. Parce que dans le Cover to Cover de ce soir, Dieu a montré à Moïse qui Il est.",
                      "Mamá Nkechi no oró por el hospital. Oró por el vallado. Porque en el Cover to Cover de esta noche, Dios le mostró a Moisés quién es Él.")),
 ('v1', 'h2_c', 'N', 'V:Exodus 34:6-7'),
 ('m1', 'h2_d', 'M', ("You are merciful, Lord. Then let mercy find whatever my son is hiding.", "Tu es miséricordieux, Seigneur. Alors que la miséricorde trouve ce que mon fils cache.", "Tú eres misericordioso, Señor. Entonces que la misericordia encuentre lo que mi hijo esconde.")),
 ('n5', 'h2_e', 'N', ("That night Emeka's warehouse in Apapa caught fire. Nobody was hurt. But the gap was getting wider.",
                      "Cette nuit-là, l'entrepôt d'Emeka à Apapa a pris feu. Personne n'a été blessé. Mais la brèche s'élargissait.",
                      "Esa noche el almacén de Emeka en Apapa se incendió. Nadie salió herido. Pero la brecha se hacía más grande.")),
 CHED(2),
], {
 'h2_a': f"{CHIDI} unconscious in a hospital bed with monitors, {ADA} sitting beside him holding his hand, worried" + DRAMA,
 'h2_b': f"{EMEKA} walking out of a hospital room avoiding eye contact with {MAMA}, who sits praying in a plastic chair by the door" + DRAMA,
 'h2_c': "Moses standing on a rocky mountain top inside a great cloud as brilliant light passes before him, his face hidden" + VBIB,
 'h2_d': f"{MAMA} praying alone on a plastic chair in a quiet hospital corridor at night, Bible on her lap, eyes closed" + DRAMA,
 'h2_e': "a warehouse on fire at night in Apapa Lagos, firefighters spraying water, orange flames and smoke" + DRAMA,
})

ep('hed3', 'hed', 3, HT[3], [
 THED(3),
 ('n1', 'h3_a', 'N', ("Previously, Chidi lay in a hospital bed that no doctor could explain. And Emeka's warehouse burned.",
                      "Précédemment, Chidi était dans un lit d'hôpital qu'aucun médecin ne pouvait expliquer. Et l'entrepôt d'Emeka a brûlé.",
                      "Anteriormente, Chidi estaba en una cama de hospital que ningún médico podía explicar. Y el almacén de Emeka se quemó.")),
 ('n2', 'h3_a', 'N', ("Ada found it while clearing out his car. A small cloth bag. A folded paper with an address in a back street. And a date.",
                      "Ada l'a trouvé en vidant sa voiture. Un petit sac en tissu. Un papier plié avec une adresse dans une ruelle. Et une date.",
                      "Ada lo encontró al limpiar su carro. Una bolsita de tela. Un papel doblado con una dirección en un callejón. Y una fecha.")),
 ('a1', 'h3_b', 'A', ("Emeka. What is this?", "Emeka. C'est quoi, ça ?", "Emeka. ¿Qué es esto?")),
 ('e1', 'h3_b', 'E', ("It is nothing. Business people do these things. It is just protection.", "Ce n'est rien. Les hommes d'affaires font ces choses. C'est juste une protection.", "No es nada. Los hombres de negocios hacen estas cosas. Es solo protección.")),
 ('m1', 'h3_b', 'M', ("Protection? My son, you broke the hedge God put around this house and called it protection.",
                      "Une protection ? Mon fils, tu as brisé la haie que Dieu a mise autour de cette maison et tu appelles ça une protection.",
                      "¿Protección? Hijo mío, rompiste el vallado que Dios puso alrededor de esta casa y lo llamas protección.")),
 ('n3', 'h3_c', 'N', ("In tonight's Cover to Cover, Bezaleel made the ark. And on top of it, a mercy seat. Of pure gold.",
                      "Dans le Cover to Cover de ce soir, Betsaleël a fait l'arche. Et par-dessus, un propitiatoire. D'or pur.",
                      "En el Cover to Cover de esta noche, Bezaleel hizo el arca. Y encima, un propiciatorio. De oro puro.")),
 ('v1', 'h3_c', 'N', 'V:Exodus 37:6'),
 ('m2', 'h3_b', 'M', ("Mercy has a seat, Emeka. But you have to come to it. You cannot hide and be covered at the same time.",
                      "La miséricorde a un siège, Emeka. Mais il faut venir à elle. On ne peut pas se cacher et être couvert en même temps.",
                      "La misericordia tiene un asiento, Emeka. Pero tienes que venir a ella. No puedes esconderte y estar cubierto al mismo tiempo.")),
 ('n4', 'h3_d', 'N', ("Emeka grabbed his keys and walked out into the rain. The next morning, his business partner was gone. With everything in their joint account.",
                      "Emeka a pris ses clés et est sorti sous la pluie. Le lendemain matin, son associé avait disparu. Avec tout ce qu'il y avait sur leur compte commun.",
                      "Emeka agarró sus llaves y salió bajo la lluvia. A la mañana siguiente, su socio había desaparecido. Con todo lo que había en su cuenta conjunta.")),
 CHED(3),
], {
 'h3_a': f"{ADA} sitting in the driver's seat of a parked car holding a small cloth pouch and a folded paper, shocked expression" + DRAMA,
 'h3_b': f"a tense family confrontation in a Lagos living room at night, {EMEKA} standing defensive, {ADA} holding up a small cloth pouch, {MAMA} seated with a Bible, stern" + DRAMA,
 'h3_c': "a skilled craftsman in a tent workshop shaping a gleaming lid of pure gold with two golden cherubim facing each other, lamplight" + VBIB,
 'h3_d': f"{EMEKA} walking out through a compound gate into heavy rain at night, car keys in hand, rain-soaked" + DRAMA,
})

ep('hed4', 'hed', 4, HT[4], [
 THED(4),
 ('n1', 'h4_a', 'N', ("Previously, Ada found the charm. Emeka walked out. And his partner disappeared with the money.",
                      "Précédemment, Ada a trouvé le charme. Emeka est parti. Et son associé a disparu avec l'argent.",
                      "Anteriormente, Ada encontró el amuleto. Emeka se fue. Y su socio desapareció con el dinero.")),
 ('n2', 'h4_a', 'N', ("Mama Nkechi called an all-night vigil in her small room. No microphone. No crowd. Just three women and one candle.",
                      "Maman Nkechi a organisé une veillée de prière dans sa petite chambre. Pas de micro. Pas de foule. Juste trois femmes et une bougie.",
                      "Mamá Nkechi convocó una vigilia en su cuartito. Sin micrófono. Sin multitud. Solo tres mujeres y una vela.")),
 ('n3', 'h4_b', 'N', ("She wrote every name on a piece of paper. Emeka. Ada. Chidi. And she laid her hands on it.",
                      "Elle a écrit chaque nom sur une feuille. Emeka. Ada. Chidi. Et elle a posé les mains dessus.",
                      "Escribió cada nombre en un papel. Emeka. Ada. Chidi. Y puso sus manos sobre él.")),
 ('m1', 'h4_b', 'M', ("Like the high priest, Lord. I am carrying their names before You.", "Comme le souverain sacrificateur, Seigneur. Je porte leurs noms devant Toi.", "Como el sumo sacerdote, Señor. Llevo sus nombres delante de Ti.")),
 ('n4', 'h4_c', 'N', ("Because in tonight's Cover to Cover, the high priest carried the names of the tribes on his shoulders, into the presence of God.",
                      "Parce que dans le Cover to Cover de ce soir, le souverain sacrificateur portait les noms des tribus sur ses épaules, devant Dieu.",
                      "Porque en el Cover to Cover de esta noche, el sumo sacerdote llevaba los nombres de las tribus sobre sus hombros, ante Dios.")),
 ('v1', 'h4_c', 'N', 'V:Exodus 39:7'),
 ('n5', 'h4_d', 'N', ("At three in the morning, across town, Emeka's car hit the back of a truck on the Third Mainland Bridge.",
                      "À trois heures du matin, de l'autre côté de la ville, la voiture d'Emeka a percuté l'arrière d'un camion sur le pont Third Mainland.",
                      "A las tres de la mañana, al otro lado de la ciudad, el carro de Emeka chocó contra la parte trasera de un camión en el puente Third Mainland.")),
 ('n6', 'h4_e', 'N', ("He walked away with a cut on his hand. And for the first time in his life, he sat on the side of the road and shook.",
                      "Il s'en est sorti avec une coupure à la main. Et pour la première fois de sa vie, il s'est assis au bord de la route et il a tremblé.",
                      "Salió con un corte en la mano. Y por primera vez en su vida, se sentó al lado de la carretera y temblaba.")),
 ('e1', 'h4_e', 'E', ("Mama is praying. I know it. Mama is praying.", "Maman prie. Je le sais. Maman prie.", "Mamá está orando. Lo sé. Mamá está orando.")),
 CHED(4),
], {
 'h4_a': f"three Nigerian women kneeling in prayer at night around a single candle in a small bedroom, {MAMA} in the center" + DRAMA,
 'h4_b': f"close-up of the wrinkled hands of {MAMA} resting on a folded sheet of paper beside an open Bible and a candle, night" + DRAMA,
 'h4_c': "an Israelite high priest in a richly woven ephod with two engraved onyx stones set in gold on his shoulders, standing in a tent sanctuary lit by a golden lampstand" + VBIB,
 'h4_d': "a car crashed into the back of a truck on a long bridge over a lagoon at night, hazard lights blinking, light rain" + DRAMA,
 'h4_e': f"{EMEKA} sitting on a roadside curb at night with a cloth wrapped around his hand, shaking, hazard lights behind him" + DRAMA,
})

ep('hed5', 'hed', 5, HT[5], [
 THED(5),
 ('n1', 'h5_a', 'N', ("Previously, Mama carried her family's names through the night. And Emeka walked away from a crash on the Third Mainland Bridge.",
                      "Précédemment, Maman a porté les noms de sa famille toute la nuit. Et Emeka est sorti indemne d'un accident sur le pont Third Mainland.",
                      "Anteriormente, Mamá llevó los nombres de su familia toda la noche. Y Emeka salió con vida de un choque en el puente Third Mainland.")),
 ('n2', 'h5_a', 'N', ("He came home at dawn. Mama was still on her knees. He knelt down next to her.",
                      "Il est rentré à l'aube. Maman était encore à genoux. Il s'est agenouillé à côté d'elle.",
                      "Llegó a casa al amanecer. Mamá todavía estaba de rodillas. Él se arrodilló a su lado.")),
 ('e1', 'h5_a', 'E', ("Mama. I did it. I went to that man. I buried it under the shop. Chidi is my fault.",
                      "Maman. C'est moi. Je suis allé voir cet homme. Je l'ai enterré sous la boutique. Chidi, c'est ma faute.",
                      "Mamá. Fui yo. Fui a ver a ese hombre. Lo enterré bajo la tienda. Lo de Chidi es mi culpa.")),
 ('m1', 'h5_a', 'M', ("Then say it to God, not only to me. And dig it up.", "Alors dis-le à Dieu, pas seulement à moi. Et déterre-le.", "Entonces díselo a Dios, no solo a mí. Y desentiérralo.")),
 ('n3', 'h5_b', 'N', ("In tonight's Cover to Cover, Leviticus opens with an invitation. Come near. Bring your offering. Lay your hand on it.",
                      "Dans le Cover to Cover de ce soir, le Lévitique s'ouvre sur une invitation. Approche-toi. Apporte ton offrande. Pose ta main dessus.",
                      "En el Cover to Cover de esta noche, Levítico abre con una invitación. Acércate. Trae tu ofrenda. Pon tu mano sobre ella.")),
 ('v1', 'h5_b', 'N', 'V:Leviticus 1:4'),
 ('n4', 'h5_c', 'N', ("That morning Emeka dug up the charm with his own hands. And in the yard, in front of his whole family, he burned it.",
                      "Ce matin-là, Emeka a déterré le charme de ses propres mains. Et dans la cour, devant toute sa famille, il l'a brûlé.",
                      "Esa mañana Emeka desenterró el amuleto con sus propias manos. Y en el patio, frente a toda su familia, lo quemó.")),
 ('n5', 'h5_d', 'N', ("In the unseen, the gap in the hedge began to close.", "Dans l'invisible, la brèche de la haie a commencé à se refermer.", "En lo invisible, la brecha del vallado comenzó a cerrarse.")),
 ('n6', 'h5_e', 'N', ("And at the hospital in Ikeja, Chidi's fingers moved.", "Et à l'hôpital d'Ikeja, les doigts de Chidi ont bougé.", "Y en el hospital de Ikeja, los dedos de Chidi se movieron.")),
 CHED(5),
], {
 'h5_a': f"{EMEKA} kneeling beside {MAMA} at her bedside at dawn, his head bowed, her hand on his shoulder, soft blue dawn light" + DRAMA,
 'h5_b': "an Israelite man laying his hand on the head of a young lamb before a priest at the entrance of the tabernacle" + VBIB,
 'h5_c': f"{EMEKA} kneeling at a shop doorway in morning light digging in the dirt with his bare hands, determined" + DRAMA,
 'h5_d': "a broken green hedge around a family compound being sealed shut by golden light as a shadow serpent recoils and withers" + VUNSEEN,
 'h5_e': f"close-up of the hand of {CHIDI} on a white hospital bed sheet, fingers beginning to move, soft morning light" + DRAMA,
})

ep('hed6', 'hed', 6, HT[6], [
 THED(6),
 ('n1', 'h6_a', 'N', ("Previously, Emeka confessed. He dug up the charm and burned it. And Chidi's fingers moved.",
                      "Précédemment, Emeka a tout avoué. Il a déterré le charme et l'a brûlé. Et les doigts de Chidi ont bougé.",
                      "Anteriormente, Emeka confesó. Desenterró el amuleto y lo quemó. Y los dedos de Chidi se movieron.")),
 ('n2', 'h6_a', 'N', ("Chidi woke up on Sunday morning asking for jollof rice. The nurses called it a miracle. Mama called it mercy.",
                      "Chidi s'est réveillé le dimanche matin en réclamant du riz jollof. Les infirmières ont parlé de miracle. Maman a parlé de miséricorde.",
                      "Chidi despertó el domingo por la mañana pidiendo arroz jollof. Las enfermeras lo llamaron milagro. Mamá lo llamó misericordia.")),
 ('n3', 'h6_b', 'N', ("But that week, the man from the back street came to Emeka's gate. He said the charm had a price. And burning it did not cancel the debt.",
                      "Mais cette semaine-là, l'homme de la ruelle est venu au portail d'Emeka. Il a dit que le charme avait un prix. Et que le brûler n'annulait pas la dette.",
                      "Pero esa semana, el hombre del callejón llegó al portón de Emeka. Dijo que el amuleto tenía un precio. Y que quemarlo no cancelaba la deuda.")),
 ('e1', 'h6_b', 'E', ("I owe you nothing. I belong to God now. And so does this house.", "Je ne te dois rien. J'appartiens à Dieu maintenant. Et cette maison aussi.", "No te debo nada. Ahora pertenezco a Dios. Y esta casa también.")),
 ('n4', 'h6_c', 'N', ("Then Emeka did the harder thing. He called the six workers he had underpaid for two years. He paid them back. And he added a fifth.",
                      "Puis Emeka a fait le plus difficile. Il a appelé les six employés qu'il avait sous-payés pendant deux ans. Il les a remboursés. Et il a ajouté un cinquième.",
                      "Entonces Emeka hizo lo más difícil. Llamó a los seis trabajadores a quienes les había pagado de menos durante dos años. Les devolvió todo. Y añadió una quinta parte.")),
 ('v1', 'h6_d', 'N', 'V:Leviticus 6:5'),
 ('m1', 'h6_e', 'M', ("Mercy closes the gap. Making it right keeps it closed.", "La miséricorde ferme la brèche. Réparer la garde fermée.", "La misericordia cierra la brecha. Hacer lo correcto la mantiene cerrada.")),
 ('n5', 'h6_e', 'N', ("The man at the gate never came back. But Emeka had one more door to face. His family altar had been cold for twenty years.",
                      "L'homme du portail n'est jamais revenu. Mais Emeka avait encore une porte à affronter. L'autel familial était froid depuis vingt ans.",
                      "El hombre del portón nunca volvió. Pero Emeka tenía una puerta más que enfrentar. El altar de su familia llevaba veinte años frío.")),
 CHED(6),
], {
 'h6_a': f"{CHIDI} sitting up in a hospital bed smiling weakly while nurses look amazed and {MAMA} lifts her hands in praise" + DRAMA,
 'h6_b': f"{EMEKA} standing firm at a tall metal compound gate at dusk facing a man in dark clothing whose face is in shadow" + DRAMA,
 'h6_c': f"{EMEKA} handing envelopes to a line of grateful shop workers inside his shop, some of them wiping tears" + DRAMA,
 'h6_d': "an Israelite man counting silver coins into the hands of his neighbor at a tent door, both men in long robes" + VBIB,
 'h6_e': f"{MAMA} standing in a doorway smiling peacefully with her Bible held to her chest, warm evening light" + DRAMA,
})

ep('hed7', 'hed', 7, HT[7], [
 THED(7),
 ('n1', 'h7_a', 'N', ("Previously, Chidi woke up. Emeka stood up to the man at his gate, and paid back what he owed.",
                      "Précédemment, Chidi s'est réveillé. Emeka a tenu tête à l'homme du portail, et il a rendu ce qu'il devait.",
                      "Anteriormente, Chidi despertó. Emeka enfrentó al hombre del portón, y devolvió lo que debía.")),
 ('n2', 'h7_a', 'N', ("When Emeka was a boy, his father gathered the family every night at nine to pray. After his father died, the altar went cold.",
                      "Quand Emeka était enfant, son père réunissait la famille chaque soir à neuf heures pour prier. Après la mort de son père, l'autel s'est refroidi.",
                      "Cuando Emeka era niño, su padre reunía a la familia cada noche a las nueve para orar. Cuando su padre murió, el altar se enfrió.")),
 ('n3', 'h7_a', 'N', ("On Friday night at nine, Emeka called everyone into the parlor. Ada. Chidi, still weak. And Mama, in her white wrapper.",
                      "Le vendredi soir à neuf heures, Emeka a appelé tout le monde au salon. Ada. Chidi, encore faible. Et Maman, dans son pagne blanc.",
                      "El viernes a las nueve de la noche, Emeka llamó a todos a la sala. Ada. Chidi, todavía débil. Y Mamá, con su ropa blanca.")),
 ('e1', 'h7_b', 'E', ("I am the one who broke the hedge. So I will be the one who rebuilds the altar. Let us pray.",
                      "C'est moi qui ai brisé la haie. Alors c'est moi qui rebâtirai l'autel. Prions.",
                      "Yo fui quien rompió el vallado. Así que yo seré quien reconstruya el altar. Oremos.")),
 ('n4', 'h7_c', 'N', ("In tonight's Cover to Cover, Aaron did everything God commanded. He lifted his hands and blessed the people. And God answered.",
                      "Dans le Cover to Cover de ce soir, Aaron a fait tout ce que Dieu avait commandé. Il a levé les mains et béni le peuple. Et Dieu a répondu.",
                      "En el Cover to Cover de esta noche, Aarón hizo todo lo que Dios mandó. Alzó sus manos y bendijo al pueblo. Y Dios respondió.")),
 ('v1', 'h7_c', 'N', 'V:Leviticus 9:24'),
 ('n5', 'h7_d', 'N', ("There was no fire from heaven in that parlor. But Mama Nkechi wept. Because the man leading the prayer was the son she had prayed for every morning at four.",
                      "Il n'y a pas eu de feu du ciel dans ce salon. Mais Maman Nkechi a pleuré. Parce que l'homme qui conduisait la prière était le fils pour qui elle priait chaque matin à quatre heures.",
                      "No cayó fuego del cielo en esa sala. Pero Mamá Nkechi lloró. Porque el hombre que dirigía la oración era el hijo por quien ella oraba cada mañana a las cuatro.")),
 ('n6', 'h7_e', 'N', ("Whoso breaketh an hedge, a serpent shall bite him. But whoever cries out for mercy will find the Lord rebuilding the wall.",
                      "Celui qui renverse une clôture, un serpent le mordra. Mais celui qui crie miséricorde verra le Seigneur rebâtir la muraille.",
                      "Al que aportillare el vallado, le morderá la serpiente. Pero el que clama por misericordia verá al Señor reconstruir el muro.")),
 CHED(7),
], {
 'h7_a': f"a Nigerian family gathering in a Lagos parlor at night, {EMEKA} standing in the middle, {ADA}, {CHIDI} looking weak, and {MAMA} seated" + DRAMA,
 'h7_b': f"{EMEKA} standing with his hands lifted leading his family in prayer in a parlor at night, family members holding hands" + DRAMA,
 'h7_c': "Aaron in priestly robes lifting his hands to bless the people as fire bursts onto the altar before the tabernacle" + VBIB,
 'h7_d': f"{MAMA} weeping with joy, hands over her mouth, watching her son pray, warm lamplight parlor at night" + DRAMA,
 'h7_e': "a strong hedge of golden light fully surrounding a family house at night, peaceful, no shadows" + VUNSEEN,
})

VOICES = {  # speaker -> (voice, rate, pitch) per language; N in English = her F5 voice
 'en': {'B': ('en-NG-EzinneNeural', '+0%', '+0Hz'), 'D': ('en-US-GuyNeural', '+6%', '-6Hz'), 'E': ('en-NG-AbeoNeural', '-4%', '+0Hz'),
        'M': ('en-NG-EzinneNeural', '-12%', '-8Hz'), 'A': ('en-KE-AsiliaNeural', '+0%', '+0Hz')},
 'fr': {'N': ('fr-FR-DeniseNeural', '-4%', '+0Hz'), 'B': ('fr-CH-ArianeNeural', '+0%', '+0Hz'), 'D': ('fr-FR-HenriNeural', '+6%', '-6Hz'),
        'E': ('fr-BE-GerardNeural', '-4%', '+0Hz'), 'M': ('fr-BE-CharlineNeural', '-10%', '-6Hz'), 'A': ('fr-CA-SylvieNeural', '+0%', '+0Hz')},
 'es': {'N': ('es-MX-DaliaNeural', '-4%', '+0Hz'), 'B': ('es-CO-SalomeNeural', '+0%', '+0Hz'), 'D': ('es-MX-JorgeNeural', '+6%', '-6Hz'),
        'E': ('es-CO-GonzaloNeural', '-4%', '+0Hz'), 'M': ('es-AR-ElenaNeural', '-10%', '-6Hz'), 'A': ('es-US-PalomaNeural', '+0%', '+0Hz')},
}

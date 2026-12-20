"""Week 4 (Cover to Cover Days 50-56, Jan 10 - Jan 16): Auntie Bisi vs. the Devil 22-28, The Broken Hedge season 4 (Chidi and Amaka).
One character per picture for Bisi / devil shots, so faces stay consistent."""
import sys
sys.path.insert(0, '/home/claude/war')
from ser_eps import ep, VBIB, DRAMA, VUNSEEN, EMEKA, ADA, MAMA, CHIDI
from ser_eps3 import NUM, NFR, NES, TC, CC, COM, B, D

NUM.extend(['twenty-two', 'twenty-three', 'twenty-four', 'twenty-five', 'twenty-six', 'twenty-seven', 'twenty-eight', 'twenty-nine', 'thirty', 'thirty-one', 'thirty-two', 'thirty-three', 'thirty-four', 'thirty-five'])
NFR.extend(['vingt-deux', 'vingt-trois', 'vingt-quatre', 'vingt-cinq', 'vingt-six', 'vingt-sept', 'vingt-huit', 'vingt-neuf', 'trente', 'trente et un', 'trente-deux', 'trente-trois', 'trente-quatre', 'trente-cinq'])
NES.extend(['veintidós', 'veintitrés', 'veinticuatro', 'veinticinco', 'veintiséis', 'veintisiete', 'veintiocho', 'veintinueve', 'treinta', 'treinta y uno', 'treinta y dos', 'treinta y tres', 'treinta y cuatro', 'treinta y cinco'])
AMAKA = "a young Nigerian woman in her mid twenties with long box braids, wearing a mustard yellow blouse and small gold earrings"

COM(22, ('Too Much', 'Trop', 'Demasiado'), [
 ('d1', 'c22_a', 'D', ("Auntie, the church committee is meeting tonight. Everybody is saying the pastor thinks he's too big. Go and tell them you agree. Lead the revolt.",
                      "Tantie, le comité de l'église se réunit ce soir. Tout le monde dit que le pasteur se croit trop grand. Va leur dire que tu es d'accord. Mène la révolte.",
                      "Tía, el comité de la iglesia se reúne esta noche. Todos dicen que el pastor se cree demasiado. Ve y diles que estás de acuerdo. Encabeza la rebelión.")),
 ('b1', 'c22_b', 'B', ("You want me to be Korah? You have read Numbers sixteen?", "Tu veux que je sois Koré ? Tu as lu Nombres seize ?", "¿Quieres que sea Coré? ¿Leíste Números dieciséis?")),
 ('v1', 'c22_c', 'N', 'V:Numbers 16:3'),
 ('b2', 'c22_d', 'B', ("They said the same thing. You take too much upon you. And the ground opened its mouth and swallowed them. Committee and all.",
                      "Ils ont dit la même chose. Vous en prenez trop sur vous. Et la terre a ouvert la bouche et les a engloutis. Comité compris.",
                      "Dijeron lo mismo. Os tomáis demasiado. Y la tierra abrió su boca y se los tragó. Con todo y comité.")),
 ('d2', 'c22_e', 'D', ("So you're not going?", "Donc tu n'y vas pas ?", "¿Entonces no vas?")),
 ('b3', 'c22_f', 'B', ("I am going. To pray for my pastor. Bring the anointing oil.", "J'y vais. Pour prier pour mon pasteur. Apporte l'huile d'onction.",
                      "Sí voy. A orar por mi pastor. Trae el aceite de la unción.")),
], ('Numbers sixteen and seventeen', 'Nombres seize et dix-sept', 'Números dieciséis y diecisiete'), {
 'c22_a': D("whispering with a sly grin, pointing toward a church meeting room door", "in a church hallway in the evening"),
 'c22_b': B("raising her eyebrows over her reading glasses, holding her Bible against her chest", "in a church hallway in the evening"),
 'c22_c': "an angry crowd of Israelite men with censers confronting Moses and Aaron at the door of the tabernacle" + VBIB,
 'c22_d': B("spreading both arms wide with big eyes, describing something dramatic", "in a church hallway in the evening"),
 'c22_e': D("tilting his head hopefully, horns drooping", "in a church hallway in the evening"),
 'c22_f': B("holding up a small bottle of anointing oil with a determined smile", "in a church hallway in the evening"),
})

COM(23, ('Speak, Don\'t Strike', 'Parle, ne frappe pas', 'Habla, no golpees'), [
 ('d1', 'c23_a', 'D', ("Auntie, NEPA took the light again, and the generator won't start. Kick it. Kick it hard. That's the African way.",
                      "Tantie, NEPA a encore coupé le courant, et le générateur ne démarre pas. Donne-lui un coup de pied. Fort. C'est la méthode africaine.",
                      "Tía, se fue la luz otra vez y el generador no arranca. Dale una patada. Fuerte. Así se hace en África.")),
 ('b1', 'c23_b', 'B', ("Okay, one kick.", "D'accord, un seul coup.", "Está bien, una patada.")),
 ('b2', 'c23_c', 'B', ("Wait. Moses struck the rock twice in anger, and he never saw the promised land. I am not missing my promised land for a generator.",
                      "Attends. Moïse a frappé le rocher deux fois dans sa colère, et il n'a jamais vu le pays promis. Je ne vais pas rater mon pays promis à cause d'un générateur.",
                      "Espera. Moisés golpeó la peña dos veces con ira y nunca vio la tierra prometida. Yo no me voy a perder mi tierra prometida por un generador.")),
 ('v1', 'c23_d', 'N', 'V:Numbers 20:8'),
 ('b3', 'c23_e', 'B', ("Generator. In the name of Jesus. Start.", "Générateur. Au nom de Jésus. Démarre.", "Generador. En el nombre de Jesús. Arranca.")),
 ('d2', 'c23_f', 'D', ("It started? It actually started?", "Il a démarré ? Il a vraiment démarré ?", "¿Arrancó? ¿De verdad arrancó?")),
 ('b4', 'c23_g', 'B', ("Also, I put fuel in it. Faith and fuel. Now go.", "Aussi, j'ai mis du carburant. La foi et le carburant. Maintenant, va-t'en.",
                      "Además, le eché gasolina. Fe y gasolina. Ahora vete.")),
], ('Numbers eighteen to twenty', 'Nombres dix-huit à vingt', 'Números dieciocho al veinte'), {
 'c23_a': D("pointing at a small red generator in a backyard at night with a mischievous grin, lit by a flashlight", "in a Lagos backyard at night"),
 'c23_b': B("lifting one foot in a slipper toward a small red generator, about to kick it, flashlight in hand", "in a Lagos backyard at night"),
 'c23_c': B("frozen with one foot raised, one finger up, eyes wide with realization", "in a Lagos backyard at night"),
 'c23_d': "Moses standing before a great rock in the desert with his staff, the thirsty people of Israel gathered behind him" + VBIB,
 'c23_e': B("laying one hand on a small red generator with eyes closed, praying, flashlight in the other hand", "in a Lagos backyard at night"),
 'c23_f': D("staring in shock at a running generator with its light glowing, mouth open", "in a Lagos backyard at night"),
 'c23_g': B("holding up a yellow jerry can with a smug smile", "in a Lagos backyard at night"),
})

COM(24, ('The Donkey', "L'ânesse", 'La burra'), [
 ('d1', 'c24_a', 'D', ("Your car is making that noise again, Auntie. Ignore it. Drive faster. You'll be late for the wedding.",
                      "Ta voiture refait ce bruit, Tantie. Ignore-le. Roule plus vite. Tu vas être en retard au mariage.",
                      "Tu carro está haciendo ese ruido otra vez, Tía. Ignóralo. Maneja más rápido. Vas a llegar tarde a la boda.")),
 ('b1', 'c24_b', 'B', ("This car has been talking to me for three days. Clank, clank, clank.", "Cette voiture me parle depuis trois jours. Clang, clang, clang.",
                      "Este carro me lleva hablando tres días. Clan, clan, clan.")),
 ('b2', 'c24_c', 'B', ("Balaam's donkey talked too. He beat it three times. And the angel with the sword was standing right in front of him.",
                      "L'ânesse de Balaam a parlé aussi. Il l'a frappée trois fois. Et l'ange avec l'épée se tenait juste devant lui.",
                      "La burra de Balaam también habló. Él le pegó tres veces. Y el ángel con la espada estaba parado justo delante de él.")),
 ('v1', 'c24_d', 'N', 'V:Numbers 22:28'),
 ('b3', 'c24_e', 'B', ("I'm pulling over. If my Toyota is prophesying, I am listening.", "Je me range. Si ma Toyota prophétise, j'écoute.",
                      "Me voy a orillar. Si mi Toyota está profetizando, yo escucho.")),
 ('d2', 'c24_f', 'D', ("Mechanic says the brake line was about to go. Lucky.", "Le mécanicien dit que la conduite de frein allait lâcher. Quelle chance.",
                      "El mecánico dice que la línea del freno estaba por reventar. Qué suerte.")),
 ('b4', 'c24_e', 'B', ("Not luck. Donkey ministry.", "Pas de la chance. Le ministère de l'ânesse.", "No es suerte. Ministerio de la burra.")),
], ('Numbers twenty-one and twenty-two', 'Nombres vingt et un et vingt-deux', 'Números veintiuno y veintidós'), {
 'c24_a': D("sitting in the back seat of a car leaning forward with a sly grin, pointing at the dashboard", "inside an old car on a busy Lagos road"),
 'c24_b': B("gripping a steering wheel tightly, wearing a big wedding gele, frowning at the dashboard", "inside an old car on a busy Lagos road"),
 'c24_c': B("lifting one finger from the steering wheel, eyes wide with sudden realization", "inside an old car on a busy Lagos road"),
 'c24_d': "Balaam in a robe sitting on a donkey that has lain down on a narrow vineyard path, the donkey turning its head toward him, a bright angel with a drawn sword standing in the way" + VBIB,
 'c24_e': B("standing beside an old silver Toyota on the roadside with her hands on her hips, nodding firmly, wearing a big wedding gele", "on a roadside in Lagos"),
 'c24_f': D("peeking out from behind a mechanic's tire stack, shrugging with an annoyed face", "at a roadside mechanic shop in Lagos"),
})

COM(25, ('Cannot Curse', 'Impossible de maudire', 'No puede maldecir'), [
 ('d1', 'c25_a', 'D', ("Auntie, Mama Tunde next door went to the babalawo. She's paying him to curse your shop. Big curse. Premium package.",
                      "Tantie, Maman Tunde d'à côté est allée voir le babalawo. Elle le paie pour maudire ta boutique. Grosse malédiction. Formule premium.",
                      "Tía, Mamá Tunde la de al lado fue con el babalawo. Le está pagando para que maldiga tu tienda. Maldición grande. Paquete premium.")),
 ('b1', 'c25_b', 'B', ("Let him climb the mountain. Balak paid Balaam to curse Israel. Three altars. Seven bulls. Three times.",
                      "Qu'il monte sur la montagne. Balak a payé Balaam pour maudire Israël. Trois autels. Sept taureaux. Trois fois.",
                      "Que suba al monte. Balac le pagó a Balaam para maldecir a Israel. Tres altares. Siete becerros. Tres veces.")),
 ('v1', 'c25_c', 'N', 'V:Numbers 23:8'),
 ('v2', 'c25_c', 'N', 'V:Numbers 23:23'),
 ('d2', 'c25_d', 'D', ("So what will you do to Mama Tunde?", "Alors, qu'est-ce que tu vas faire à Maman Tunde ?", "¿Y qué le vas a hacer a Mamá Tunde?")),
 ('b2', 'c25_e', 'B', ("Bless her. Free tomatoes every Saturday. Let her babalawo explain that.", "La bénir. Des tomates gratuites tous les samedis. Que son babalawo explique ça.",
                      "Bendecirla. Tomates gratis todos los sábados. Que su babalawo explique eso.")),
], ('Numbers twenty-three to twenty-five', 'Nombres vingt-trois à vingt-cinq', 'Números veintitrés al veinticinco'), {
 'c25_a': D("leaning over a market stall full of tomatoes and peppers, whispering gossip with a wicked grin", "in a busy open-air Lagos market"),
 'c25_b': B("standing behind her market stall of tomatoes and peppers with her arms folded, totally unbothered", "in a busy open-air Lagos market"),
 'c25_c': "Balaam standing beside seven stone altars on a high rocky peak, his hands lifted, the tents of Israel spread across the plain below" + VBIB,
 'c25_d': D("crossing his arms and tapping his foot impatiently", "in a busy open-air Lagos market"),
 'c25_e': B("cheerfully holding out a full basket of red tomatoes toward the neighboring stall, beaming", "in a busy open-air Lagos market"),
})

COM(26, ('The Daughters', 'Les filles', 'Las hijas'), [
 ('d1', 'c26_a', 'D', ("Auntie, the new deacon says women shouldn't lead the Tuesday prayer meeting anymore. Just sit down and fan yourself.",
                      "Tantie, le nouveau diacre dit que les femmes ne doivent plus diriger la réunion de prière du mardi. Assieds-toi et évente-toi.",
                      "Tía, el nuevo diácono dice que las mujeres ya no deben dirigir la reunión de oración de los martes. Siéntate y abanícate.")),
 ('b1', 'c26_b', 'B', ("Five sisters stood before Moses. Mahlah, Noah, Hoglah, Milcah and Tirzah. Everybody said, you have no inheritance. They asked anyway.",
                      "Cinq sœurs se sont présentées devant Moïse. Machla, Noa, Hogla, Milca et Thirtsa. Tout le monde disait : vous n'avez pas d'héritage. Elles ont demandé quand même.",
                      "Cinco hermanas se pararon delante de Moisés. Maala, Noa, Hogla, Milca y Tirsa. Todos decían: no tienen herencia. Pidieron de todos modos.")),
 ('b2', 'c26_c', 'B', ("And Moses took it to God. And God said...", "Et Moïse a porté l'affaire devant Dieu. Et Dieu a dit...", "Y Moisés lo llevó a Dios. Y Dios dijo...")),
 ('v1', 'c26_d', 'N', 'V:Numbers 27:7'),
 ('d2', 'c26_e', 'D', ("Speak right? He said that?", "Elles ont raison ? Il a dit ça ?", "¿Dicen bien? ¿Dijo eso?")),
 ('b3', 'c26_f', 'B', ("He said it. Tuesday, seven P.M. I'm leading. The deacon can fan.", "Il l'a dit. Mardi, dix-neuf heures. C'est moi qui dirige. Le diacre peut s'éventer.",
                      "Lo dijo. Martes, siete de la noche. Yo dirijo. El diácono que se abanique.")),
], ('Numbers twenty-six and twenty-seven', 'Nombres vingt-six et vingt-sept', 'Números veintiséis y veintisiete'), {
 'c26_a': D("holding out a paper hand fan with a smug grin", "in a church fellowship hall"),
 'c26_b': B("counting on her fingers one by one with a determined face", "in a church fellowship hall"),
 'c26_c': B("pointing upward with one finger, eyes wide, a dramatic pause", "in a church fellowship hall"),
 'c26_d': "five young Israelite sisters in modest robes and veils standing before Moses and the elders at the tabernacle door, Moses nodding" + VBIB,
 'c26_e': D("dropping a paper hand fan in shock, mouth open", "in a church fellowship hall"),
 'c26_f': B("standing at a small wooden lectern with a microphone, smiling confidently", "in a church fellowship hall"),
})

COM(27, ('My Word', 'Ma parole', 'Mi palabra'), [
 ('d1', 'c27_a', 'D', ("Auntie, you promised jollof to three parties this Saturday. And now your knee hurts. Just cancel. Nobody holds you to it.",
                      "Tantie, tu as promis du jollof à trois fêtes ce samedi. Et maintenant ton genou te fait mal. Annule, c'est tout. Personne ne t'en voudra.",
                      "Tía, prometiste jollof para tres fiestas este sábado. Y ahora te duele la rodilla. Cancela y ya. Nadie te lo va a reclamar.")),
 ('b1', 'c27_b', 'B', ("Numbers thirty. When you open your mouth and vow, you do what came out of your mouth.",
                      "Nombres trente. Quand tu ouvres la bouche pour faire un vœu, tu fais ce qui est sorti de ta bouche.",
                      "Números treinta. Cuando abres la boca y prometes, haces lo que salió de tu boca.")),
 ('v1', 'c27_c', 'N', 'V:Numbers 30:2'),
 ('d2', 'c27_d', 'D', ("Three pots by yourself?", "Trois marmites toute seule ?", "¿Tres ollas tú sola?")),
 ('b2', 'c27_e', 'B', ("Who said by myself? My choir owes me favors. Twelve women, twelve spoons, three pots.",
                      "Qui a dit toute seule ? Ma chorale me doit des services. Douze femmes, douze cuillères, trois marmites.",
                      "¿Quién dijo sola? Mi coro me debe favores. Doce mujeres, doce cucharas, tres ollas.")),
 ('b3', 'c27_f', 'B', ("And next time, I'll promise two.", "Et la prochaine fois, j'en promettrai deux.", "Y la próxima vez prometo dos.")),
], ('Numbers twenty-eight to thirty', 'Nombres vingt-huit à trente', 'Números veintiocho al treinta'), {
 'c27_a': D("leaning on a kitchen counter beside three giant empty cooking pots, smirking", "in a busy home kitchen"),
 'c27_b': B("wincing and holding one knee but pointing firmly with her other hand", "in a busy home kitchen"),
 'c27_c': "an Israelite woman lifting her hands before the altar at the tabernacle, making a vow, golden light" + VBIB,
 'c27_d': D("gesturing at three giant cooking pots with a doubtful face", "in a busy home kitchen"),
 'c27_e': B("waving a large wooden spoon like a conductor's baton, grinning", "in a busy home kitchen full of steam"),
 'c27_f': B("laughing while stirring a giant pot of red jollof rice", "in a busy home kitchen full of steam"),
})

COM(28, ('Found Out', 'Démasqué', 'Descubierto'), [
 ('b1', 'c28_a', 'B', ("Who ate my chin-chin? I left a full jar on this table. Full.", "Qui a mangé mes chin-chin ? J'ai laissé un bocal plein sur cette table. Plein.",
                      "¿Quién se comió mi chin-chin? Dejé un frasco lleno en esta mesa. Lleno.")),
 ('d1', 'c28_b', 'D', ("Not me. Maybe the children. Maybe a rat. Maybe the Holy Spirit was hungry.", "Pas moi. Peut-être les enfants. Peut-être un rat. Peut-être que le Saint-Esprit avait faim.",
                      "Yo no. Quizás los niños. Quizás una rata. Quizás el Espíritu Santo tenía hambre.")),
 ('b2', 'c28_c', 'B', ("Numbers thirty-two. Moses said...", "Nombres trente-deux. Moïse a dit...", "Números treinta y dos. Moisés dijo...")),
 ('v1', 'c28_d', 'N', 'V:Numbers 32:23'),
 ('b3', 'c28_e', 'B', ("Then why is there sugar on your horns?", "Alors pourquoi tu as du sucre sur les cornes ?", "¿Entonces por qué tienes azúcar en los cuernos?")),
 ('d2', 'c28_f', 'D', ("I want a lawyer.", "Je veux un avocat.", "Quiero un abogado.")),
 ('b4', 'c28_e', 'B', ("You have an Advocate. He's on my side.", "Il y a un Avocat. Il est de mon côté.", "Hay un Abogado. Está de mi lado.")),
], ('Numbers thirty-one and thirty-two', 'Nombres trente et un et trente-deux', 'Números treinta y uno y treinta y dos'), {
 'c28_a': B("holding up an empty glass jar in shock, mouth wide open", "in a cozy living room"),
 'c28_b': D("shrugging with exaggerated innocence, hands behind his back", "in a cozy living room"),
 'c28_c': B("opening her Bible with a knowing look over her glasses", "in a cozy living room"),
 'c28_d': "an aged Moses pointing a firm finger at the leaders of Reuben and Gad beside their herds of cattle on the plains east of the Jordan" + VBIB,
 'c28_e': B("pointing triumphantly with a big grin", "in a cozy living room"),
 'c28_f': D("covered in crumbs and sugar on his horns and face, looking guilty", "in a cozy living room"),
})

# ---------------- The Broken Hedge, Season 4: Chidi and Amaka ----------------
HT4 = {22: ('Between the Dead and the Living', 'Entre les morts et les vivants', 'Entre los muertos y los vivos'),
       23: ('Strike or Speak', 'Frapper ou parler', 'Golpear o hablar'),
       24: ('Eyes Opened', 'Les yeux ouverts', 'Ojos abiertos'),
       25: ('No Enchantment', "Point d'enchantement", 'No hay agüero'),
       26: ('Lay Thine Hand', 'Pose ta main', 'Pon tu mano'),
       27: ('The Vow', 'Le vœu', 'El voto'),
       28: ('Wholly Followed', 'Pleinement suivi', 'Siguieron cumplidamente')}
def TH(n):
    t = HT4[n]; k = n - 21
    return ('n0', None, 'N', (f"The Broken Hedge. Season four. Episode {NUM[k-1]}. {t[0]}.", f"La haie brisée. Saison quatre. Épisode {NFR[k-1]}. {t[1]}.",
                              f"El vallado roto. Temporada cuatro. Episodio {NES[k-1]}. {t[2]}."))
def CH(n):
    if n == 28:
        return ('n9', None, 'N', ("The Broken Hedge will return. Comment Received if you are standing in the gap for someone you love. And read along every day, free, on Community Covenant.",
                                  "La haie brisée reviendra. Commente Reçu si tu te tiens à la brèche pour quelqu'un que tu aimes. Et lis avec nous chaque jour, gratuitement, sur Community Covenant.",
                                  "El vallado roto volverá. Comenta Recibido si estás en la brecha por alguien que amas. Y lee con nosotros cada día, gratis, en Community Covenant."))
    t = HT4[n + 1]
    return ('n9', None, 'N', (f"Tomorrow, on The Broken Hedge: {t[0]}. Comment Received if you are crying out for mercy over your family. And read along every day, free, on Community Covenant.",
                              f"Demain, dans La haie brisée : {t[1]}. Commente Reçu si tu cries miséricorde pour ta famille. Et lis avec nous chaque jour, gratuitement, sur Community Covenant.",
                              f"Mañana, en El vallado roto: {t[2]}. Comenta Recibido si clamas por misericordia por tu familia. Y lee con nosotros cada día, gratis, en Community Covenant."))
def HED(n, rows, shots):
    ep(f'hed{n}', 'hed', n, HT4[n], [TH(n), *rows, CH(n)], shots)
SHRINE = "a dark shadowy figure made of black smoke with faint ember eyes, crouched behind an old clay family shrine with cowrie shells and red cloth"

HED(22, [
 ('n1', 'h22_a', 'N', ("Chidi had been working in Abuja for four months. Clean. Steady. Sending money home. And then he met Amaka at a friend's wedding.",
                      "Chidi travaillait à Abuja depuis quatre mois. Sobre. Régulier. Il envoyait de l'argent à la maison. Et puis il a rencontré Amaka au mariage d'un ami.",
                      "Chidi llevaba cuatro meses trabajando en Abuya. Limpio. Estable. Mandando dinero a casa. Y entonces conoció a Amaka en la boda de un amigo.")),
 ('n2', 'h22_b', 'N', ("She was funny. She was smart. She went to church sometimes, she said. But her family, back in the village, still kept the old shrine.",
                      "Elle était drôle. Intelligente. Elle allait à l'église de temps en temps, disait-elle. Mais sa famille, au village, gardait encore l'ancien autel.",
                      "Era graciosa. Inteligente. Iba a la iglesia a veces, decía. Pero su familia, allá en el pueblo, todavía guardaba el viejo santuario.")),
 ('n3', 'h22_c', 'N', ("In the unseen, something old had followed Amaka to Abuja. It did not chase her. It just waited near her, like it had a claim.",
                      "Dans l'invisible, quelque chose d'ancien avait suivi Amaka jusqu'à Abuja. Il ne la poursuivait pas. Il attendait près d'elle, comme s'il avait un droit sur elle.",
                      "En lo invisible, algo antiguo había seguido a Amaka hasta Abuya. No la perseguía. Solo esperaba cerca de ella, como si tuviera un derecho.")),
 ('n4', 'h22_d', 'N', ("Back in Lagos, Mama Nkechi woke at three A.M. with Chidi's name in her mouth. She did not know why. She prayed anyway.",
                      "À Lagos, Maman Nkechi s'est réveillée à trois heures du matin avec le nom de Chidi à la bouche. Elle ne savait pas pourquoi. Elle a prié quand même.",
                      "En Lagos, Mamá Nkechi se despertó a las tres de la mañana con el nombre de Chidi en la boca. No sabía por qué. Oró de todos modos.")),
 ('n5', 'h22_e', 'N', ("In tonight's Cover to Cover, a plague broke out in the camp. And Aaron ran with his censer and stood in the middle of it.",
                      "Dans le Cover to Cover de ce soir, une plaie a éclaté dans le camp. Et Aaron a couru avec son encensoir et s'est tenu au milieu.",
                      "En el Cover to Cover de esta noche, estalló una plaga en el campamento. Y Aarón corrió con su incensario y se paró en medio.")),
 ('v1', 'h22_e', 'N', 'V:Numbers 16:48'),
 ('m1', 'h22_f', 'M', ("Lord, I don't know what is coming for my son. But I will stand between it and him. Every night.",
                      "Seigneur, je ne sais pas ce qui vient contre mon fils. Mais je me tiendrai entre cela et lui. Chaque nuit.",
                      "Señor, no sé qué viene contra mi hijo. Pero me pararé entre eso y él. Cada noche.")),
], {
 'h22_a': f"{CHIDI} laughing with {AMAKA} at an outdoor Nigerian wedding reception under string lights, colorful aso-ebi outfits around them" + DRAMA,
 'h22_b': "an old clay family shrine under a thatched roof in a Nigerian village compound at dusk, cowrie shells, red cloth and small carved figures" + DRAMA,
 'h22_c': f"{SHRINE}, in a dim modern Abuja apartment hallway at night" + VUNSEEN,
 'h22_d': f"{MAMA} sitting up in bed at three in the morning in a dark room, a small oil lamp on the nightstand, eyes wide" + DRAMA,
 'h22_e': "Aaron the high priest running with a smoking censer and standing between the dead and the living in the camp of Israel as the plague stops" + VBIB,
 'h22_f': f"{MAMA} kneeling beside her bed with an oil lamp burning, hands raised, praying fervently at night" + DRAMA,
})

HED(23, [
 ('n1', 'h23_a', 'N', ("Previously, Chidi met Amaka. And Mama Nkechi started standing in the gap at three in the morning.",
                      "Précédemment, Chidi a rencontré Amaka. Et Maman Nkechi a commencé à se tenir à la brèche à trois heures du matin.",
                      "Anteriormente, Chidi conoció a Amaka. Y Mamá Nkechi empezó a pararse en la brecha a las tres de la mañana.")),
 ('n2', 'h23_b', 'N', ("At work, Chidi's supervisor took credit for his report. In front of the whole team. Chidi's hand was already a fist.",
                      "Au travail, le superviseur de Chidi s'est attribué son rapport. Devant toute l'équipe. La main de Chidi était déjà un poing.",
                      "En el trabajo, el supervisor de Chidi se adjudicó su informe. Frente a todo el equipo. La mano de Chidi ya era un puño.")),
 ('n3', 'h23_c', 'N', ("The old Chidi would have swung. Or walked out and found a bottle. In the unseen, something was waiting for exactly that.",
                      "L'ancien Chidi aurait frappé. Ou il serait sorti trouver une bouteille. Dans l'invisible, quelque chose attendait exactement ça.",
                      "El viejo Chidi habría golpeado. O se habría ido a buscar una botella. En lo invisible, algo estaba esperando exactamente eso.")),
 ('n4', 'h23_d', 'N', ("In tonight's Cover to Cover, God told Moses to speak to the rock. Moses was so angry, he struck it. Twice. Water came out. But Moses lost the promised land.",
                      "Dans le Cover to Cover de ce soir, Dieu a dit à Moïse de parler au rocher. Moïse était si en colère qu'il l'a frappé. Deux fois. L'eau est sortie. Mais Moïse a perdu le pays promis.",
                      "En el Cover to Cover de esta noche, Dios le dijo a Moisés que le hablara a la peña. Moisés estaba tan enojado que la golpeó. Dos veces. Salió agua. Pero Moisés perdió la tierra prometida.")),
 ('v1', 'h23_d', 'N', 'V:Numbers 20:11'),
 ('c1', 'h23_e', 'C', ("Sir, I'd like to show the team my working files for that report. So we can all learn the method.",
                      "Monsieur, j'aimerais montrer à l'équipe mes fichiers de travail pour ce rapport. Pour que tout le monde apprenne la méthode.",
                      "Señor, me gustaría mostrarle al equipo mis archivos de trabajo de ese informe. Para que todos aprendamos el método.")),
 ('n5', 'h23_f', 'N', ("He spoke. He didn't strike. And that night, for the first time, he told Amaka about Lagos. About the drinking. About his mother's prayers. She listened. And she cried.",
                      "Il a parlé. Il n'a pas frappé. Et ce soir-là, pour la première fois, il a parlé de Lagos à Amaka. De l'alcool. Des prières de sa mère. Elle a écouté. Et elle a pleuré.",
                      "Habló. No golpeó. Y esa noche, por primera vez, le contó a Amaka de Lagos. De la bebida. De las oraciones de su madre. Ella escuchó. Y lloró.")),
], {
 'h23_a': f"{MAMA} kneeling in prayer at dawn beside a window, oil lamp still burning" + DRAMA,
 'h23_b': f"{CHIDI} standing in a modern Abuja office meeting room with his fist clenched at his side, jaw tight, as a smug supervisor in a suit presents at a screen" + DRAMA,
 'h23_c': "a shadowy smoke figure with ember eyes leaning in close behind a young man in a meeting room, whispering in his ear" + VUNSEEN,
 'h23_d': "Moses striking a great rock twice with his staff in anger, water bursting out over the thirsty crowd of Israel" + VBIB,
 'h23_e': f"{CHIDI} standing calmly in a meeting room holding up a laptop, speaking with an open hand, coworkers looking surprised" + DRAMA,
 'h23_f': f"{CHIDI} and {AMAKA} sitting on a balcony bench at night overlooking the lights of Abuja, she wipes a tear as he speaks" + DRAMA,
})

HED(24, [
 ('n1', 'h24_a', 'N', ("Previously, Chidi spoke instead of striking. And he told Amaka the whole truth about his past.",
                      "Précédemment, Chidi a parlé au lieu de frapper. Et il a dit à Amaka toute la vérité sur son passé.",
                      "Anteriormente, Chidi habló en lugar de golpear. Y le contó a Amaka toda la verdad sobre su pasado.")),
 ('n2', 'h24_b', 'N', ("For Christmas, Amaka invited him to her village to meet her father. They drove six hours. Ten minutes from the village, the car died. Right on the road.",
                      "Pour Noël, Amaka l'a invité dans son village pour rencontrer son père. Six heures de route. À dix minutes du village, la voiture est tombée en panne. En pleine route.",
                      "Para Navidad, Amaka lo invitó a su pueblo para conocer a su padre. Manejaron seis horas. A diez minutos del pueblo, el carro se murió. En plena carretera.")),
 ('n3', 'h24_c', 'N', ("Chidi got out, frustrated. And standing there on the red dirt road, he felt it. Something on the other side of that village did not want him there.",
                      "Chidi est sorti, agacé. Et debout sur cette route de terre rouge, il l'a senti. Quelque chose de l'autre côté de ce village ne voulait pas de lui.",
                      "Chidi se bajó, frustrado. Y parado en ese camino de tierra roja, lo sintió. Algo al otro lado de ese pueblo no lo quería allí.")),
 ('n4', 'h24_d', 'N', ("In tonight's Cover to Cover, Balaam's donkey stopped three times on the road. He beat her. Then God opened his eyes.",
                      "Dans le Cover to Cover de ce soir, l'ânesse de Balaam s'est arrêtée trois fois sur la route. Il l'a frappée. Puis Dieu lui a ouvert les yeux.",
                      "En el Cover to Cover de esta noche, la burra de Balaam se detuvo tres veces en el camino. Él le pegó. Luego Dios le abrió los ojos.")),
 ('v1', 'h24_d', 'N', 'V:Numbers 22:31'),
 ('c1', 'h24_e', 'C', ("Amaka. Before we go in, can we pray? Right here, by the car.", "Amaka. Avant d'entrer, on peut prier ? Ici, à côté de la voiture.",
                      "Amaka. Antes de entrar, ¿podemos orar? Aquí, junto al carro.")),
 ('n5', 'h24_f', 'N', ("They prayed on the side of the road. Hand in hand. When they finished, the engine started on the first try. In the unseen, a warrior angel stood in the road between them and the shrine. Sword drawn.",
                      "Ils ont prié au bord de la route. Main dans la main. Quand ils ont fini, le moteur a démarré du premier coup. Dans l'invisible, un ange guerrier se tenait sur la route entre eux et l'autel. L'épée tirée.",
                      "Oraron a la orilla del camino. De la mano. Cuando terminaron, el motor arrancó al primer intento. En lo invisible, un ángel guerrero estaba parado en el camino entre ellos y el santuario. Espada desenvainada.")),
], {
 'h24_a': f"{CHIDI} and {AMAKA} loading a small travel bag into the trunk of a car outside an Abuja apartment at dawn" + DRAMA,
 'h24_b': "an old gray sedan stopped on a red dirt road between tall palm trees in the Nigerian countryside, steam rising from under its hood, late afternoon" + DRAMA,
 'h24_c': f"{CHIDI} standing beside a broken-down car on a red dirt road, staring uneasily toward a distant village through the palm trees" + DRAMA,
 'h24_d': "Balaam on his donkey on a narrow path between vineyard walls, his eyes opened, falling on his face before a radiant angel with a drawn sword" + VBIB,
 'h24_e': f"{CHIDI} holding out his hand to {AMAKA} beside a car on a red dirt road among palm trees, golden hour" + DRAMA,
 'h24_f': "a towering warrior angel in white and gold armor with a sword of light standing on a red dirt road between palm trees, facing a distant village" + VUNSEEN,
})

HED(25, [
 ('n1', 'h25_a', 'N', ("Previously, the car died outside Amaka's village. Chidi and Amaka prayed by the road. And an angel stood in the way.",
                      "Précédemment, la voiture est tombée en panne devant le village d'Amaka. Chidi et Amaka ont prié au bord de la route. Et un ange s'est tenu sur le chemin.",
                      "Anteriormente, el carro se murió a la entrada del pueblo de Amaka. Chidi y Amaka oraron junto al camino. Y un ángel se paró en el camino.")),
 ('n2', 'h25_b', 'N', ("Amaka's father was kind. Proud. He fed them well. Then, on the second night, he said, Before you marry my daughter, you will greet our fathers. At the shrine. It is only respect.",
                      "Le père d'Amaka était gentil. Fier. Il les a bien nourris. Puis, la deuxième nuit, il a dit : Avant d'épouser ma fille, tu salueras nos pères. À l'autel. Ce n'est que du respect.",
                      "El padre de Amaka era amable. Orgulloso. Les dio bien de comer. Luego, la segunda noche, dijo: Antes de casarte con mi hija, saludarás a nuestros padres. En el santuario. Es solo respeto.")),
 ('n3', 'h25_c', 'N', ("In tonight's Cover to Cover, Balaam couldn't curse Israel. So the enemy changed plans. He invited them to a feast. To eat with the gods. And Israel bowed.",
                      "Dans le Cover to Cover de ce soir, Balaam n'a pas pu maudire Israël. Alors l'ennemi a changé de plan. Il les a invités à un festin. Pour manger avec les dieux. Et Israël s'est prosterné.",
                      "En el Cover to Cover de esta noche, Balaam no pudo maldecir a Israel. Así que el enemigo cambió de plan. Los invitó a un banquete. A comer con los dioses. E Israel se inclinó.")),
 ('v1', 'h25_d', 'N', 'V:Numbers 25:2'),
 ('c1', 'h25_e', 'C', ("Sir, I honor you. I honor your fathers. I will carry your yams, I will build you a fence, I will call you Papa. But I cannot bow there. My hedge is Jesus.",
                      "Monsieur, je vous honore. J'honore vos pères. Je porterai vos ignames, je vous construirai une clôture, je vous appellerai Papa. Mais je ne peux pas me prosterner là. Ma haie, c'est Jésus.",
                      "Señor, lo honro. Honro a sus padres. Le cargaré sus ñames, le construiré una cerca, lo llamaré Papá. Pero no puedo inclinarme allí. Mi vallado es Jesús.")),
 ('n4', 'h25_f', 'N', ("The room went silent. Then Amaka stood up beside him. And she said, Papa, me too.",
                      "La pièce est devenue silencieuse. Puis Amaka s'est levée à côté de lui. Et elle a dit : Papa, moi aussi.",
                      "El cuarto quedó en silencio. Entonces Amaka se puso de pie junto a él. Y dijo: Papá, yo también.")),
 ('v2', 'h25_g', 'N', 'V:Numbers 23:23'),
], {
 'h25_a': "a towering warrior angel with a sword of light standing guard at the gate of a Nigerian village compound at night" + VUNSEEN,
 'h25_b': f"a dignified older Nigerian man in a red chief's cap and patterned wrapper speaking seriously to {CHIDI} across a low table of food in a village house lit by a lantern" + DRAMA,
 'h25_c': "Israelite men feasting and bowing before a carved Moabite idol at a pagan festival on the plains, firelight" + VBIB,
 'h25_d': "Israelite men bowing low before a stone idol of Baal-peor surrounded by Moabite women and sacrificial fires" + VBIB,
 'h25_e': f"{CHIDI} standing respectfully with his hand on his chest before an older Nigerian man in a red chief's cap, lantern light, village house" + DRAMA,
 'h25_f': f"{AMAKA} rising to her feet beside {CHIDI} in a lantern-lit village house, her father staring in surprise" + DRAMA,
 'h25_g': f"{SHRINE}, shrinking back as golden light falls across the compound" + VUNSEEN,
})

HED(26, [
 ('n1', 'h26_a', 'N', ("Previously, Chidi refused to bow at the shrine. And Amaka stood up beside him.",
                      "Précédemment, Chidi a refusé de se prosterner à l'autel. Et Amaka s'est levée à côté de lui.",
                      "Anteriormente, Chidi se negó a inclinarse en el santuario. Y Amaka se puso de pie junto a él.")),
 ('n2', 'h26_b', 'N', ("Her father told them to leave before morning. The drive back to Abuja was six hours of quiet. Amaka didn't stop crying.",
                      "Son père leur a dit de partir avant le matin. Le retour à Abuja a été six heures de silence. Amaka n'arrêtait pas de pleurer.",
                      "Su padre les dijo que se fueran antes del amanecer. El regreso a Abuya fueron seis horas de silencio. Amaka no paraba de llorar.")),
 ('n3', 'h26_c', 'N', ("Chidi called the only man he knew who had been through fire and come out. His father.",
                      "Chidi a appelé le seul homme qu'il connaissait qui était passé par le feu et en était sorti. Son père.",
                      "Chidi llamó al único hombre que conocía que había pasado por el fuego y salido. Su padre.")),
 ('e1', 'h26_d', 'E', ("Son, I hid things from your mother for a year and almost lost everything. You told the truth in front of her father. You're already a better man than I was at your age.",
                      "Mon fils, j'ai caché des choses à ta mère pendant un an et j'ai failli tout perdre. Toi, tu as dit la vérité devant son père. Tu es déjà un homme meilleur que moi à ton âge.",
                      "Hijo, yo le escondí cosas a tu madre durante un año y casi lo pierdo todo. Tú dijiste la verdad delante de su padre. Ya eres mejor hombre de lo que yo era a tu edad.")),
 ('n4', 'h26_e', 'N', ("In tonight's Cover to Cover, Moses was about to leave. And God told him to lay his hand on the next man.",
                      "Dans le Cover to Cover de ce soir, Moïse allait partir. Et Dieu lui a dit de poser la main sur l'homme suivant.",
                      "En el Cover to Cover de esta noche, Moisés estaba por partir. Y Dios le dijo que pusiera su mano sobre el siguiente hombre.")),
 ('v1', 'h26_e', 'N', 'V:Numbers 27:18'),
 ('n5', 'h26_f', 'N', ("That weekend, Emeka flew to Abuja. Father and son knelt in a small apartment. And Emeka laid his hand on his son's head and prayed the prayer his own father never prayed for him.",
                      "Ce week-end-là, Emeka a pris l'avion pour Abuja. Le père et le fils se sont agenouillés dans un petit appartement. Et Emeka a posé la main sur la tête de son fils et a fait la prière que son propre père n'avait jamais faite pour lui.",
                      "Ese fin de semana, Emeka voló a Abuya. Padre e hijo se arrodillaron en un pequeño apartamento. Y Emeka puso su mano sobre la cabeza de su hijo e hizo la oración que su propio padre nunca hizo por él.")),
], {
 'h26_a': f"{AMAKA} and {CHIDI} standing side by side in a lantern-lit village house, holding hands, facing her stern father" + DRAMA,
 'h26_b': f"{AMAKA} crying quietly in the passenger seat of a car on a long highway at dawn, {CHIDI} driving with a heavy face" + DRAMA,
 'h26_c': f"{CHIDI} sitting on the edge of his bed in a small Abuja apartment at night, phone to his ear, head bowed" + DRAMA,
 'h26_d': f"{EMEKA} on the phone in his Lagos living room at night, speaking earnestly with emotion" + DRAMA,
 'h26_e': "an aged Moses laying his hand on the head of the kneeling young warrior Joshua before the high priest and the congregation of Israel" + VBIB,
 'h26_f': f"{EMEKA} with his hand on the head of {CHIDI} as both kneel in a small apartment living room, eyes closed in prayer, warm lamp light" + DRAMA,
})

HED(27, [
 ('n1', 'h27_a', 'N', ("Previously, Emeka laid his hand on his son and prayed. The prayer that skipped a generation finally landed.",
                      "Précédemment, Emeka a posé la main sur son fils et a prié. La prière qui avait sauté une génération est enfin arrivée.",
                      "Anteriormente, Emeka puso su mano sobre su hijo y oró. La oración que se saltó una generación por fin llegó.")),
 ('n2', 'h27_b', 'N', ("Two weeks later, Amaka's mother called. Her father was sick. And the village dibia said it was because Amaka had shamed the ancestors.",
                      "Deux semaines plus tard, la mère d'Amaka a appelé. Son père était malade. Et le dibia du village disait que c'était parce qu'Amaka avait fait honte aux ancêtres.",
                      "Dos semanas después llamó la madre de Amaka. Su padre estaba enfermo. Y el dibia del pueblo decía que era porque Amaka había avergonzado a los antepasados.")),
 ('n3', 'h27_c', 'N', ("The pressure was heavy. Go back. Bow once. Just once, and he'll get better. Amaka almost went.",
                      "La pression était lourde. Rentre. Prosterne-toi une fois. Une seule fois, et il guérira. Amaka a failli y aller.",
                      "La presión era pesada. Regresa. Inclínate una vez. Solo una vez y se mejorará. Amaka casi fue.")),
 ('n4', 'h27_d', 'N', ("In tonight's Cover to Cover, God said a vow binds the soul. What comes out of your mouth before the Lord, you keep.",
                      "Dans le Cover to Cover de ce soir, Dieu a dit qu'un vœu lie l'âme. Ce qui sort de ta bouche devant l'Éternel, tu le tiens.",
                      "En el Cover to Cover de esta noche, Dios dijo que un voto ata el alma. Lo que sale de tu boca delante del Señor, lo cumples.")),
 ('v1', 'h27_d', 'N', 'V:Numbers 30:2'),
 ('n5', 'h27_e', 'N', ("Amaka remembered what she said in that room. Papa, me too. She took it as her vow. And instead of going to the shrine, she went to the hospital in Enugu. With a Bible and pepper soup.",
                      "Amaka s'est souvenue de ce qu'elle avait dit dans cette pièce. Papa, moi aussi. Elle l'a pris comme son vœu. Et au lieu d'aller à l'autel, elle est allée à l'hôpital d'Enugu. Avec une Bible et une soupe pimentée.",
                      "Amaka recordó lo que dijo en ese cuarto. Papá, yo también. Lo tomó como su voto. Y en lugar de ir al santuario, fue al hospital de Enugu. Con una Biblia y sopa picante.")),
 ('m1', 'h27_f', 'M', ("Back in Lagos, Mama Nkechi got a stranger's number from Chidi. She called a woman she had never met, and said, My sister, I am praying with you for your husband. Every night.",
                      "À Lagos, Maman Nkechi a eu par Chidi le numéro d'une inconnue. Elle a appelé une femme qu'elle n'avait jamais rencontrée et a dit : Ma sœur, je prie avec toi pour ton mari. Chaque nuit.",
                      "En Lagos, Mamá Nkechi consiguió por Chidi el número de una desconocida. Llamó a una mujer que nunca había visto y le dijo: Hermana mía, oro contigo por tu esposo. Cada noche.")),
], {
 'h27_a': f"{EMEKA} and {CHIDI} hugging at an airport departure gate in Abuja" + DRAMA,
 'h27_b': f"{AMAKA} on the phone in a small apartment kitchen, her face full of fear" + DRAMA,
 'h27_c': f"{AMAKA} sitting on her bed with a packed travel bag at her feet, staring at the floor, torn" + DRAMA,
 'h27_d': "an Israelite woman with her hand lifted before the altar of the tabernacle, making a solemn vow, a priest listening" + VBIB,
 'h27_e': f"{AMAKA} sitting at a hospital bedside in Enugu, holding a Bible and a covered pot, beside an older Nigerian man asleep in the bed" + DRAMA,
 'h27_f': f"{MAMA} on an old mobile phone in her small Lagos living room at night, eyes closed in prayer, an oil lamp beside her" + DRAMA,
})

HED(28, [
 ('n1', 'h28_a', 'N', ("Previously, Amaka kept her vow and went to her father's hospital bed with a Bible. And two mothers who had never met started praying together.",
                      "Précédemment, Amaka a tenu son vœu et est allée au chevet de son père avec une Bible. Et deux mères qui ne s'étaient jamais rencontrées ont commencé à prier ensemble.",
                      "Anteriormente, Amaka cumplió su voto y fue a la cama de hospital de su padre con una Biblia. Y dos madres que nunca se habían conocido empezaron a orar juntas.")),
 ('n2', 'h28_b', 'N', ("On the ninth night, Amaka's father woke up and asked for her. Not the dibia. Her. He said, Read me what you are reading.",
                      "La neuvième nuit, le père d'Amaka s'est réveillé et l'a demandée. Pas le dibia. Elle. Il a dit : Lis-moi ce que tu lis.",
                      "La novena noche, el padre de Amaka despertó y preguntó por ella. No por el dibia. Por ella. Dijo: Léeme lo que estás leyendo.")),
 ('n3', 'h28_c', 'N', ("She read him Numbers. The spies. The giants. Two men who did not bow to fear.",
                      "Elle lui a lu les Nombres. Les espions. Les géants. Deux hommes qui ne se sont pas inclinés devant la peur.",
                      "Le leyó Números. Los espías. Los gigantes. Dos hombres que no se inclinaron ante el miedo.")),
 ('v1', 'h28_d', 'N', 'V:Numbers 32:12'),
 ('n4', 'h28_e', 'N', ("He got better. Slowly. And one month later, he sent his son to break down the old shrine. He said, My daughter has a God who visits hospitals. Mine never did.",
                      "Il s'est rétabli. Lentement. Et un mois plus tard, il a envoyé son fils démolir l'ancien autel. Il a dit : Ma fille a un Dieu qui visite les hôpitaux. Le mien ne l'a jamais fait.",
                      "Se mejoró. Despacio. Y un mes después mandó a su hijo a derribar el viejo santuario. Dijo: Mi hija tiene un Dios que visita hospitales. El mío nunca lo hizo.")),
 ('n5', 'h28_f', 'N', ("In the unseen, the thing that had followed Amaka to Abuja had no claim left. No altar. No bow. No vow. It went back to the red dirt. And it did not come back.",
                      "Dans l'invisible, la chose qui avait suivi Amaka jusqu'à Abuja n'avait plus aucun droit. Pas d'autel. Pas de prosternation. Pas de vœu. Elle est retournée dans la terre rouge. Et elle n'est pas revenue.",
                      "En lo invisible, lo que había seguido a Amaka hasta Abuya ya no tenía ningún derecho. Ni altar. Ni reverencia. Ni voto. Volvió a la tierra roja. Y no regresó.")),
 ('m1', 'h28_g', 'M', ("The hedge is not only around my house now. It is around hers. Thank You, Father. It's already done.",
                      "La haie n'entoure plus seulement ma maison. Elle entoure aussi la sienne. Merci, Père. C'est déjà fait.",
                      "El vallado ya no está solo alrededor de mi casa. Está alrededor de la suya. Gracias, Padre. Ya está hecho.")),
], {
 'h28_a': f"{AMAKA} reading a Bible aloud at a hospital bedside at night, a sleeping older Nigerian man in the bed, soft lamp light" + DRAMA,
 'h28_b': f"an older Nigerian man in a hospital bed opening his eyes and reaching for the hand of {AMAKA}, who leans in, surprised" + DRAMA,
 'h28_c': f"{AMAKA} reading from an open Bible to her father who is propped up on pillows in a hospital bed, both smiling faintly" + DRAMA,
 'h28_d': "Caleb and Joshua, two strong Israelite men, standing together on a hill overlooking the promised land with staffs in hand, golden sunlight" + VBIB,
 'h28_e': "a young Nigerian man pulling apart an old clay shrine with a thatched roof in a village compound in morning sunlight, broken clay pots on the ground" + DRAMA,
 'h28_f': "a shadowy smoke figure sinking down into red earth and vanishing as golden sunlight breaks over a Nigerian village" + VUNSEEN,
 'h28_g': f"{MAMA} smiling with tears, hands lifted, kneeling beside her glowing oil lamp at dawn" + DRAMA,
})

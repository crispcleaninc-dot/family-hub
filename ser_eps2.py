"""Week 2 (Cover to Cover Days 36-42, Dec 27 - Jan 2): Auntie Bisi vs. the Devil eps 8-14, The Broken Hedge season 2 (Chidi)."""
import sys
sys.path.insert(0, '/home/claude/war')
from ser_eps import (E, ep, BISI, DEVIL, FUN, VBIB, DRAMA, VUNSEEN, EMEKA, ADA, MAMA, CHIDI, VOICES)

TOBI = "a flashy Nigerian young man about twenty-two with bleached tips in his hair, gold chain and designer t-shirt"
NUM = ['one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen']
NFR = ['un', 'deux', 'trois', 'quatre', 'cinq', 'six', 'sept', 'huit', 'neuf', 'dix', 'onze', 'douze', 'treize', 'quatorze']
NES = ['uno', 'dos', 'tres', 'cuatro', 'cinco', 'seis', 'siete', 'ocho', 'nueve', 'diez', 'once', 'doce', 'trece', 'catorce']

def TC(n, t):
    return ('n0', None, 'N', (f"Auntie Bisi versus the Devil. Episode {NUM[n-1]}. {t[0]}.", f"Tantie Bisi contre le Diable. Épisode {NFR[n-1]}. {t[1]}.",
                              f"La Tía Bisi contra el Diablo. Episodio {NES[n-1]}. {t[2]}."))
def CC(n, r):
    last = n == 14
    return ('n9', None, 'N', (f"Tonight in Cover to Cover, {r[0]}. Comment Received if Auntie said it right. " + ("Auntie Bisi will be back." if last else "And follow for tomorrow's round."),
                              f"Ce soir dans Cover to Cover, {r[1]}. Commente Reçu si Tantie a bien parlé. " + ("Tantie Bisi reviendra." if last else "Et abonne-toi pour la suite demain."),
                              f"Esta noche en Cover to Cover, {r[2]}. Comenta Recibido si la Tía lo dijo bien. " + ("La Tía Bisi volverá." if last else "Y síguenos para la próxima ronda mañana.")))
def COM(n, t, rows, reading, shots):
    ep(f'com{n}', 'com', n, t, [TC(n, t), *rows, CC(n, reading)], shots)

COM(8, ('Before the Meeting', 'Avant la réunion', 'Antes de la reunión'), [
 ('d1', 'c8_a', 'D', ("Mama, the church board meeting is in one hour. Relax. Have one small glass of palm wine first. For your nerves.",
                      "Maman, la réunion du conseil de l'église est dans une heure. Détends-toi. Prends un petit verre de vin de palme d'abord. Pour tes nerfs.",
                      "Mamá, la reunión de la junta de la iglesia es en una hora. Relájate. Tómate una copita de vino de palma primero. Para los nervios.")),
 ('b1', 'c8_b', 'B', ("My nerves? My nerves are covered by the blood. And before the priests went in to serve, God said this.",
                      "Mes nerfs ? Mes nerfs sont couverts par le sang. Et avant que les sacrificateurs entrent pour servir, Dieu a dit ceci.",
                      "¿Mis nervios? Mis nervios están cubiertos por la sangre. Y antes de que los sacerdotes entraran a servir, Dios dijo esto.")),
 ('v1', 'c8_c', 'N', 'V:Leviticus 10:9'),
 ('b2', 'c8_d', 'B', ("Take your palm wine. Bring me zobo. I am going to that meeting with a clear head and a loud voice.",
                      "Garde ton vin de palme. Apporte-moi du bissap. Je vais à cette réunion avec la tête claire et une voix forte.",
                      "Llévate tu vino de palma. Tráeme jugo de jamaica. Voy a esa reunión con la cabeza clara y la voz fuerte.")),
 ('d2', 'c8_d', 'D', ("A loud voice? Mama, the pastor is in that meeting.", "Une voix forte ? Maman, le pasteur est dans cette réunion.", "¿La voz fuerte? Mamá, el pastor está en esa reunión.")),
 ('b3', 'c8_d', 'B', ("Exactly. He needs to hear me.", "Justement. Il a besoin de m'entendre.", "Exacto. Necesita escucharme.")),
], ('Leviticus ten to twelve', 'Lévitique dix à douze', 'Levítico diez al doce'), {
 'c8_a': f"{DEVIL} holding out a calabash cup of palm wine with a sly grin toward {BISI}, who is dressed for church holding a handbag, living room" + FUN,
 'c8_b': f"{BISI} pushing a cup away with one hand and raising a big Bible with the other, eyebrows raised, living room" + FUN,
 'c8_c': "young Israelite priests in white linen washing at a bronze basin before entering the tent of meeting, morning light" + VBIB,
 'c8_d': f"{BISI} drinking a tall glass of deep red hibiscus drink with satisfaction while {DEVIL} stands holding the rejected cup, looking defeated" + FUN,
})
COM(9, ('Plague in the House', 'La plaie dans la maison', 'La plaga en la casa'), [
 ('n1', 'c9_a', 'N', ("Auntie Bisi noticed a dark spot on her kitchen wall. And the spot was grinning.", "Tantie Bisi a remarqué une tache sombre sur le mur de sa cuisine. Et la tache souriait.", "La Tía Bisi vio una mancha oscura en la pared de su cocina. Y la mancha estaba sonriendo.")),
 ('d1', 'c9_a', 'D', ("Don't mind me, Mama. I'm just a small stain. Ignore me. I will grow quietly.", "Ne fais pas attention à moi, Maman. Je suis juste une petite tache. Ignore-moi. Je vais grandir tranquillement.", "No me hagas caso, Mamá. Solo soy una manchita. Ignórame. Voy a crecer calladito.")),
 ('b1', 'c9_b', 'B', ("Grow quietly? In my house? The Bible already told me what to say about you.", "Grandir tranquillement ? Dans ma maison ? La Bible m'a déjà dit quoi dire sur toi.", "¿Crecer calladito? ¿En mi casa? La Biblia ya me dijo qué decir de ti.")),
 ('v1', 'c9_c', 'N', 'V:Leviticus 14:35'),
 ('b2', 'c9_d', 'B', ("I have told the priest. I have told my pastor. And now I am telling my bleach.", "J'ai prévenu le sacrificateur. J'ai prévenu mon pasteur. Et maintenant je préviens mon eau de javel.", "Ya le avisé al sacerdote. Ya le avisé a mi pastor. Y ahora le aviso a mi cloro.")),
 ('d2', 'c9_d', 'D', ("Mama, not the bleach! Not the bleach!", "Maman, pas la javel ! Pas la javel !", "¡Mamá, el cloro no! ¡El cloro no!")),
], ('Leviticus thirteen and fourteen', 'Lévitique treize et quatorze', 'Levítico trece y catorce'), {
 'c9_a': f"a small comedic red face with tiny black horns peeking out of a dark mold stain on a kitchen wall, {BISI} squinting at it closely" + FUN,
 'c9_b': f"{BISI} in her kitchen pointing an accusing finger at a stain on the wall, holding a Bible against her chest" + FUN,
 'c9_c': "an Israelite man showing a priest in white linen a strange greenish stain on the stone wall of his house" + VBIB,
 'c9_d': f"{BISI} in yellow rubber gloves scrubbing a kitchen wall with a brush and a bottle of bleach while {DEVIL} runs out the kitchen door in panic" + FUN,
})
COM(10, ('Send Him to the Wilderness', 'Envoie-le au désert', 'Mándalo al desierto'), [
 ('d1', 'c10_a', 'D', ("Mama, everybody at church is saying the choir fight was your fault. You should carry it. Say sorry for everything.",
                       "Maman, tout le monde à l'église dit que la dispute de la chorale, c'est ta faute. Tu devrais porter ça. Demande pardon pour tout.",
                       "Mamá, todos en la iglesia dicen que la pelea del coro fue tu culpa. Deberías cargar con eso. Pide perdón por todo.")),
 ('b1', 'c10_b', 'B', ("I will say sorry for what I did. Not for what you did. Blame has a place to go. Listen.",
                       "Je demanderai pardon pour ce que j'ai fait. Pas pour ce que toi tu as fait. La faute a un endroit où aller. Écoute.",
                       "Pediré perdón por lo que yo hice. No por lo que hiciste tú. La culpa tiene a dónde ir. Escucha.")),
 ('v1', 'c10_c', 'N', 'V:Leviticus 16:21'),
 ('b2', 'c10_d', 'B', ("Jesus carried mine. So this one is for you. I bought you a goat. Take it to the wilderness. Go.",
                       "Jésus a porté la mienne. Alors celle-ci, c'est pour toi. Je t'ai acheté une chèvre. Emmène-la au désert. Va.",
                       "Jesús cargó la mía. Así que esta es para ti. Te compré una cabra. Llévala al desierto. Vete.")),
 ('d2', 'c10_d', 'D', ("Mama, where am I going to find a wilderness in Detroit?", "Maman, où est-ce que je vais trouver un désert à Detroit ?", "Mamá, ¿dónde voy a encontrar un desierto en Detroit?")),
 ('b3', 'c10_d', 'B', ("Have you seen the parking lot at the mall on Christmas Eve? Go.", "Tu as vu le parking du centre commercial la veille de Noël ? Va.", "¿Has visto el estacionamiento del centro comercial en Nochebuena? Vete.")),
], ('Leviticus fifteen and sixteen', 'Lévitique quinze et seize', 'Levítico quince y dieciséis'), {
 'c10_a': f"{DEVIL} whispering behind a church choir loft while {BISI} in a choir robe folds her arms, church sanctuary" + FUN,
 'c10_b': f"{BISI} in a choir robe turning to face someone with a stern raised finger, church sanctuary" + FUN,
 'c10_c': "an Israelite high priest in white linen laying both hands on a goat's head while a man stands ready to lead it into the desert" + VBIB,
 'c10_d': f"{BISI} handing the rope of a small white goat to a shocked {DEVIL} on a snowy Detroit sidewalk" + FUN,
})
COM(11, ('Rise Up', 'Lève-toi', 'Levántate'), [
 ('n1', 'c11_a', 'N', ("Sunday morning. Auntie Bisi came into church. And the devil was sitting in her seat.", "Dimanche matin. Tantie Bisi est entrée dans l'église. Et le diable était assis à sa place.", "Domingo en la mañana. La Tía Bisi entró a la iglesia. Y el diablo estaba sentado en su asiento.")),
 ('d1', 'c11_a', 'D', ("First come, first served, Mama. Find another seat.", "Premier arrivé, premier servi, Maman. Trouve une autre place.", "El que llega primero, se sienta primero, Mamá. Búscate otro asiento.")),
 ('b1', 'c11_b', 'B', ("First come? I have been sitting in this seat since before your horns grew. Leviticus nineteen. Read it.",
                       "Premier arrivé ? Je suis assise à cette place depuis avant que tes cornes poussent. Lévitique dix-neuf. Lis.",
                       "¿El que llega primero? Me siento en este asiento desde antes de que te salieran los cuernos. Levítico diecinueve. Léelo.")),
 ('v1', 'c11_c', 'N', 'V:Leviticus 19:32'),
 ('b2', 'c11_d', 'B', ("Rise up. Gray hair. Old woman. It is all in the verse. Stand up.", "Lève-toi. Cheveux blancs. Vieille femme. Tout est dans le verset. Debout.", "Levántate. Canas. Mujer mayor. Todo está en el versículo. Arriba.")),
 ('d2', 'c11_d', 'D', ("But Mama, your hair is under the gele. I cannot see any gray.", "Mais Maman, tes cheveux sont sous le foulard. Je ne vois aucun cheveu blanc.", "Pero Mamá, tu cabello está debajo del turbante. No veo ninguna cana.")),
 ('b3', 'c11_d', 'B', ("Do you want me to take it off? Because if this gele comes off, you will need deliverance.",
                       "Tu veux que je l'enlève ? Parce que si ce foulard tombe, c'est toi qui auras besoin de délivrance.",
                       "¿Quieres que me lo quite? Porque si este turbante se cae, el que va a necesitar liberación eres tú.")),
], ('Leviticus seventeen to nineteen', 'Lévitique dix-sept à dix-neuf', 'Levítico diecisiete al diecinueve'), {
 'c11_a': f"{DEVIL} lounging comfortably in a church pew with his arm across the back, smirking, while {BISI} stands in the aisle glaring down at him" + FUN,
 'c11_b': f"{BISI} in the church aisle holding up an open Bible toward someone seated, one hand on her hip" + FUN,
 'c11_c': "a young Israelite man standing up respectfully as a white-haired elder walks past him in the desert camp" + VBIB,
 'c11_d': f"{BISI} reaching up dramatically toward her tall gele headwrap while {DEVIL} scrambles out of the church pew in fear" + FUN,
})
COM(12, ('Delete the App', "Supprime l'appli", 'Borra la app'), [
 ('d1', 'c12_a', 'D', ("Mama, I installed a new app on your phone. Daily horoscope. Very accurate. It says today you will meet a tall dark stranger.",
                       "Maman, j'ai installé une nouvelle appli sur ton téléphone. Horoscope du jour. Très précis. Il dit qu'aujourd'hui tu vas rencontrer un grand inconnu.",
                       "Mamá, te instalé una app nueva en el teléfono. Horóscopo diario. Muy acertado. Dice que hoy vas a conocer a un desconocido alto y oscuro.")),
 ('b1', 'c12_b', 'B', ("The only tall dark stranger I see today is you. And God already told me what to do with your app.",
                       "Le seul grand inconnu que je vois aujourd'hui, c'est toi. Et Dieu m'a déjà dit quoi faire de ton appli.",
                       "El único desconocido alto y oscuro que veo hoy eres tú. Y Dios ya me dijo qué hacer con tu app.")),
 ('v1', 'c12_c', 'N', 'V:Leviticus 20:6'),
 ('b2', 'c12_d', 'B', ("Press and hold. Delete. Are you sure? Yes. I am very sure.", "J'appuie longtemps. Supprimer. Êtes-vous sûr ? Oui. Très sûre.", "Mantengo presionado. Borrar. ¿Estás seguro? Sí. Segurísima.")),
 ('d2', 'c12_d', 'D', ("Mama, I have twelve more apps.", "Maman, j'ai encore douze applis.", "Mamá, tengo doce apps más.")),
 ('b3', 'c12_d', 'B', ("And I have twelve more fingers. Bring them.", "Et moi, j'ai encore des doigts. Apporte-les.", "Y yo tengo más dedos. Tráelas.")),
], ('Leviticus twenty to twenty-two', 'Lévitique vingt à vingt-deux', 'Levítico veinte al veintidós'), {
 'c12_a': f"{DEVIL} leaning over the shoulder of {BISI} pointing at her smartphone screen, glowing star symbols reflected on his grinning face, living room" + FUN,
 'c12_b': f"{BISI} lowering her reading glasses and giving a long unimpressed look over the top of her smartphone, living room" + FUN,
 'c12_c': "an Israelite family turning away from a hooded fortune teller at a tent door in the desert camp, Moses' tent of meeting in the distance" + VBIB,
 'c12_d': f"{BISI} pressing her phone screen firmly with one finger, triumphant, while {DEVIL} watches with his hands on his head" + FUN,
})
COM(13, ('Leave the Corners', 'Laisse les coins', 'Deja las esquinas'), [
 ('d1', 'c13_a', 'D', ("Mama, why are you packing extra food? Eat it all. You paid for it. Nobody leaves food for strangers anymore.",
                       "Maman, pourquoi tu emballes de la nourriture en plus ? Mange tout. Tu as payé. Plus personne ne laisse de la nourriture aux inconnus.",
                       "Mamá, ¿por qué empacas comida de más? Cómetela toda. Tú la pagaste. Ya nadie le deja comida a los extraños.")),
 ('b1', 'c13_b', 'B', ("Nobody? God did. Even at harvest time, He told His people to leave the corners.",
                       "Personne ? Dieu l'a fait. Même au temps de la moisson, Il a dit à Son peuple de laisser les coins.",
                       "¿Nadie? Dios sí. Hasta en la cosecha, le dijo a Su pueblo que dejara las esquinas.")),
 ('v1', 'c13_c', 'N', 'V:Leviticus 23:22'),
 ('b2', 'c13_d', 'B', ("Good evening, my son. Jollof and chicken. For the night shift.", "Bonsoir, mon fils. Riz jollof et poulet. Pour le service de nuit.", "Buenas noches, hijo. Arroz jollof y pollo. Para el turno de noche.")),
 ('d2', 'c13_d', 'D', ("Mama, what about me? Did you leave a corner for me?", "Maman, et moi ? Tu as laissé un coin pour moi ?", "Mamá, ¿y yo? ¿Me dejaste una esquina a mí?")),
 ('b3', 'c13_d', 'B', ("Yes. That corner. Go and stand in it.", "Oui. Ce coin-là. Va t'y mettre.", "Sí. Esa esquina. Ve y párate ahí.")),
], ('Leviticus twenty-three and twenty-four', 'Lévitique vingt-trois et vingt-quatre', 'Levítico veintitrés y veinticuatro'), {
 'c13_a': f"{DEVIL} frowning at {BISI} as she packs a foil container of jollof rice and chicken into a bag at her kitchen counter" + FUN,
 'c13_b': f"{BISI} holding a foil food container and wagging her finger, kitchen" + FUN,
 'c13_c': "Israelite reapers harvesting a golden wheat field, leaving the corners uncut while a poor widow gathers grain at the edge" + VBIB,
 'c13_d': f"{BISI} handing a bag of food to a smiling young security guard at a lobby desk at night, while {DEVIL} stands sulking facing the corner of the room" + FUN,
})
COM(14, ('Five Mothers', 'Cinq mamans', 'Cinco madres'), [
 ('n1', 'c14_a', 'N', ("For the season finale, the devil brought backup. One hundred little devils. All for one auntie.",
                       "Pour la finale de la saison, le diable a amené des renforts. Cent petits diables. Tous contre une seule tantie.",
                       "Para el final de temporada, el diablo trajo refuerzos. Cien diablitos. Todos contra una sola tía.")),
 ('d1', 'c14_a', 'D', ("Mama, you are alone. We are one hundred. Surrender.", "Maman, tu es seule. Nous sommes cent. Rends-toi.", "Mamá, estás sola. Somos cien. Ríndete.")),
 ('b1', 'c14_b', 'B', ("Alone? Who told you I am alone? Mothers! Come outside!", "Seule ? Qui t'a dit que je suis seule ? Les mamans ! Sortez !", "¿Sola? ¿Quién te dijo que estoy sola? ¡Madres! ¡Salgan!")),
 ('v1', 'c14_c', 'N', 'V:Leviticus 26:8'),
 ('b2', 'c14_d', 'B', ("Five mothers. One hundred devils. The math is in the Bible. Charge!", "Cinq mamans. Cent diables. Le calcul est dans la Bible. À l'attaque !", "Cinco madres. Cien diablos. La cuenta está en la Biblia. ¡Al ataque!")),
 ('d2', 'c14_d', 'D', ("Run! They have brooms! Run!", "Courez ! Elles ont des balais ! Courez !", "¡Corran! ¡Tienen escobas! ¡Corran!")),
], ('Leviticus twenty-five and twenty-six', 'Lévitique vingt-cinq et vingt-six', 'Levítico veinticinco y veintiséis'), {
 'c14_a': f"{DEVIL} standing on a snowy Detroit street in front of a crowd of many small comedic red devils with tiny horns, facing {BISI} alone on her porch" + FUN,
 'c14_b': f"{BISI} on her porch cupping her hands around her mouth and shouting, as four more Nigerian church mothers in colorful gele headwraps step out of neighboring doors" + FUN,
 'c14_c': "a small band of Israelite warriors chasing a much larger fleeing army across a desert plain at sunrise, dust rising" + VBIB,
 'c14_d': f"five Nigerian church mothers in colorful gele headwraps charging down a snowy street waving straw brooms, a crowd of small red devils fleeing ahead of them" + FUN,
})

# ------------------------------------------------------------------ THE BROKEN HEDGE, SEASON 2: Chidi
HT2 = {8: ('Easy Money', 'Argent facile', 'Dinero fácil'), 9: ('A Plague in the House', 'Une plaie dans la maison', 'Una plaga en la casa'),
       10: ('Atonement', "L'expiation", 'La expiación'), 11: ('Deal Not Falsely', 'Ne mentez point', 'No engañéis'),
       12: ('Be Ye Holy', 'Soyez saints', 'Sed santos'), 13: ('The Lamp', 'La lampe', 'La lámpara'), 14: ('Proclaim Liberty', 'Publiez la liberté', 'Pregonad libertad')}
def TH(n):
    t = HT2[n]; k = n - 7
    return ('n0', None, 'N', (f"The Broken Hedge. Season two. Episode {NUM[k-1]}. {t[0]}.", f"La haie brisée. Saison deux. Épisode {NFR[k-1]}. {t[1]}.",
                              f"El vallado roto. Temporada dos. Episodio {NES[k-1]}. {t[2]}."))
def CH(n):
    if n == 14:
        return ('n9', None, 'N', ("That is the end of season two. If someone you love is standing in a gap, cry out for mercy today. Comment Received. And read with us every day, free, on Community Covenant.",
                                  "C'est la fin de la saison deux. Si quelqu'un que tu aimes se tient dans une brèche, crie miséricorde aujourd'hui. Commente Reçu. Et lis avec nous chaque jour, gratuitement, sur Community Covenant.",
                                  "Este es el final de la temporada dos. Si alguien que amas está parado en una brecha, clama por misericordia hoy. Comenta Recibido. Y lee con nosotros cada día, gratis, en Community Covenant."))
    t = HT2[n + 1]
    return ('n9', None, 'N', (f"Tomorrow, on The Broken Hedge: {t[0]}. Comment Received if you are crying out for mercy over your family. And read along every day, free, on Community Covenant.",
                              f"Demain, dans La haie brisée : {t[1]}. Commente Reçu si tu cries miséricorde pour ta famille. Et lis avec nous chaque jour, gratuitement, sur Community Covenant.",
                              f"Mañana, en El vallado roto: {t[2]}. Comenta Recibido si estás clamando misericordia por tu familia. Y lee con nosotros cada día, gratis, en Community Covenant."))
def HED(n, rows, shots):
    ep(f'hed{n}', 'hed', n, HT2[n], [TH(n), *rows, CH(n)], shots)

HED(8, [
 ('n1', 'h8_a', 'N', ("Six months after the hedge was rebuilt, Chidi was back at university in Lagos. Healthy. Broke. And tired of being broke.",
                      "Six mois après que la haie a été rebâtie, Chidi était de retour à l'université à Lagos. En bonne santé. Fauché. Et fatigué d'être fauché.",
                      "Seis meses después de reconstruir el vallado, Chidi estaba de vuelta en la universidad en Lagos. Sano. Sin dinero. Y cansado de no tener dinero.")),
 ('n2', 'h8_b', 'N', ("His friend Tobi had a new car, a new phone and a laptop that never closed. He said it was online business.",
                      "Son ami Tobi avait une nouvelle voiture, un nouveau téléphone et un ordinateur qui ne se fermait jamais. Il disait que c'était du business en ligne.",
                      "Su amigo Tobi tenía carro nuevo, teléfono nuevo y una laptop que nunca se cerraba. Decía que era un negocio en línea.")),
 ('t1', 'h8_b', 'T', ("Guy, it's just chatting. You talk sweet to some lonely woman abroad. She sends money. Nobody gets hurt.",
                      "Mon gars, c'est juste discuter. Tu parles gentiment à une femme seule à l'étranger. Elle envoie de l'argent. Personne n'est blessé.",
                      "Hermano, es solo chatear. Le hablas bonito a una mujer sola en el extranjero. Ella manda dinero. Nadie sale herido.")),
 ('n3', 'h8_c', 'N', ("Chidi knew what it was. Everybody knew. But the first time, it only took one night. And the money came.",
                      "Chidi savait ce que c'était. Tout le monde savait. Mais la première fois, il n'a fallu qu'une nuit. Et l'argent est arrivé.",
                      "Chidi sabía lo que era. Todos lo sabían. Pero la primera vez, solo tomó una noche. Y llegó el dinero.")),
 ('n4', 'h8_d', 'N', ("In tonight's Cover to Cover, God told the priests their whole job was to know the difference.",
                      "Dans le Cover to Cover de ce soir, Dieu a dit aux sacrificateurs que tout leur travail était de discerner la différence.",
                      "En el Cover to Cover de esta noche, Dios les dijo a los sacerdotes que todo su trabajo era saber la diferencia.")),
 ('v1', 'h8_d', 'N', 'V:Leviticus 10:10'),
 ('n5', 'h8_e', 'N', ("That same week, at four in the morning, Mama Nkechi woke up with Chidi's name in her mouth. She did not know why. She just started praying.",
                      "Cette même semaine, à quatre heures du matin, Maman Nkechi s'est réveillée avec le nom de Chidi à la bouche. Elle ne savait pas pourquoi. Elle a juste commencé à prier.",
                      "Esa misma semana, a las cuatro de la mañana, Mamá Nkechi despertó con el nombre de Chidi en la boca. No sabía por qué. Solo empezó a orar.")),
 ('m1', 'h8_e', 'M', ("Lord, the hedge is still Yours. Whatever is trying to come through, show me.", "Seigneur, la haie est toujours à Toi. Quoi que ce soit qui essaie de passer, montre-le-moi.", "Señor, el vallado sigue siendo Tuyo. Lo que sea que esté tratando de entrar, muéstramelo.")),
], {
 'h8_a': f"{CHIDI} sitting on a university hostel bed in Lagos counting a few naira notes, a bare room, afternoon light" + DRAMA,
 'h8_b': f"{TOBI} leaning against a shiny new car outside a university hostel talking to {CHIDI}, open laptop on the car hood" + DRAMA,
 'h8_c': f"{CHIDI} alone in a dark hostel room at night typing on a laptop, the screen glow on his face, a stack of cash beside it" + DRAMA,
 'h8_d': "an Israelite priest in white linen holding up two clay jars, one clean and one cracked, teaching a group of younger priests" + VBIB,
 'h8_e': f"{MAMA} waking and sitting up in bed at four in the morning, reaching for her Bible on the nightstand, dim blue light" + DRAMA,
})
HED(9, [
 ('n1', 'h9_a', 'N', ("Previously, Chidi made his first money from a laptop. And Mama woke up at four with his name in her mouth.",
                      "Précédemment, Chidi a gagné son premier argent avec un ordinateur. Et Maman s'est réveillée à quatre heures avec son nom à la bouche.",
                      "Anteriormente, Chidi ganó su primer dinero con una laptop. Y Mamá despertó a las cuatro con su nombre en la boca.")),
 ('n2', 'h9_a', 'N', ("When Chidi came home for the weekend, he brought gifts. A phone for his mother. Perfume for Mama. Sneakers nobody had seen in Lagos yet.",
                      "Quand Chidi est rentré pour le week-end, il a apporté des cadeaux. Un téléphone pour sa mère. Du parfum pour Maman. Des baskets que personne n'avait encore vues à Lagos.",
                      "Cuando Chidi vino a casa el fin de semana, trajo regalos. Un teléfono para su mamá. Perfume para Mamá. Tenis que nadie había visto en Lagos.")),
 ('a1', 'h9_b', 'A', ("Chidi, where is all this coming from?", "Chidi, d'où vient tout ça ?", "Chidi, ¿de dónde sale todo esto?")),
 ('c1', 'h9_b', 'C', ("Business, Mummy. Online business. Don't worry.", "Le business, Maman. Du business en ligne. Ne t'inquiète pas.", "Negocios, mami. Negocios en línea. No te preocupes.")),
 ('n3', 'h9_c', 'N', ("Mama Nkechi did not open the perfume. She set it on the table and looked at it for a long time.",
                      "Maman Nkechi n'a pas ouvert le parfum. Elle l'a posé sur la table et l'a regardé longtemps.",
                      "Mamá Nkechi no abrió el perfume. Lo puso en la mesa y lo miró por mucho tiempo.")),
 ('n4', 'h9_d', 'N', ("In tonight's Cover to Cover, God told Israel what to say when something wrong started spreading in a house.",
                      "Dans le Cover to Cover de ce soir, Dieu a dit à Israël quoi dire quand quelque chose de mauvais commençait à se répandre dans une maison.",
                      "En el Cover to Cover de esta noche, Dios le dijo a Israel qué decir cuando algo malo empezaba a extenderse en una casa.")),
 ('v1', 'h9_d', 'N', 'V:Leviticus 14:35'),
 ('m1', 'h9_e', 'M', ("Emeka. It seemeth to me there is as it were a plague in the house. And this time it is not yours.",
                      "Emeka. Il me semble qu'il y a comme une plaie dans la maison. Et cette fois, ce n'est pas la tienne.",
                      "Emeka. Me parece que hay como una plaga en la casa. Y esta vez no es la tuya.")),
 ('n5', 'h9_e', 'N', ("Emeka looked at the sneakers. And he remembered a cloth bag buried under a shop door.",
                      "Emeka a regardé les baskets. Et il s'est souvenu d'un petit sac en tissu enterré sous la porte d'une boutique.",
                      "Emeka miró los tenis. Y recordó una bolsita de tela enterrada bajo la puerta de una tienda.")),
], {
 'h9_a': f"{CHIDI} handing wrapped gifts to his family in a Lagos parlor, {ADA} holding a new phone box, {MAMA} holding a perfume bottle" + DRAMA,
 'h9_b': f"{ADA} holding a new phone box and looking at {CHIDI} with suspicion, he avoids her eyes, Lagos parlor" + DRAMA,
 'h9_c': f"{MAMA} sitting alone at a dining table staring at an unopened bottle of perfume, evening lamplight" + DRAMA,
 'h9_d': "an Israelite man and a priest in white linen examining a dark spreading stain on the inside wall of a stone house by lamplight" + VBIB,
 'h9_e': f"{EMEKA} standing in a hallway staring at a pair of expensive new sneakers by the door, troubled expression" + DRAMA,
})
HED(10, [
 ('n1', 'h10_a', 'N', ("Previously, Chidi came home with gifts. Mama said there was a plague in the house. And Emeka remembered his own.",
                       "Précédemment, Chidi est rentré avec des cadeaux. Maman a dit qu'il y avait une plaie dans la maison. Et Emeka s'est souvenu de la sienne.",
                       "Anteriormente, Chidi llegó con regalos. Mamá dijo que había una plaga en la casa. Y Emeka recordó la suya.")),
 ('n2', 'h10_a', 'N', ("Back at school, Chidi's new contact sent him a video by mistake. A grandmother in Texas. Crying at her kitchen table. Her savings were gone.",
                       "De retour à l'école, le nouveau contact de Chidi lui a envoyé une vidéo par erreur. Une grand-mère au Texas. En pleurs à la table de sa cuisine. Ses économies avaient disparu.",
                       "De vuelta en la escuela, su nuevo contacto le mandó un video por error. Una abuela en Texas. Llorando en la mesa de su cocina. Sus ahorros se habían ido.")),
 ('n3', 'h10_b', 'N', ("She was holding the same kind of Bible Mama read every morning at four.",
                       "Elle tenait le même genre de Bible que Maman lisait chaque matin à quatre heures.",
                       "Tenía el mismo tipo de Biblia que Mamá leía cada mañana a las cuatro.")),
 ('c1', 'h10_c', 'C', ("God. What have I done?", "Mon Dieu. Qu'est-ce que j'ai fait ?", "Dios. ¿Qué he hecho?")),
 ('n4', 'h10_d', 'N', ("In tonight's Cover to Cover, the Day of Atonement. One day a year, God made a way for everything to be washed.",
                       "Dans le Cover to Cover de ce soir, le jour des expiations. Un jour par an, Dieu ouvrait un chemin pour que tout soit lavé.",
                       "En el Cover to Cover de esta noche, el día de la expiación. Un día al año, Dios abría un camino para que todo fuera lavado.")),
 ('v1', 'h10_d', 'N', 'V:Leviticus 16:30'),
 ('n5', 'h10_e', 'N', ("That night, Chidi did not sleep. And forty miles away, neither did Mama. She was on her knees, crying out for mercy for a boy she could not see.",
                       "Cette nuit-là, Chidi n'a pas dormi. Et à soixante kilomètres de là, Maman non plus. Elle était à genoux, criant miséricorde pour un garçon qu'elle ne voyait pas.",
                       "Esa noche, Chidi no durmió. Y a sesenta kilómetros, Mamá tampoco. Estaba de rodillas, clamando misericordia por un muchacho que no podía ver.")),
], {
 'h10_a': f"{CHIDI} sitting on his hostel bed at night watching a video on his phone, his face falling, dim room" + DRAMA,
 'h10_b': "an elderly white grandmother crying at a small kitchen table in Texas holding a worn Bible, a laptop open in front of her, afternoon light, cinematic film still, photorealistic, vertical 9:16 composition, no text, no logos",
 'h10_c': f"{CHIDI} sitting on the floor of his hostel room with his back against the bed, hands over his face, night" + DRAMA,
 'h10_d': "an Israelite high priest in pure white linen sprinkling blood before the veil of the tabernacle by golden lamplight" + VBIB,
 'h10_e': f"{MAMA} kneeling at her bedside at night crying out in prayer, hands lifted, candle burning" + DRAMA,
})
HED(11, [
 ('n1', 'h11_a', 'N', ("Previously, Chidi saw the face of a woman he had robbed. And Mama prayed through the night.",
                       "Précédemment, Chidi a vu le visage d'une femme qu'il avait volée. Et Maman a prié toute la nuit.",
                       "Anteriormente, Chidi vio la cara de una mujer a la que le había robado. Y Mamá oró toda la noche.")),
 ('n2', 'h11_a', 'N', ("Chidi told Tobi he was done. Tobi laughed. Nobody is done, he said. You know too much.",
                       "Chidi a dit à Tobi qu'il arrêtait. Tobi a ri. Personne n'arrête, il a dit. Tu en sais trop.",
                       "Chidi le dijo a Tobi que ya no seguía. Tobi se rió. Nadie se sale, dijo. Sabes demasiado.")),
 ('n3', 'h11_b', 'N', ("Two days later, at dawn, officers raided Tobi's apartment. Laptops. Phones. Bank cards. Chidi was not there. But his name was in every chat.",
                       "Deux jours plus tard, à l'aube, des agents ont fait une descente chez Tobi. Ordinateurs. Téléphones. Cartes bancaires. Chidi n'était pas là. Mais son nom était dans chaque conversation.",
                       "Dos días después, al amanecer, los agentes allanaron el apartamento de Tobi. Laptops. Teléfonos. Tarjetas. Chidi no estaba. Pero su nombre estaba en cada chat.")),
 ('n4', 'h11_c', 'N', ("He ran. He turned off his phone and hid in a cousin's room in Ajegunle. And every hour, the walls felt closer.",
                       "Il a fui. Il a éteint son téléphone et s'est caché chez un cousin à Ajegunle. Et chaque heure, les murs semblaient se rapprocher.",
                       "Huyó. Apagó su teléfono y se escondió en el cuarto de un primo en Ajegunle. Y cada hora, las paredes se sentían más cerca.")),
 ('n5', 'h11_d', 'N', ("In tonight's Cover to Cover, God said it plainly. In the same chapter where He said love thy neighbour as thyself.",
                       "Dans le Cover to Cover de ce soir, Dieu l'a dit clairement. Dans le même chapitre où Il dit : tu aimeras ton prochain comme toi-même.",
                       "En el Cover to Cover de esta noche, Dios lo dijo claramente. En el mismo capítulo donde dice: amarás a tu prójimo como a ti mismo.")),
 ('v1', 'h11_d', 'N', 'V:Leviticus 19:11'),
 ('n6', 'h11_e', 'N', ("On the third night, there was a knock on the door. Chidi held his breath. Then he heard a voice he knew. His father.",
                       "La troisième nuit, on a frappé à la porte. Chidi a retenu son souffle. Puis il a entendu une voix qu'il connaissait. Son père.",
                       "La tercera noche, tocaron a la puerta. Chidi contuvo el aliento. Entonces oyó una voz que conocía. Su padre.")),
], {
 'h11_a': f"{TOBI} laughing coldly in a dim apartment full of laptops while {CHIDI} stands near the door, tense" + DRAMA,
 'h11_b': "uniformed Nigerian officers raiding an apartment at dawn, carrying out laptops and phones in evidence bags, flashlights" + DRAMA,
 'h11_c': f"{CHIDI} hiding in a small cramped room at night, sitting on a thin mattress with his knees pulled up, a single bulb" + DRAMA,
 'h11_d': "Moses reading from a scroll to the gathered people of Israel before the tabernacle, elders listening, warm evening light" + VBIB,
 'h11_e': f"{CHIDI} frozen beside a closed wooden door at night, listening, light from the hallway under the door" + DRAMA,
})
HED(12, [
 ('n1', 'h12_a', 'N', ("Previously, the police raided Tobi's apartment. Chidi ran and hid. And on the third night, his father knocked.",
                       "Précédemment, la police a fait une descente chez Tobi. Chidi s'est enfui et caché. Et la troisième nuit, son père a frappé.",
                       "Anteriormente, la policía allanó el apartamento de Tobi. Chidi huyó y se escondió. Y la tercera noche, su padre tocó a la puerta.")),
 ('n2', 'h12_a', 'N', ("Emeka didn't shout. He sat on the edge of that thin mattress, and he told his son a story he had never told anyone outside the family. A charm. A back street. A gap in the hedge.",
                       "Emeka n'a pas crié. Il s'est assis au bord de ce mince matelas, et il a raconté à son fils une histoire qu'il n'avait jamais racontée hors de la famille. Un charme. Une ruelle. Une brèche dans la haie.",
                       "Emeka no gritó. Se sentó en la orilla de ese colchón delgado, y le contó a su hijo una historia que nunca le había contado a nadie fuera de la familia. Un amuleto. Un callejón. Una brecha en el vallado.")),
 ('e1', 'h12_b', 'E', ("I thought I could hide it. It almost killed you. Don't make my mistake twice, Chidi.",
                       "Je croyais pouvoir le cacher. Ça a failli te tuer. Ne refais pas mon erreur, Chidi.",
                       "Creí que podía esconderlo. Casi te mata. No repitas mi error, Chidi.")),
 ('c1', 'h12_b', 'C', ("If I go to them, Daddy, I'll go to prison.", "Si je me rends, Papa, j'irai en prison.", "Si me entrego, papi, voy a ir a la cárcel.")),
 ('e2', 'h12_b', 'E', ("Maybe. But you will go clean. And we will go with you.", "Peut-être. Mais tu iras propre. Et nous irons avec toi.", "Tal vez. Pero irás limpio. Y nosotros iremos contigo.")),
 ('n3', 'h12_c', 'N', ("In tonight's Cover to Cover, God told His people the one thing they could not do on their own. He would do it.",
                       "Dans le Cover to Cover de ce soir, Dieu a dit à Son peuple ce qu'ils ne pouvaient pas faire seuls. C'est Lui qui le ferait.",
                       "En el Cover to Cover de esta noche, Dios le dijo a Su pueblo lo único que no podían hacer solos. Él lo haría.")),
 ('v1', 'h12_c', 'N', 'V:Leviticus 20:7-8'),
 ('n4', 'h12_d', 'N', ("At sunrise, father and son walked out of Ajegunle together. Chidi turned on his phone. Forty missed calls from Mama. One message. I am praying. Come home.",
                       "Au lever du soleil, le père et le fils sont sortis d'Ajegunle ensemble. Chidi a rallumé son téléphone. Quarante appels manqués de Maman. Un message. Je prie. Rentre à la maison.",
                       "Al amanecer, padre e hijo salieron juntos de Ajegunle. Chidi prendió su teléfono. Cuarenta llamadas perdidas de Mamá. Un mensaje. Estoy orando. Vuelve a casa.")),
], {
 'h12_a': f"{EMEKA} sitting on the edge of a thin mattress beside {CHIDI} in a cramped room at night, speaking quietly, a single bulb" + DRAMA,
 'h12_b': f"{EMEKA} gripping the shoulder of {CHIDI}, both with tears in their eyes, cramped room at night" + DRAMA,
 'h12_c': "an Israelite priest anointing a kneeling man with oil before the tabernacle as golden light falls on them" + VBIB,
 'h12_d': f"{EMEKA} and {CHIDI} walking together down a narrow Lagos street at sunrise, Chidi looking at his phone" + DRAMA,
})
HED(13, [
 ('n1', 'h13_a', 'N', ("Previously, Emeka found his son and told him the truth about the charm. And Chidi decided to turn himself in.",
                       "Précédemment, Emeka a retrouvé son fils et lui a dit la vérité sur le charme. Et Chidi a décidé de se rendre.",
                       "Anteriormente, Emeka encontró a su hijo y le contó la verdad sobre el amuleto. Y Chidi decidió entregarse.")),
 ('n2', 'h13_a', 'N', ("The night before he went to the station, Mama Nkechi filled her small clay lamp with oil. She said, This lamp will not go out until you come back.",
                       "La veille d'aller au commissariat, Maman Nkechi a rempli d'huile sa petite lampe en terre. Elle a dit : Cette lampe ne s'éteindra pas avant ton retour.",
                       "La noche antes de ir a la estación, Mamá Nkechi llenó de aceite su lamparita de barro. Dijo: Esta lámpara no se va a apagar hasta que regreses.")),
 ('n3', 'h13_b', 'N', ("In tonight's Cover to Cover, God told Israel to keep one lamp burning before Him. Always.",
                       "Dans le Cover to Cover de ce soir, Dieu a dit à Israël de garder une lampe allumée devant Lui. Toujours.",
                       "En el Cover to Cover de esta noche, Dios le dijo a Israel que mantuviera una lámpara encendida delante de Él. Siempre.")),
 ('v1', 'h13_b', 'N', 'V:Leviticus 24:2'),
 ('n4', 'h13_c', 'N', ("Chidi gave the investigators everything. Every name. Every account. And then he asked for one thing. The address of the woman in Texas.",
                       "Chidi a tout donné aux enquêteurs. Chaque nom. Chaque compte. Puis il a demandé une seule chose. L'adresse de la femme au Texas.",
                       "Chidi les dio todo a los investigadores. Cada nombre. Cada cuenta. Y luego pidió una sola cosa. La dirección de la mujer en Texas.")),
 ('n5', 'h13_d', 'N', ("He wrote her a letter by hand. He told her his name. He told her he was sorry. And he told her every naira he had left was coming back to her.",
                       "Il lui a écrit une lettre à la main. Il lui a dit son nom. Il lui a dit qu'il était désolé. Et il lui a dit que chaque naira qui lui restait allait lui revenir.",
                       "Le escribió una carta a mano. Le dijo su nombre. Le dijo que lo sentía. Y le dijo que cada naira que le quedaba iba a regresar a ella.")),
 ('n6', 'h13_e', 'N', ("For nine nights, Mama's lamp burned. On the tenth morning, the phone rang.",
                       "Pendant neuf nuits, la lampe de Maman a brûlé. Le dixième matin, le téléphone a sonné.",
                       "Durante nueve noches, la lámpara de Mamá ardió. La décima mañana, sonó el teléfono.")),
], {
 'h13_a': f"{MAMA} carefully pouring oil into a small clay lamp on a wooden table at night, its flame glowing on her face" + DRAMA,
 'h13_b': "a golden seven-branched lampstand burning inside the tabernacle tent, an Israelite priest trimming its wicks" + VBIB,
 'h13_c': f"{CHIDI} sitting across a table from two investigators in a plain office, handing over a phone and written notes" + DRAMA,
 'h13_d': f"{CHIDI} writing a letter by hand at a small table, an envelope beside him, emotional, daylight through a barred window" + DRAMA,
 'h13_e': f"a small clay oil lamp still burning on a windowsill at dawn in a Lagos home, {MAMA} asleep in a chair beside it" + DRAMA,
})
HED(14, [
 ('n1', 'h14_a', 'N', ("Previously, Chidi confessed everything and wrote to the woman he had robbed. And Mama kept her lamp burning for nine nights.",
                       "Précédemment, Chidi a tout avoué et il a écrit à la femme qu'il avait volée. Et Maman a gardé sa lampe allumée pendant neuf nuits.",
                       "Anteriormente, Chidi confesó todo y le escribió a la mujer a la que le robó. Y Mamá mantuvo su lámpara encendida nueve noches.")),
 ('n2', 'h14_a', 'N', ("The judge gave Chidi a sentence he could live through. Restitution. Two years of community service. And a record he would carry.",
                       "Le juge a donné à Chidi une peine qu'il pouvait traverser. Restitution. Deux ans de travaux d'intérêt général. Et un casier qu'il porterait.",
                       "El juez le dio a Chidi una sentencia que podía sobrellevar. Restitución. Dos años de servicio comunitario. Y un antecedente que cargaría.")),
 ('n3', 'h14_b', 'N', ("Then a letter came from Texas. In shaky handwriting. Dear Chidi, I prayed every night that whoever took my money would find Jesus. I guess He found you first. I forgive you.",
                       "Puis une lettre est arrivée du Texas. D'une écriture tremblante. Cher Chidi, j'ai prié chaque soir pour que celui qui a pris mon argent trouve Jésus. Je crois qu'Il t'a trouvé le premier. Je te pardonne.",
                       "Entonces llegó una carta de Texas. Con letra temblorosa. Querido Chidi, oré cada noche para que quien tomó mi dinero encontrara a Jesús. Creo que Él te encontró primero. Te perdono.")),
 ('n4', 'h14_c', 'N', ("In tonight's Cover to Cover, God promised what He would do when His people confessed.",
                       "Dans le Cover to Cover de ce soir, Dieu a promis ce qu'Il ferait quand Son peuple confesserait.",
                       "En el Cover to Cover de esta noche, Dios prometió lo que haría cuando Su pueblo confesara.")),
 ('v1', 'h14_c', 'N', 'V:Leviticus 26:40-42'),
 ('n5', 'h14_d', 'N', ("That Sunday, Mama finally blew out the clay lamp. Not because the praying was over. Because the boy was home.",
                       "Ce dimanche-là, Maman a enfin soufflé la lampe en terre. Pas parce que la prière était finie. Parce que le garçon était rentré.",
                       "Ese domingo, Mamá por fin apagó la lámpara de barro. No porque la oración se terminara. Sino porque el muchacho estaba en casa.")),
 ('m1', 'h14_e', 'M', ("A hedge is not a wall you build once. It is a mercy you cry out for every morning.",
                       "Une haie n'est pas un mur qu'on bâtit une fois. C'est une miséricorde qu'on implore chaque matin.",
                       "Un vallado no es un muro que construyes una vez. Es una misericordia que clamas cada mañana.")),
], {
 'h14_a': f"{CHIDI} standing before a judge in a Lagos courtroom, {EMEKA}, {ADA} and {MAMA} seated behind him" + DRAMA,
 'h14_b': f"{CHIDI} reading a handwritten letter at the family table, {ADA} with a hand on his back, tears in his eyes, morning light" + DRAMA,
 'h14_c': "the people of Israel kneeling with lifted hands before the tabernacle at dawn, a priest standing before them" + VBIB,
 'h14_d': f"{MAMA} smiling as she blows out a small clay lamp on a windowsill, {CHIDI} hugging her from the side, Sunday morning light" + DRAMA,
 'h14_e': "a strong green hedge glowing with golden light all around a family home at sunrise, peaceful" + VUNSEEN,
})

VOICES['en']['T'] = ('en-NG-AbeoNeural', '+8%', '+2Hz'); VOICES['en']['C'] = ('en-KE-ChilembaNeural', '+0%', '+0Hz')
VOICES['fr']['T'] = ('fr-CA-JeanNeural', '+8%', '+0Hz'); VOICES['fr']['C'] = ('fr-CA-AntoineNeural', '+0%', '+0Hz')
VOICES['es']['T'] = ('es-US-AlonsoNeural', '+8%', '+0Hz'); VOICES['es']['C'] = ('es-MX-JorgeNeural', '+0%', '+2Hz')

# ---- Dec 19: FLUX merges two characters in one picture, so every shot that had both Auntie Bisi and the devil
# is split into a Bisi-only shot (sid) and a devil-only shot (sid + 'v'); devil lines use the devil shot (shot / reverse shot).
SPLIT = {
 'c1_d': ("sweetly holding out a teacup with gold dust floating in it toward the camera", "leaning far back in a kitchen chair, horrified, hands raised", "at a kitchen table at night"),
 'c2_d': ("wearing huge dark sunglasses with her face glowing softly, smug", "shielding his eyes with both arms and stumbling backward", "on a front porch at night"),
 'c3_a': ("sitting in a church pew holding an offering envelope, eyes narrowed", "crouching behind a church pew, whispering with a sly grin", "in a church during Sunday service"),
 'c3_d': ("proudly dropping a very thick envelope into an offering basket", "fainting dramatically into the aisle", "in a church during Sunday service"),
 'c4_a': ("hanging colorful laundry on a line, ignoring someone", "leaning over a backyard fence, whispering eagerly", "in a sunny backyard"),
 'c4_d': ("walking away laughing with a laundry basket on her hip", "standing alone facing a plain brick wall, talking to it sadly", "in a sunny backyard"),
 'c5_d': ("sitting in a white plastic chair sipping tea from a mug, ignoring someone", "on his knees pleading with clasped hands", "on a front porch on a sunny day"),
 'c6_a': ("counting paper money at a grocery checkout, suspicious", "peeking over a shoulder with a sly grin, pointing at money", "at a grocery store checkout"),
 'c6_d': ("handing paper money back to a surprised young cashier", "clutching his head in disbelief", "at a grocery store checkout"),
 'c7_a': ("kneeling beside her bed praying at five in the morning", "leaning in a bedroom doorway yawning, pointing at the bed", "in a dim bedroom at dawn"),
 'c7_d': ("kneeling with hands raised, praying loudly, eyes shut", "hopping in panic as a wisp of smoke rises from the tip of his tail", "in a dim bedroom at dawn"),
 'c8_a': ("dressed for church holding a handbag, eyebrow raised", "holding out a calabash cup of palm wine with a sly grin", "in a living room"),
 'c8_d': ("drinking a tall glass of deep red hibiscus drink with satisfaction", "holding a rejected calabash cup, looking defeated", "in a living room"),
 'c9_d': ("in yellow rubber gloves scrubbing a kitchen wall with a brush and a bottle of bleach", "running out a kitchen door in panic", "in a kitchen"),
 'c10_a': ("in a choir robe with her arms folded, unimpressed", "whispering behind a church choir loft with a sly grin", "in a church sanctuary"),
 'c10_d': ("holding the rope of a small white goat, holding it out firmly", "holding a goat's rope, shocked and confused", "on a snowy Detroit sidewalk"),
 'c11_a': ("standing in a church aisle with her hands on her hips, glaring down", "lounging in a church pew with his arm across the back, smirking", "in a church sanctuary"),
 'c11_d': ("reaching up dramatically toward her tall gele headwrap", "scrambling out of a church pew in fear", "in a church sanctuary"),
 'c12_a': ("looking at her smartphone screen with deep suspicion", "pointing at a glowing phone screen with a grin, star symbols reflected on his face", "in a living room"),
 'c12_d': ("pressing her phone screen firmly with one finger, triumphant", "with his hands on his head in despair", "in a living room"),
 'c13_a': ("packing a foil container of jollof rice and chicken into a bag", "frowning with arms crossed", "at a kitchen counter"),
 'c13_d': ("handing a bag of food to a smiling young security guard at a lobby desk", "sulking, facing the corner of a room", "in an apartment lobby at night"),
 'c14_a': ("standing alone on her porch with a broom, fearless", "standing in front of a crowd of small comedic red devils with tiny horns, smug", "on a snowy Detroit street"),
 'c14_d': ("charging down the street waving a straw broom with four other church mothers in gele headwraps", "running away in panic with a crowd of small red devils", "on a snowy Detroit street"),
}
for _e in [f'com{i}' for i in range(1, 15)]:
    _d = E[_e]
    for _sid, (_b, _dv, _sc) in SPLIT.items():
        if _sid in _d['shots']:
            _d['shots'][_sid] = f"{BISI} {_b}, {_sc}" + FUN
            _d['shots'][_sid + 'v'] = f"{DEVIL} {_dv}, {_sc}" + FUN
    _d['L'] = [(r[0], r[1] + 'v', *r[2:]) if (len(r) == 4 and r[2] == 'D' and r[1] in SPLIT and r[1] in _d['shots']) else r for r in _d['L']]

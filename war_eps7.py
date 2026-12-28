"""The Unseen War, Season 7: Outside the Door. Cover to Cover Days 71-77 (Jan 31 - Feb 6): Joshua 7-8 ... Joshua 24 & Judges 1-2.
Dre (the cousin whose car sat outside the church) comes in from the cold, and Shame rides on his back. Same characters and look as Seasons 1-6.
Week 6+ upgrades: every recurring character is drawn from one reference picture (war_eps6.CHARS -> ep/refs), armor and angel moments, more motion."""
import sys
sys.path.insert(0, '/home/claude/war')
from kv import v as K
from war_eps import NAOMI, MARCUS, MOD, UNSEEN, BIB
from war_eps3 import NAMED, SP
from war_eps4 import WALTER, PEARL, GHOUSE
from war_eps5 import TYRESE
from war_eps6 import DRE, JALEN, LORNA, HOUSE, FEAR, ARMOR, CHARS

SHAME = SP('SHAME')
SHOP = "in an old Detroit barbershop with a black and white checkered floor, worn red leather barber chairs and warm light"

E = {}; TR = {}; VREF = {}
T = {43: ('The Accursed Thing', "L'interdit", 'El anatema'),
     44: ('The Sun Stood Still', "Le soleil s'arrêta", 'El sol se detuvo'),
     45: ('As Strong This Day', "Aussi fort aujourd'hui", 'Tan fuerte como hoy'),
     46: ('Though They Have Iron Chariots', 'Même avec des chars de fer', 'Aunque tengan carros herrados'),
     47: ('At the Gate of the City', 'À la porte de la ville', 'A la puerta de la ciudad'),
     48: ('Not One Good Thing Failed', "Aucune bonne parole n'est tombée", 'No faltó palabra'),
     49: ('As for Me and My House', 'Moi et ma maison', 'Yo y mi casa')}
def CTA(n):
    nt = T.get(n + 1)
    if nt: return (f"Tomorrow, on The Unseen War: {nt[0]}. Comment Received if this spoke to you. And read along with us every day, free, on Community Covenant.",
                   f"Demain, dans La guerre invisible : {nt[1]}. Commente Reçu si ce message t'a parlé. Et lis avec nous chaque jour, gratuitement, sur Community Covenant.",
                   f"Mañana, en La guerra invisible: {nt[2]}. Comenta Recibido si esto te habló. Y lee con nosotros cada día, gratis, en Community Covenant.")
    return ("The Unseen War returns with Season eight. Comment Received if someone you've been praying for finally came home. And keep reading with us every day, free, on Community Covenant.",
            "La guerre invisible revient avec la saison huit. Commente Reçu si quelqu'un pour qui tu priais est enfin rentré à la maison. Et continue de lire avec nous chaque jour, gratuitement, sur Community Covenant.",
            "La guerra invisible vuelve con la temporada ocho. Comenta Recibido si alguien por quien orabas por fin volvió a casa. Y sigue leyendo con nosotros cada día, gratis, en Community Covenant.")
def V(ref): return ('V', ref)
def ep(key, n, L, shots, motion=None):
    en = []; tr = {}; num = int(key[2:])
    for r in L:
        if r == 't0': en.append(('t0',)); continue
        lid, shot, x = r
        if isinstance(x, tuple) and x[0] == 'V':
            en.append((lid, shot, K(x[1]))); VREF[(key, lid)] = x[1]
        else:
            en.append((lid, shot, x[0])); tr[lid] = (x[1], x[2])
    E[key] = dict(n=n, title=(T[num][0].upper(), f'THE UNSEEN WAR · SEASON 7 · EPISODE {n}'), L=en, shots=shots, motion=dict(motion or {}),
                  fr_es_title=(T[num][1], T[num][2]))
    TR[key] = tr

ep('uw43', 1, [
 ('n01', 'x1_a', ("Previously, Dre's black car sat across the street from the church. Engine off. He didn't come in. But he didn't leave either.",
                  "Précédemment, la voiture noire de Dre était garée en face de l'église. Moteur éteint. Il n'est pas entré. Mais il n'est pas parti non plus.",
                  "Anteriormente, el carro negro de Dre estaba estacionado frente a la iglesia. Con el motor apagado. No entró. Pero tampoco se fue.")),
 ('n02', 'x1_b', ("Monday, Lorna was shoveling her front steps when the bottom board came loose. Underneath, wrapped in black plastic, was a duffel bag. Tyrese went pale. He said, That's Dre's. He hid it there last summer.",
                  "Lundi, Lorna déblayait la neige de ses marches quand la planche du bas s'est détachée. Dessous, enveloppé dans du plastique noir, il y avait un sac de sport. Tyrese est devenu pâle. Il a dit : C'est à Dre. Il l'a caché là l'été dernier.",
                  "El lunes, Lorna estaba palando la nieve de sus escalones cuando se aflojó la tabla de abajo. Debajo, envuelta en plástico negro, había una maleta deportiva. Tyrese se puso pálido. Dijo: Es de Dre. La escondió ahí el verano pasado.")),
 't0',
 ('n03', 'x1_c', ("Nobody opened it. Nobody had to. Marcus looked at that little house and said, Mom, there's a crack in the light. Right over the porch. That's how Fear kept getting back in.",
                  "Personne ne l'a ouvert. Personne n'en avait besoin. Marcus a regardé cette petite maison et a dit : Maman, il y a une fissure dans la lumière. Juste au-dessus du perron. C'est par là que la Peur revenait toujours.",
                  "Nadie la abrió. No hacía falta. Marcus miró esa casita y dijo: Mamá, hay una grieta en la luz. Justo encima del porche. Por ahí es por donde el Miedo siempre volvía a entrar.")),
 ('n04', 'x1_d', ("Tonight in Cover to Cover we read Joshua seven and eight. Israel had just watched Jericho fall. Then they lost to a little town called Ai. Because one man had hidden something in his tent.",
                  "Ce soir dans Cover to Cover, nous lisons Josué sept et huit. Israël venait de voir tomber Jéricho. Puis ils ont perdu contre une petite ville appelée Aï. Parce qu'un homme avait caché quelque chose dans sa tente.",
                  "Esta noche en Cover to Cover leemos Josué siete y ocho. Israel acababa de ver caer Jericó. Luego perdieron contra un pueblito llamado Hai. Porque un hombre había escondido algo en su tienda.")),
 ('n05', 'x1_d', V('Joshua 7:12')),
 ('n06', 'x1_e', ("Daddy came over in his flat cap. He didn't preach. He just said, Son, whatever's hidden under your house is holding the door open. Tyrese picked up the bag. Daddy drove him to the precinct, and they set it on the counter together.",
                  "Papa est venu avec sa casquette. Il n'a pas prêché. Il a juste dit : Fiston, ce qui est caché sous ta maison tient la porte ouverte. Tyrese a pris le sac. Papa l'a conduit au commissariat, et ils l'ont posé ensemble sur le comptoir.",
                  "Papá llegó con su gorra. No predicó. Solo dijo: Hijo, lo que está escondido debajo de tu casa está deteniendo la puerta abierta. Tyrese levantó la maleta. Papá lo llevó a la estación de policía, y la pusieron juntos sobre el mostrador.")),
 ('n07', 'x1_f', ("In the unseen, the moment that bag left the porch, the crack in the light closed. And Fear, which had been circling the house all week, hit the light like a wall.",
                  "Dans l'invisible, au moment où ce sac a quitté le perron, la fissure dans la lumière s'est refermée. Et la Peur, qui tournait autour de la maison toute la semaine, s'est heurtée à la lumière comme à un mur.",
                  "En lo invisible, en el momento en que esa maleta salió del porche, la grieta en la luz se cerró. Y el Miedo, que había estado rondando la casa toda la semana, chocó contra la luz como contra un muro.")),
 ('n08', 'x1_g', ("That night Dre's car wasn't across the street. It wasn't anywhere. And at two in the morning, my phone rang. Unknown number. Nobody spoke. I could just hear somebody breathing. And crying.",
                  "Ce soir-là, la voiture de Dre n'était pas en face. Elle n'était nulle part. Et à deux heures du matin, mon téléphone a sonné. Numéro inconnu. Personne ne parlait. J'entendais juste quelqu'un respirer. Et pleurer.",
                  "Esa noche el carro de Dre no estaba enfrente. No estaba en ningún lado. Y a las dos de la mañana sonó mi teléfono. Número desconocido. Nadie habló. Solo oía a alguien respirando. Y llorando.")),
 ('n09', 'x1_g', CTA(43)),
], {
 'x1_a': f"a black car parked across the street from a small brick church in Detroit on a winter afternoon, {DRE} visible behind the windshield, engine off" + MOD,
 'x1_b': f"{LORNA} kneeling on the snowy front steps of a small Detroit house beside a pried-up board, a black plastic-wrapped duffel bag in the hollow underneath, shocked, gray winter morning" + MOD,
 'x1_c': f"a small Detroit house at night in the unseen realm under a dome of golden light, one jagged dark crack in the light right above the porch, {FEAR} slipping in through the crack" + NAMED,
 'x1_d': "Israelite soldiers with spears and shields fleeing in defeat down a rocky hillside away from the small walled hill town of Ai, dust in the air, Joshua in bronze armor watching in anguish" + BIB,
 'x1_e': f"{WALTER} walking beside {TYRESE} who carries a black duffel bag up the steps of an old brick Detroit police station on a gray winter day" + MOD,
 'x1_f': f"{FEAR} slamming into a glowing wall of golden light surrounding a small Detroit house at night, sparks of light bursting, snow swirling" + NAMED,
 'x1_g': f"{NAOMI} sitting up in bed at two in the morning holding a phone to her ear, worried, lamplight, {HOUSE}" + MOD,
}, {'x1_c': 'the crack in the light flickers, the shadow squeezes through it, smoke trailing, slow push in',
    'x1_f': 'the shadow slams into the wall of light and is thrown back, sparks burst, snow swirls, slow push in'})

ep('uw44', 2, [
 ('n01', 'x2_a', ("Previously, Tyrese turned in what Dre had hidden. And at two in the morning, somebody called me crying.",
                  "Précédemment, Tyrese a remis ce que Dre avait caché. Et à deux heures du matin, quelqu'un m'a appelée en pleurant.",
                  "Anteriormente, Tyrese entregó lo que Dre había escondido. Y a las dos de la mañana, alguien me llamó llorando.")),
 ('n02', 'x2_b', ("It was Dre. Thursday night he was on my porch. Hood up. Lip split. He said the men he works for found out the bag was gone. They said he owes them for it. Tonight.",
                  "C'était Dre. Jeudi soir, il était sur mon perron. Capuche sur la tête. Lèvre fendue. Il a dit que les hommes pour qui il travaille ont appris que le sac avait disparu. Ils ont dit qu'il le leur devait. Ce soir.",
                  "Era Dre. El jueves en la noche estaba en mi porche. Con la capucha puesta. El labio partido. Dijo que los hombres para los que trabaja se enteraron de que la maleta ya no estaba. Dijeron que se la debe. Esta noche.")),
 't0',
 ('n03', 'x2_c', ("Marcus stood behind me in the hallway and whispered, Mom, what if it's a trick? What if he's just here to get to Tyrese? I didn't know. I honestly didn't know.",
                  "Marcus était derrière moi dans le couloir et a chuchoté : Maman, et si c'était un piège ? Et s'il était là juste pour atteindre Tyrese ? Je ne savais pas. Honnêtement, je ne savais pas.",
                  "Marcus estaba detrás de mí en el pasillo y susurró: Mamá, ¿y si es una trampa? ¿Y si solo vino para llegar a Tyrese? No sabía. De verdad no sabía.")),
 ('n04', 'x2_d', ("Tonight in Cover to Cover we read Joshua nine to eleven. The Gibeonites tricked Israel into a covenant. But once Israel gave its word, God fought for Gibeon. He made the sun stand still.",
                  "Ce soir dans Cover to Cover, nous lisons Josué neuf à onze. Les Gabaonites ont trompé Israël pour obtenir une alliance. Mais une fois qu'Israël a donné sa parole, Dieu a combattu pour Gabaon. Il a arrêté le soleil.",
                  "Esta noche en Cover to Cover leemos Josué nueve al once. Los gabaonitas engañaron a Israel para hacer un pacto. Pero una vez que Israel dio su palabra, Dios peleó por Gabaón. Hizo que el sol se detuviera.")),
 ('n05', 'x2_d', V('Joshua 10:14')),
 ('n06', 'x2_e', ("So I did what Joshua didn't. Before I opened the door, I asked God. Out loud. Then I let him in. And Dre bowed his head at my kitchen table. I don't think he'd done that since he was a little boy.",
                  "Alors j'ai fait ce que Josué n'avait pas fait. Avant d'ouvrir la porte, j'ai demandé à Dieu. À voix haute. Puis je l'ai laissé entrer. Et Dre a baissé la tête à ma table de cuisine. Je crois qu'il ne l'avait pas fait depuis qu'il était petit.",
                  "Así que hice lo que Josué no hizo. Antes de abrir la puerta, le pregunté a Dios. En voz alta. Luego lo dejé entrar. Y Dre inclinó la cabeza en mi mesa de la cocina. No creo que lo hubiera hecho desde que era niño.")),
 ('n07', 'x2_f', ("Marcus said in the unseen, the angel didn't stand at the door that night. He stood on the roof. Sword raised. Wings spread over the whole house. And the night just would not end. Like time itself was holding still.",
                  "Marcus a dit que dans l'invisible, l'ange ne se tenait pas à la porte cette nuit-là. Il était sur le toit. L'épée levée. Les ailes déployées sur toute la maison. Et la nuit ne finissait pas. Comme si le temps lui-même s'était arrêté.",
                  "Marcus dijo que en lo invisible, el ángel no se paró en la puerta esa noche. Se paró en el techo. Con la espada en alto. Las alas extendidas sobre toda la casa. Y la noche no terminaba. Como si el tiempo mismo se hubiera detenido.")),
 ('n08', 'x2_g', ("Two black cars came down our street at three. Slowed down. And kept going. Morning came. Dre was asleep on my couch with his shoes still on.",
                  "Deux voitures noires sont passées dans notre rue à trois heures. Elles ont ralenti. Et elles ont continué. Le matin est venu. Dre dormait sur mon canapé, ses chaussures encore aux pieds.",
                  "Dos carros negros pasaron por nuestra calle a las tres. Bajaron la velocidad. Y siguieron de largo. Llegó la mañana. Dre estaba dormido en mi sillón con los zapatos puestos.")),
 ('n09', 'x2_g', CTA(44)),
], {
 'x2_a': f"{WALTER} walking out of an old brick Detroit police station into gray winter light, relieved, beside him a tall heavyset African American with dark brown skin teenage boy in a red varsity jacket" + MOD,
 'x2_b': f"{DRE} with a split lip and his hood up standing on the porch of a small Detroit house at night, his frightened face brightly lit by a yellow porch light" + MOD,
 'x2_c': f"{MARCUS} standing in a dim hallway at night, whispering anxiously, looking toward the front door, {HOUSE}" + MOD,
 'x2_d': "Joshua in bronze armor and a long-sleeved robe standing on a hill above the valley of Ajalon, the sun blazing motionless over Gibeon and a pale moon over the valley, armies clashing far below" + BIB,
 'x2_e': f"{DRE} with his head bowed at a kitchen table at night, {NAOMI} across from him praying with her eyes closed, {HOUSE}" + MOD,
 'x2_f': f"{ARMOR} standing on the roof of a small Detroit house at night with his sword raised high and his great wings spread over the whole house, stars frozen in the sky" + UNSEEN,
 'x2_g': f"{DRE} asleep on a living room couch with his shoes on in the pale early morning, dawn light through the window, {HOUSE}" + MOD,
}, {'x2_f': 'the angel holds his sword high, wings spread wide over the house, light pulses outward, stars stay frozen, slow push in',
    'x2_d': 'the sun blazes unmoving, dust and banners swirl in the valley below, the camera slowly rises'})

ep('uw45', 3, [
 ('n01', 'x3_a', ("Previously, Dre ran to my door. And the night stood still until the cars drove by.",
                  "Précédemment, Dre a couru jusqu'à ma porte. Et la nuit s'est arrêtée jusqu'à ce que les voitures passent.",
                  "Anteriormente, Dre corrió a mi puerta. Y la noche se detuvo hasta que los carros pasaron.")),
 ('n02', 'x3_b', ("In the morning everybody had an opinion. He can't stay here. He can't go back to his apartment. Lorna can't have him around the boys. Then Daddy set his coffee down.",
                  "Le matin, tout le monde avait un avis. Il ne peut pas rester ici. Il ne peut pas retourner à son appartement. Lorna ne peut pas l'avoir près des garçons. Puis Papa a posé son café.",
                  "En la mañana todos tenían una opinión. No se puede quedar aquí. No puede volver a su departamento. Lorna no lo puede tener cerca de los muchachos. Luego Papá dejó su café en la mesa.")),
 't0',
 ('n03', 'x3_c', ("He said, He's coming home with me. Mama Pearl looked at him over her glasses. Walter, you are seventy-nine years old. Daddy said, Then I'd better hurry up.",
                  "Il a dit : Il vient à la maison avec moi. Maman Pearl l'a regardé par-dessus ses lunettes. Walter, tu as soixante-dix-neuf ans. Papa a dit : Alors je ferais mieux de me dépêcher.",
                  "Dijo: Se viene a la casa conmigo. Mamá Pearl lo miró por encima de sus lentes. Walter, tienes setenta y nueve años. Papá dijo: Entonces más vale que me apure.")),
 ('n04', 'x3_d', ("Tonight in Cover to Cover we read Joshua twelve to fourteen. Caleb was eighty-five. Giants were still sitting on the mountain he wanted. And he said this.",
                  "Ce soir dans Cover to Cover, nous lisons Josué douze à quatorze. Caleb avait quatre-vingt-cinq ans. Des géants occupaient encore la montagne qu'il voulait. Et il a dit ceci.",
                  "Esta noche en Cover to Cover leemos Josué doce al catorce. Caleb tenía ochenta y cinco años. Todavía había gigantes en el monte que él quería. Y dijo esto.")),
 ('n05', 'x3_d', V('Joshua 14:11')),
 ('n06', 'x3_e', ("That afternoon Daddy took Dre to his old barbershop on Mack. The same one Dre used to take Tyrese to. He sat him in the chair and said, Get him cleaned up. He's starting over.",
                  "Cet après-midi-là, Papa a emmené Dre à son vieux salon de coiffure sur Mack. Celui-là même où Dre emmenait Tyrese. Il l'a assis dans le fauteuil et a dit : Arrangez-le. Il recommence à zéro.",
                  "Esa tarde Papá llevó a Dre a su vieja barbería en la calle Mack. La misma a la que Dre llevaba a Tyrese. Lo sentó en la silla y dijo: Arréglenlo. Va a empezar de nuevo.")),
 ('n07', 'x3_f', ("In the unseen, Marcus said Daddy looked different. Not young. Just strong. Like that old cardigan was armor. But something was riding on Dre's back. Its name was on its robe. Shame.",
                  "Dans l'invisible, Marcus a dit que Papa avait l'air différent. Pas jeune. Juste fort. Comme si son vieux gilet était une armure. Mais quelque chose était accroché au dos de Dre. Son nom était sur sa robe. Honte.",
                  "En lo invisible, Marcus dijo que Papá se veía diferente. No joven. Solo fuerte. Como si ese suéter viejo fuera una armadura. Pero algo iba montado en la espalda de Dre. Su nombre estaba en su túnica. Vergüenza.")),
 ('n08', 'x3_g', ("When the barber turned the chair around, Dre looked in the mirror and couldn't hold it together. He said, I don't remember the last time somebody wanted me around. Daddy said, Well. Get used to it.",
                  "Quand le coiffeur a retourné le fauteuil, Dre s'est regardé dans le miroir et n'a pas pu se retenir. Il a dit : Je ne me souviens pas de la dernière fois que quelqu'un a voulu de moi. Papa a dit : Eh bien. Habitue-toi.",
                  "Cuando el barbero volteó la silla, Dre se vio en el espejo y no pudo aguantarse. Dijo: No me acuerdo de la última vez que alguien me quiso cerca. Papá dijo: Pues. Acostúmbrate.")),
 ('n09', 'x3_g', CTA(45)),
], {
 'x3_a': f"{NAOMI} laying a blanket over {DRE} asleep on a couch in the early morning, gentle, dawn light, {HOUSE}" + MOD,
 'x3_b': f"{WALTER} setting his coffee mug down firmly on a kitchen table in the morning, decided, {HOUSE}, the other people at the table all African American with dark brown skin" + MOD,
 'x3_c': f"{PEARL} looking sharply over her gold-rimmed glasses across a kitchen table, half amused and half worried, morning light, {GHOUSE}" + MOD,
 'x3_d': "the aged Caleb, eighty-five years old with a long white beard, in bronze armor over a long-sleeved robe, standing before Joshua and pointing toward a great rugged mountain with walled cities on its heights" + BIB,
 'x3_e': f"{WALTER} with a hand on the shoulder of {DRE} who sits in a barber chair, {SHOP}" + MOD,
 'x3_f': f"{WALTER} standing beside a barber chair glowing with a soft golden armor of light, in the chair a young African American with dark brown skin man with short braids, and clinging to the young man's back {SHAME}, its face hidden in the darkness of its hood" + NAMED,
 'x3_g': f"{DRE} looking into a barbershop mirror with a fresh haircut and tears in his eyes, {WALTER} smiling behind him, {SHOP}" + MOD,
}, {'x3_f': "the shadow tightens its grip on the young man's shoulders, the old man's golden light grows brighter, smoke curls back, slow push in"})

ep('uw46', 4, [
 ('n01', 'x4_a', ("Previously, Daddy took Dre home. And sat him down in the barber's chair.",
                  "Précédemment, Papa a ramené Dre chez lui. Et l'a fait asseoir dans le fauteuil du coiffeur.",
                  "Anteriormente, Papá se llevó a Dre a su casa. Y lo sentó en la silla del barbero.")),
 ('n02', 'x4_b', ("Dre spent the week looking for work. The warehouse said no. The car wash said no. The grocery store took one look at his record and said, We'll call you. They didn't.",
                  "Dre a passé la semaine à chercher du travail. L'entrepôt a dit non. Le lave-auto a dit non. L'épicerie a jeté un coup d'œil à son casier et a dit : On vous rappellera. Ils n'ont pas rappelé.",
                  "Dre pasó la semana buscando trabajo. En la bodega le dijeron que no. En el autolavado le dijeron que no. En el supermercado vieron sus antecedentes y le dijeron: Le llamamos. No le llamaron.")),
 't0',
 ('n03', 'x4_c', ("Friday night he sat on Daddy's porch and said, It's no use, Mr. Walter. Everything in front of me is too big. And Shame kept whispering in his ear. Who's going to hire somebody like you?",
                  "Vendredi soir, il s'est assis sur le perron de Papa et a dit : Ça ne sert à rien, monsieur Walter. Tout ce qui est devant moi est trop grand. Et la Honte lui chuchotait sans arrêt à l'oreille : Qui va embaucher quelqu'un comme toi ?",
                  "El viernes en la noche se sentó en el porche de Papá y dijo: No tiene caso, señor Walter. Todo lo que tengo enfrente es demasiado grande. Y la Vergüenza le seguía susurrando al oído: ¿Quién va a contratar a alguien como tú?")),
 ('n04', 'x4_d', ("Tonight in Cover to Cover we read Joshua fifteen to seventeen. The tribe of Joseph told Joshua their land was too small. Nothing but forest. And the enemy had iron chariots. Listen to what Joshua told them.",
                  "Ce soir dans Cover to Cover, nous lisons Josué quinze à dix-sept. La tribu de Joseph a dit à Josué que son territoire était trop petit. Rien que de la forêt. Et l'ennemi avait des chars de fer. Écoute ce que Josué leur a répondu.",
                  "Esta noche en Cover to Cover leemos Josué quince al diecisiete. La tribu de José le dijo a Josué que su tierra era muy pequeña. Puro bosque. Y el enemigo tenía carros herrados. Escucha lo que Josué les contestó.")),
 ('n05', 'x4_d', V('Joshua 17:18')),
 ('n06', 'x4_e', ("Daddy handed him a broom. He said, Mr. Otis needs his floor swept at the shop. Six in the morning. It's a forest. Cut it down. Dre swept that barbershop floor every morning that week. Before anybody asked.",
                  "Papa lui a tendu un balai. Il a dit : Monsieur Otis a besoin qu'on balaie le salon. Six heures du matin. C'est une forêt. Coupe-la. Dre a balayé le sol de ce salon chaque matin de la semaine. Avant que quiconque le lui demande.",
                  "Papá le dio una escoba. Le dijo: El señor Otis necesita que le barran el piso de la barbería. A las seis de la mañana. Es un bosque. Córtalo. Dre barrió el piso de esa barbería todas las mañanas de esa semana. Antes de que nadie se lo pidiera.")),
 ('n07', 'x4_f', ("Saturday, Mr. Otis watched him a long time. Then he handed him a pair of clippers and said, Let's see your hands. Mr. Otis is eighty-one. He's been waiting twelve years for somebody to teach.",
                  "Samedi, monsieur Otis l'a observé longtemps. Puis il lui a tendu une tondeuse et a dit : Montre-moi tes mains. Monsieur Otis a quatre-vingt-un ans. Ça fait douze ans qu'il attend quelqu'un à qui apprendre.",
                  "El sábado, el señor Otis lo observó un buen rato. Luego le dio una máquina de cortar pelo y le dijo: A ver esas manos. El señor Otis tiene ochenta y un años. Lleva doce años esperando a alguien a quien enseñarle.")),
 ('n08', 'x4_g', ("In the unseen, every time that broom went across the floor, Shame lost a little more of its grip. Marcus said by Saturday it was only hanging on by one hand.",
                  "Dans l'invisible, chaque fois que ce balai passait sur le sol, la Honte perdait un peu plus de sa prise. Marcus a dit que samedi, elle ne tenait plus que d'une main.",
                  "En lo invisible, cada vez que esa escoba pasaba por el piso, la Vergüenza perdía un poco más de su agarre. Marcus dijo que para el sábado solo se sostenía de una mano.")),
 ('n09', 'x4_g', CTA(46)),
], {
 'x4_a': f"{DRE} sitting in a barber chair with a fresh haircut, quietly hopeful, {SHOP}" + MOD,
 'x4_b': f"{DRE} walking away from a warehouse loading dock in the gray winter cold, shoulders slumped, rejected" + MOD,
 'x4_c': f"{WALTER} sitting in a folding chair on the porch of an old brick bungalow at night, beside him on the steps a young African American with dark brown skin man with short braids in a black puffer jacket, head down" + MOD,
 'x4_d': "Joshua in bronze armor and a long-sleeved robe pointing up toward a dense forested mountain while men of the tribe of Joseph holding axes look on, iron chariots of the Canaanites gleaming in the valley below" + BIB,
 'x4_e': f"{DRE} pushing a wide push broom across the checkered floor of an empty old Detroit barbershop at dawn, sweeping up hair clippings, the broom clearly in both hands, soft early light through the front window" + MOD,
 'x4_f': f"{DRE} carefully holding hair clippers for the first time, concentrating, learning, {SHOP}" + MOD,
 'x4_g': f"{SHAME} dangling off a young man's back by one hand as he sweeps a barbershop floor, golden light rising from the floor wherever the broom has passed" + NAMED,
}, {'x4_g': 'the shadow slips and dangles by one hand, golden light spreads across the floor with each sweep of the broom, slow push in',
    'x4_e': 'he sweeps steadily across the floor, dust drifts in the morning light, camera slowly dollies in'})

ep('uw47', 5, [
 ('n01', 'x5_a', ("Previously, Dre picked up a broom. And Mr. Otis handed him the clippers.",
                  "Précédemment, Dre a pris un balai. Et monsieur Otis lui a tendu la tondeuse.",
                  "Anteriormente, Dre tomó una escoba. Y el señor Otis le dio la máquina de cortar pelo.")),
 ('n02', 'x5_b', ("Every Sunday, Dre drove Daddy to church. And every Sunday, he parked across the street and waited in the car. Engine off. Just like before.",
                  "Chaque dimanche, Dre conduisait Papa à l'église. Et chaque dimanche, il se garait en face et attendait dans la voiture. Moteur éteint. Comme avant.",
                  "Cada domingo, Dre llevaba a Papá a la iglesia. Y cada domingo, se estacionaba enfrente y esperaba en el carro. Con el motor apagado. Igual que antes.")),
 't0',
 ('n03', 'x5_c', ("This Sunday, Tyrese walked out in the middle of the sermon, crossed the street and knocked on the window. He said, Cuz. How long you going to sit out here?",
                  "Ce dimanche, Tyrese est sorti au milieu du sermon, a traversé la rue et a frappé à la vitre. Il a dit : Cousin. Jusqu'à quand tu vas rester assis là dehors ?",
                  "Este domingo, Tyrese se salió a la mitad del sermón, cruzó la calle y tocó la ventana. Dijo: Primo. ¿Hasta cuándo te vas a quedar aquí afuera?")),
 ('n04', 'x5_d', ("Tonight in Cover to Cover we read Joshua eighteen to twenty. God set apart six cities of refuge. Somebody running for his life could come to the gate. And this is what the elders were told to do.",
                  "Ce soir dans Cover to Cover, nous lisons Josué dix-huit à vingt. Dieu a mis à part six villes de refuge. Celui qui fuyait pour sa vie pouvait venir à la porte. Et voici ce que les anciens devaient faire.",
                  "Esta noche en Cover to Cover leemos Josué dieciocho al veinte. Dios apartó seis ciudades de refugio. El que huía para salvar su vida podía llegar a la puerta. Y esto es lo que se les mandó hacer a los ancianos.")),
 ('n05', 'x5_d', V('Joshua 20:4')),
 ('n06', 'x5_e', ("Dre got out of the car. He walked up to the church door. And standing in the doorway were the old men from the barbershop. Mr. Otis. Deacon Harris. Daddy. Dre said, I've done a lot of wrong. I don't know if I'm allowed in there.",
                  "Dre est sorti de la voiture. Il a marché jusqu'à la porte de l'église. Et dans l'embrasure se tenaient les vieux du salon de coiffure. Monsieur Otis. Diacre Harris. Papa. Dre a dit : J'ai fait beaucoup de mal. Je ne sais pas si j'ai le droit d'entrer.",
                  "Dre se bajó del carro. Caminó hasta la puerta de la iglesia. Y parados en la entrada estaban los viejos de la barbería. El señor Otis. El diácono Harris. Papá. Dre dijo: He hecho mucho mal. No sé si me dejan entrar ahí.")),
 ('n07', 'x5_f', ("Daddy said, Son, you're standing at the gate. That's all you had to do. And they walked him in. Mama Pearl scooted over and made room on the pew.",
                  "Papa a dit : Fiston, tu te tiens à la porte. C'est tout ce que tu avais à faire. Et ils l'ont fait entrer. Maman Pearl s'est poussée pour lui faire de la place sur le banc.",
                  "Papá dijo: Hijo, ya estás parado en la puerta. Eso es todo lo que tenías que hacer. Y lo metieron. Mamá Pearl se recorrió y le hizo lugar en la banca.")),
 ('n08', 'x5_g', ("In the unseen, Marcus said Shame stopped at the bottom of the church steps. It couldn't go one step further. And Dre walked in without it.",
                  "Dans l'invisible, Marcus a dit que la Honte s'est arrêtée au pied des marches de l'église. Elle ne pouvait pas faire un pas de plus. Et Dre est entré sans elle.",
                  "En lo invisible, Marcus dijo que la Vergüenza se detuvo al pie de los escalones de la iglesia. No pudo dar ni un paso más. Y Dre entró sin ella.")),
 ('n09', 'x5_g', CTA(47)),
], {
 'x5_a': f"{DRE} proudly holding hair clippers behind an empty barber chair, {SHOP}" + MOD,
 'x5_b': f"{DRE} sitting alone behind the wheel of a black car parked across the street from a small brick church on a snowy Sunday morning" + MOD,
 'x5_c': f"{TYRESE} in Sunday clothes knocking on the driver's window of a black car parked on a snowy Detroit street, morning" + MOD,
 'x5_d': "an Israelite man in a dusty long-sleeved robe arriving out of breath at the great stone gate of an ancient city of refuge, gray-bearded elders in long robes rising from their seats at the gate to receive him" + BIB,
 'x5_e': f"{DRE} standing at the foot of the steps of a small brick church on a snowy morning, looking up toward the open doorway, warm light spilling out around the dark silhouettes of three elderly deacons" + MOD,
 'x5_f': f"{WALTER} walking beside {DRE} down the aisle of a small Detroit church, the congregation turning to look, warm light" + MOD,
 'x5_g': f"{SHAME} stopped at the foot of snowy church steps, unable to climb, as a young man walks up into a doorway full of golden light" + NAMED,
}, {'x5_g': 'the shadow strains forward but cannot climb the steps, the doorway light swells, the young man walks in, slow push in'})

ep('uw48', 6, [
 ('n01', 'x6_a', ("Previously, Dre stood at the gate. And the old men brought him in.",
                  "Précédemment, Dre s'est tenu à la porte. Et les vieux l'ont fait entrer.",
                  "Anteriormente, Dre se paró en la puerta. Y los viejos lo metieron.")),
 ('n02', 'x6_b', ("There was still one door Dre hadn't knocked on. Lorna's. He had threatened her boys. She hadn't said one word to him since.",
                  "Il restait une porte à laquelle Dre n'avait pas frappé. Celle de Lorna. Il avait menacé ses garçons. Elle ne lui avait pas dit un mot depuis.",
                  "Todavía quedaba una puerta en la que Dre no había tocado. La de Lorna. Había amenazado a sus muchachos. Ella no le había dicho ni una palabra desde entonces.")),
 't0',
 ('n03', 'x6_c', ("Sunday dinner at Daddy's. Lorna came in from a double shift, saw Dre at the table, and stopped in the doorway. Nobody breathed. Jalen hid behind Tyrese.",
                  "Dîner du dimanche chez Papa. Lorna est arrivée après une double garde, a vu Dre à table, et s'est arrêtée à la porte. Personne ne respirait. Jalen s'est caché derrière Tyrese.",
                  "Cena del domingo en casa de Papá. Lorna llegó de un turno doble, vio a Dre en la mesa y se detuvo en la puerta. Nadie respiraba. Jalen se escondió detrás de Tyrese.")),
 ('n04', 'x6_d', ("Dre stood up. He said, Aunt Lorna. I scared your babies. I put that bag under your house. I'm sorry. I'll sweep floors for the rest of my life if that's what it takes.",
                  "Dre s'est levé. Il a dit : Tante Lorna. J'ai fait peur à tes petits. J'ai mis ce sac sous ta maison. Pardon. Je balaierai des planchers le reste de ma vie s'il le faut.",
                  "Dre se puso de pie. Dijo: Tía Lorna. Asusté a tus niños. Puse esa maleta debajo de tu casa. Perdóname. Barro pisos el resto de mi vida si eso es lo que hace falta.")),
 ('n05', 'x6_e', ("Tonight in Cover to Cover we read Joshua twenty-one to twenty-three. Israel finally rested in the land. And the Bible stops to say something about every promise God had made.",
                  "Ce soir dans Cover to Cover, nous lisons Josué vingt et un à vingt-trois. Israël s'est enfin reposé dans le pays. Et la Bible s'arrête pour dire quelque chose de chaque promesse que Dieu avait faite.",
                  "Esta noche en Cover to Cover leemos Josué veintiuno al veintitrés. Israel por fin reposó en la tierra. Y la Biblia se detiene para decir algo de cada promesa que Dios había hecho.")),
 ('n06', 'x6_e', V('Joshua 21:45')),
 ('n07', 'x6_f', ("Lorna looked at him a long time. Then she pulled out the chair next to her. She said, Sit down, baby. Your food's getting cold. And Jalen came out from behind his brother and sat down on Dre's other side.",
                  "Lorna l'a regardé longtemps. Puis elle a tiré la chaise à côté d'elle. Elle a dit : Assieds-toi, mon grand. Ton assiette refroidit. Et Jalen est sorti de derrière son frère et s'est assis de l'autre côté de Dre.",
                  "Lorna lo miró un buen rato. Luego jaló la silla junto a ella. Dijo: Siéntate, mijo. Se te está enfriando la comida. Y Jalen salió de detrás de su hermano y se sentó del otro lado de Dre.")),
 ('n08', 'x6_g', ("In the unseen, Marcus said the angels from the porches were all in Daddy's dining room. Standing around the walls. Shoulder to shoulder. And every one of them was smiling.",
                  "Dans l'invisible, Marcus a dit que les anges des perrons étaient tous dans la salle à manger de Papa. Debout le long des murs. Épaule contre épaule. Et chacun d'eux souriait.",
                  "En lo invisible, Marcus dijo que los ángeles de los porches estaban todos en el comedor de Papá. Parados alrededor de las paredes. Hombro con hombro. Y todos estaban sonriendo.")),
 ('n09', 'x6_g', CTA(48)),
], {
 'x6_a': f"{PEARL} sitting in a church pew, warm church light, beside her a young African American with dark brown skin man with short braids in a black puffer jacket, quiet and humble" + MOD,
 'x6_b': f"{LORNA} standing alone at a snowy Detroit bus stop at dawn after a night shift, tired and guarded" + MOD,
 'x6_c': f"{LORNA} frozen in the doorway of a dining room, staring at someone, warm lamplight, {GHOUSE}" + MOD,
 'x6_d': f"{DRE} standing up at a Sunday dinner table, speaking humbly with his hands open, {GHOUSE}, everyone at the table African American with dark brown skin" + MOD,
 'x6_e': "the tribes of Israel resting peacefully among green hills, vineyards and stone villages in golden evening light, families at their tents, shepherds with their flocks" + BIB,
 'x6_f': f"{LORNA} pulling out a chair for {DRE} at a Sunday dinner table, her face softening, warm lamplight, {GHOUSE}, everyone at the table African American with dark brown skin" + MOD,
 'x6_g': "a crowded old family dining room in the unseen realm, tall armored angels with great white wings standing shoulder to shoulder around the walls, glowing and smiling, a family eating at the table below" + UNSEEN,
}, {'x6_g': 'the angels shimmer with soft light, wings shifting gently, the family laughs at the table, camera slowly circles the room'})

ep('uw49', 7, [
 ('n01', 'x7_a', ("Previously, Lorna pulled out a chair for Dre. And the angels in Daddy's dining room were smiling.",
                  "Précédemment, Lorna a tiré une chaise pour Dre. Et les anges dans la salle à manger de Papa souriaient.",
                  "Anteriormente, Lorna le jaló una silla a Dre. Y los ángeles en el comedor de Papá estaban sonriendo.")),
 ('n02', 'x7_b', ("Saturday, Dre came to see me. He said, Miss Naomi, I want to be baptized. Tomorrow. Before I lose my nerve.",
                  "Samedi, Dre est venu me voir. Il a dit : Madame Naomi, je veux être baptisé. Demain. Avant de perdre courage.",
                  "El sábado, Dre vino a verme. Dijo: Señora Naomi, quiero bautizarme. Mañana. Antes de que me gane el miedo.")),
 't0',
 ('n03', 'x7_c', ("Tonight in Cover to Cover we read the last chapter of Joshua. Joshua was old. He gathered all of Israel at Shechem and told them they had to choose.",
                  "Ce soir dans Cover to Cover, nous lisons le dernier chapitre de Josué. Josué était vieux. Il a rassemblé tout Israël à Sichem et leur a dit qu'ils devaient choisir.",
                  "Esta noche en Cover to Cover leemos el último capítulo de Josué. Josué ya era viejo. Reunió a todo Israel en Siquem y les dijo que tenían que escoger.")),
 ('n04', 'x7_c', V('Joshua 24:15')),
 ('n05', 'x7_d', ("Sunday morning Dre went down into the water at Mama Pearl's church. Tyrese on one side. Daddy on the other. When he came up, Lorna was the loudest one in the building.",
                  "Dimanche matin, Dre est descendu dans l'eau à l'église de Maman Pearl. Tyrese d'un côté. Papa de l'autre. Quand il est remonté, Lorna était la plus bruyante de toute l'église.",
                  "El domingo en la mañana Dre bajó al agua en la iglesia de Mamá Pearl. Tyrese de un lado. Papá del otro. Cuando salió, Lorna era la que más gritaba en todo el edificio.")),
 ('n06', 'x7_e', ("Marcus saw it. In the unseen, Shame was still waiting outside on the church steps. When Dre came up out of the water, it just came apart like smoke. And the angel lowered his sword and put his hand over his heart. Like a soldier saluting his King.",
                  "Marcus l'a vu. Dans l'invisible, la Honte attendait encore dehors sur les marches de l'église. Quand Dre est sorti de l'eau, elle s'est simplement dissipée comme de la fumée. Et l'ange a baissé son épée et a posé la main sur son cœur. Comme un soldat qui salue son Roi.",
                  "Marcus lo vio. En lo invisible, la Vergüenza seguía esperando afuera en los escalones de la iglesia. Cuando Dre salió del agua, simplemente se deshizo como humo. Y el ángel bajó su espada y se puso la mano sobre el corazón. Como un soldado que saluda a su Rey.")),
 ('n07', 'x7_f', ("But tonight we also start Judges. And one verse there scared me. After Joshua's generation was gone, listen to what happened.",
                  "Mais ce soir, nous commençons aussi les Juges. Et un verset m'a fait peur. Après la génération de Josué, écoute ce qui est arrivé.",
                  "Pero esta noche también empezamos Jueces. Y un versículo me dio miedo. Después de que se fue la generación de Josué, escucha lo que pasó.")),
 ('n08', 'x7_f', V('Judges 2:10')),
 ('n09', 'x7_g', ("So on Monday at three o'clock, there was a new face on the porches on Jalen's street. Twenty years old. Fresh haircut. Folding chair. Dre. Walking the little ones home.",
                  "Alors lundi à quinze heures, il y avait un nouveau visage sur les perrons de la rue de Jalen. Vingt ans. Coupe toute fraîche. Chaise pliante. Dre. Qui raccompagnait les petits.",
                  "Así que el lunes a las tres, había una cara nueva en los porches de la calle de Jalen. Veinte años. Corte de pelo recién hecho. Silla plegable. Dre. Acompañando a los pequeños a casa.")),
 ('n10', 'x7_g', CTA(49)),
], {
 'x7_a': f"{LORNA} smiling at a crowded Sunday dinner table, {DRE} seated beside her, warm lamplight, {GHOUSE}" + MOD,
 'x7_b': f"{DRE} standing at the front door of a small house talking earnestly with {NAOMI} on a Saturday afternoon, {HOUSE}" + MOD,
 'x7_c': "the aged Joshua with long white hair in a long-sleeved robe standing beside a great plain rough uncarved standing stone with no writing or markings under an oak tree at Shechem, addressing the vast assembly of Israel" + BIB,
 'x7_d': f"{DRE} wearing a plain white baptism robe, waist-deep in the water of a church baptistery, rising up joyful and soaking wet, beside him a tall heavyset African American with dark brown skin teenage boy in a plain white robe, warm church light" + MOD,
 'x7_e': f"{ARMOR} standing inside a small church in the unseen realm with his sword lowered and one hand over his heart, outside the open doors a shadowy robed figure dissolving into smoke on the snowy steps" + UNSEEN,
 'x7_f': "an old Israelite elder in a long-sleeved robe sitting alone at the edge of a stone village at evening, watching young Israelites walk past him toward a crude carved stone idol statue standing on a hilltop" + BIB,
 'x7_g': f"{DRE} sitting in a folding chair on a Detroit porch in winter with a fresh haircut, waving to young children walking home from a bus stop, {JALEN} among them, warm afternoon light" + MOD,
}, {'x7_e': 'the shadow on the steps breaks apart into drifting smoke, the angel lowers his sword and places a hand over his heart, light swells, slow push in',
    'x7_d': 'he rises up out of the water, water streaming off, he lifts his face and laughs, camera slowly pushes in'})

DEF_MOT = ('the figures move slowly and menacingly, smoke curls and drifts, shafts of light sweep across, camera slowly pushes in',
           'people move naturally, breathe and blink, hair and clothes stir, light flickers, camera slowly dollies in')
BIB_MOT = 'robes and dust move in the wind, people move naturally, camera slowly pans across the scene'
for k, d in E.items():
    for s, p in d['shots'].items():
        d['motion'].setdefault(s, BIB_MOT if 'ancient Israel' in p else DEF_MOT[0] if 'unseen spiritual realm' in p else DEF_MOT[1])

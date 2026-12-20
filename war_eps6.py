"""The Unseen War, Season 6: The Porch Watch. Cover to Cover Days 64-70 (Jan 24 - Jan 30): Deuteronomy 17 - Joshua 6.
Tyrese (the boy from the hallways) is pressed to run with his cousin's crew, and Fear rides on his back. Same characters and look as Seasons 1-5.
Week 6 upgrades: every recurring character is drawn from one reference picture (CHARS below -> ep/refs), armor and angel moments, more motion."""
import sys
sys.path.insert(0, '/home/claude/war')
from kv import v as K
from war_eps import NAOMI, MARCUS, ANGEL, MOD, UNSEEN, BIB, BISI, FUNNY
from war_eps3 import NAMED, SP
from war_eps4 import WALTER, PEARL, GHOUSE
from war_eps5 import DEVON, TYRESE, MSK

DRE = "a lean Black young man about twenty with a thin mustache and short braids, wearing a black puffer jacket"
JALEN = "a small Black boy about ten with a round face and a short haircut, wearing a puffy orange winter coat"
LORNA = "a tired Black woman in her early forties with her hair pulled back in a low bun, wearing light blue nurse aide scrubs"
HOUSE = "in a modest Detroit east side home"
FEAR = SP('FEAR')
ARMOR = "a towering warrior angel in full gleaming white and gold armor, helmet, breastplate, shield and a sword of light, great white wings, face calm and stern"
# one reference picture per recurring character (ep/refs/<key>.webp); a shot that names the character is drawn from it
CHARS = {'naomi': [NAOMI], 'marcus': [MARCUS], 'tyrese': [TYRESE], 'devon': [DEVON], 'msk': [MSK], 'walter': [WALTER], 'pearl': [PEARL],
         'bisi': [BISI], 'dre': [DRE], 'jalen': [JALEN], 'lorna': [LORNA], 'angel': [ANGEL, ARMOR]}

E = {}; TR = {}; VREF = {}
T = {36: ('Fear Not', 'Ne craignez point', 'No temáis'),
     37: ('Bring Them Again', 'Tu les ramèneras', 'Los volverás'),
     38: ('The Feeble Behind Thee', 'Les faibles derrière toi', 'Los flacos detrás de ti'),
     39: ('Seven Ways', 'Par sept chemins', 'Por siete caminos'),
     40: ('Choose Life', 'Choisis la vie', 'Escoge la vida'),
     41: ('The Everlasting Arms', 'Les bras éternels', 'Los brazos eternos'),
     42: ('The Captain of the Host', "Le chef de l'armée", 'El Príncipe del ejército')}
def CTA(n):
    nt = T.get(n + 1)
    if nt: return (f"Tomorrow, on The Unseen War: {nt[0]}. Comment Received if this spoke to you. And read along with us every day, free, on Community Covenant.",
                   f"Demain, dans La guerre invisible : {nt[1]}. Commente Reçu si ce message t'a parlé. Et lis avec nous chaque jour, gratuitement, sur Community Covenant.",
                   f"Mañana, en La guerra invisible: {nt[2]}. Comenta Recibido si esto te habló. Y lee con nosotros cada día, gratis, en Community Covenant.")
    return ("The Unseen War returns with Season seven. Comment Received if you're praying for someone who is still outside the door. And keep reading with us every day, free, on Community Covenant.",
            "La guerre invisible revient avec la saison sept. Commente Reçu si tu pries pour quelqu'un qui est encore à la porte. Et continue de lire avec nous chaque jour, gratuitement, sur Community Covenant.",
            "La guerra invisible vuelve con la temporada siete. Comenta Recibido si oras por alguien que todavía está afuera de la puerta. Y sigue leyendo con nosotros cada día, gratis, en Community Covenant.")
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
    E[key] = dict(n=n, title=(T[num][0].upper(), f'THE UNSEEN WAR · SEASON 6 · EPISODE {n}'), L=en, shots=shots, motion=dict(motion or {}),
                  fr_es_title=(T[num][1], T[num][2]))
    TR[key] = tr

ep('uw36', 1, [
 ('n01', 'x1_a', ("It was eleven at night when somebody pounded on our door. I looked through the window. It was Tyrese. The boy who used to push Marcus into lockers. Shaking.",
                  "Il était vingt-trois heures quand quelqu'un a cogné à notre porte. J'ai regardé par la fenêtre. C'était Tyrese. Le garçon qui poussait Marcus contre les casiers. Il tremblait.",
                  "Eran las once de la noche cuando alguien golpeó nuestra puerta. Miré por la ventana. Era Tyrese. El muchacho que empujaba a Marcus contra los casilleros. Temblando.")),
 ('n02', 'x1_b', ("In the unseen, he wasn't alone on my porch. Something was riding on his back with its arms around his neck. Its name was on its robe. Fear.",
                  "Dans l'invisible, il n'était pas seul sur mon perron. Quelque chose était accroché à son dos, les bras autour de son cou. Son nom était sur sa robe. Peur.",
                  "En lo invisible, no estaba solo en mi porche. Algo iba montado en su espalda con los brazos alrededor de su cuello. Su nombre estaba en su túnica. Miedo.")),
 't0',
 ('n03', 'x1_c', ("He sat at my kitchen table and wouldn't take his coat off. His cousin Dre and the boys on his block want him running with them by Friday. And if he says no, they said they'll come for his little brother Jalen instead.",
                  "Il s'est assis à ma table de cuisine sans enlever son manteau. Son cousin Dre et les gars de son quartier veulent qu'il les rejoigne avant vendredi. Et s'il refuse, ils ont dit qu'ils s'en prendraient à son petit frère Jalen.",
                  "Se sentó en mi mesa de la cocina y no se quitó el abrigo. Su primo Dre y los muchachos de su cuadra quieren que ande con ellos para el viernes. Y si dice que no, dijeron que irán por su hermanito Jalen.")),
 ('n04', 'x1_d', ("Marcus looked past him, toward the front door. And for the first time since he started seeing, he said, Mom. The angel. He's not just standing there tonight. He drew his sword.",
                  "Marcus a regardé derrière lui, vers la porte d'entrée. Et pour la première fois depuis qu'il voit, il a dit : Maman. L'ange. Ce soir, il ne reste pas juste debout. Il a tiré son épée.",
                  "Marcus miró más allá de él, hacia la puerta. Y por primera vez desde que empezó a ver, dijo: Mamá. El ángel. Esta noche no está solo parado ahí. Sacó su espada.")),
 ('n05', 'x1_e', ("Tonight in Cover to Cover we read Deuteronomy seventeen to twenty. Before Israel ever went into battle, God gave the priest one thing to say to the army.",
                  "Ce soir dans Cover to Cover, nous lisons Deutéronome dix-sept à vingt. Avant qu'Israël parte au combat, Dieu a donné au prêtre une seule chose à dire à l'armée.",
                  "Esta noche en Cover to Cover leemos Deuteronomio diecisiete al veinte. Antes de que Israel saliera a la batalla, Dios le dio al sacerdote una sola cosa que decirle al ejército.")),
 ('n06', 'x1_e', V('Deuteronomy 20:3-4')),
 ('n07', 'x1_f', ("I didn't have a plan. I had a pot of tea and a Bible. I put my hand on that boy's shoulder and read it to him again. Slowly. And Fear loosened its grip. Just a little.",
                  "Je n'avais pas de plan. J'avais une théière et une Bible. J'ai posé la main sur l'épaule de ce garçon et je le lui ai relu. Lentement. Et la Peur a desserré son étreinte. Juste un peu.",
                  "No tenía un plan. Tenía una tetera y una Biblia. Le puse la mano en el hombro a ese muchacho y se lo volví a leer. Despacio. Y el Miedo aflojó su agarre. Solo un poco.")),
 ('n08', 'x1_g', CTA(36)),
], {
 'x1_a': f"{TYRESE} standing on the porch of a small Detroit house at night in the cold, breath fogging, fist raised to knock, porch light on" + MOD,
 'x1_b': f"{FEAR} clinging to the back of a teenage boy in a red varsity jacket on a dark porch, its arms wrapped around his neck" + NAMED,
 'x1_c': f"{TYRESE} sitting at a kitchen table at night still in his jacket, frightened and close to tears, his head in his hands, {NAOMI} across from him listening with deep concern, {HOUSE}" + MOD,
 'x1_d': f"{MARCUS} standing in a dim hallway at night staring toward the front door, eyes wide, {HOUSE}" + MOD,
 'x1_e': "an Israelite priest in white linen robes and a turban standing before the ranks of the army of Israel, enemy horses and chariots on the far hills" + BIB,
 'x1_f': f"{NAOMI} with her hand on a teenage boy's shoulder, reading from an open Bible at a kitchen table at night, a teapot between them, {HOUSE}" + MOD,
 'x1_g': f"{ARMOR} drawing his sword of light on the front porch of a small Detroit house at night, wings spreading, a shadowy robed figure recoiling down the steps" + UNSEEN,
}, {'x1_g': 'the angel draws a blazing sword of light and spreads his wings, the shadow recoils, sparks of light drift, slow push in',
    'x1_b': 'the shadow tightens its arms around the boy, smoke curls off its robe, the boy shivers, slow push in'})

ep('uw37', 2, [
 ('n01', 'x2_a', ("Previously, Tyrese told us the boys on his block wanted him by Friday. Or they'd come for his little brother.",
                  "Précédemment, Tyrese nous a dit que les gars de son quartier le voulaient avant vendredi. Sinon, ils s'en prendraient à son petit frère.",
                  "Anteriormente, Tyrese nos dijo que los muchachos de su cuadra lo querían para el viernes. O irían por su hermanito.")),
 ('n02', 'x2_b', ("Monday after school, Jalen didn't come home. He's ten. Tyrese called Marcus three times in two minutes. I could hear him through the phone.",
                  "Lundi après l'école, Jalen n'est pas rentré. Il a dix ans. Tyrese a appelé Marcus trois fois en deux minutes. Je l'entendais à travers le téléphone.",
                  "El lunes después de clases, Jalen no llegó a casa. Tiene diez años. Tyrese le llamó a Marcus tres veces en dos minutos. Yo lo oía a través del teléfono.")),
 't0',
 ('n03', 'x2_c', ("Marcus grabbed his coat. Devon grabbed his. I grabbed my keys. Marcus said, Mom, he's my brother now too.",
                  "Marcus a pris son manteau. Devon a pris le sien. J'ai pris mes clés. Marcus a dit : Maman, maintenant c'est mon frère aussi.",
                  "Marcus agarró su abrigo. Devon agarró el suyo. Yo agarré mis llaves. Marcus dijo: Mamá, ahora él también es mi hermano.")),
 ('n04', 'x2_d', ("Tonight in Cover to Cover we read Deuteronomy twenty-one to twenty-four. Even when it's only your neighbor's sheep that wanders off, God says you don't get to look away.",
                  "Ce soir dans Cover to Cover, nous lisons Deutéronome vingt et un à vingt-quatre. Même quand c'est seulement le mouton de ton voisin qui s'égare, Dieu dit que tu n'as pas le droit de détourner les yeux.",
                  "Esta noche en Cover to Cover leemos Deuteronomio veintiuno al veinticuatro. Aunque sea solo la oveja de tu vecino la que se pierde, Dios dice que no puedes mirar para otro lado.")),
 ('n05', 'x2_d', V('Deuteronomy 22:1')),
 ('n06', 'x2_e', ("We found him at the old rec center on Mack, sitting alone in the dark on the top bleacher in his orange coat. He was scared to go home because of the cars that park outside his house.",
                  "On l'a trouvé à l'ancien centre de loisirs sur Mack, assis seul dans le noir sur le dernier gradin, dans son manteau orange. Il avait peur de rentrer à cause des voitures garées devant chez lui.",
                  "Lo encontramos en el viejo centro recreativo de la calle Mack, sentado solo en la oscuridad en la grada de arriba con su abrigo naranja. Tenía miedo de ir a casa por los carros que se estacionan frente a su casa.")),
 ('n07', 'x2_f', ("In the unseen, Fear had followed Jalen too. But when Marcus sat down beside him, it backed up a row. And when Devon sat on his other side, it backed up two.",
                  "Dans l'invisible, la Peur avait suivi Jalen aussi. Mais quand Marcus s'est assis à côté de lui, elle a reculé d'un rang. Et quand Devon s'est assis de l'autre côté, elle a reculé de deux.",
                  "En lo invisible, el Miedo también había seguido a Jalen. Pero cuando Marcus se sentó a su lado, retrocedió una fila. Y cuando Devon se sentó del otro lado, retrocedió dos.")),
 ('n08', 'x2_g', ("Tyrese ran in, picked his little brother up off the bleachers and held him like he was five years old. Marcus said it was the first time he ever saw Tyrese cry.",
                  "Tyrese est arrivé en courant, a soulevé son petit frère des gradins et l'a serré comme s'il avait cinq ans. Marcus a dit que c'était la première fois qu'il voyait Tyrese pleurer.",
                  "Tyrese entró corriendo, levantó a su hermanito de las gradas y lo abrazó como si tuviera cinco años. Marcus dijo que era la primera vez que veía llorar a Tyrese.")),
 ('n09', 'x2_g', CTA(37)),
], {
 'x2_a': f"{FEAR} clinging to the back of a teenage boy on a dark porch at night" + NAMED,
 'x2_b': f"{TYRESE} on the phone on a snowy Detroit sidewalk at dusk, panicked, looking up and down the street" + MOD,
 'x2_c': f"{NAOMI} holding car keys at an open front door at dusk, {MARCUS} zipping up his coat beside her, {HOUSE}" + MOD,
 'x2_d': "a shepherd in long robes carrying a lost lamb on his shoulders across rocky hills back toward his neighbor's flock at sunset" + BIB,
 'x2_e': f"{JALEN} sitting alone high on old wooden bleachers in a dark empty gym, lit by one dusty window, hugging his knees" + MOD,
 'x2_f': f"{FEAR} hovering behind a small boy in an orange coat on gym bleachers, pulling back as two teenage boys sit down on either side of him, golden light" + NAMED,
 'x2_g': f"{TYRESE} kneeling on gym bleachers hugging {JALEN} tightly, dim gym light" + MOD,
}, {'x2_f': 'the shadow drifts backward up the bleachers as warm golden light grows around the boys, slow push in'})

ep('uw38', 3, [
 ('n01', 'x3_a', ("Previously, Jalen ran off scared. And Marcus and Devon wouldn't look away until he was found.",
                  "Précédemment, Jalen s'est enfui, effrayé. Et Marcus et Devon n'ont pas détourné les yeux jusqu'à ce qu'on le retrouve.",
                  "Anteriormente, Jalen huyó con miedo. Y Marcus y Devon no miraron para otro lado hasta que lo encontraron.")),
 ('n02', 'x3_b', ("That night Tyrese said something that stopped me. Miss Naomi, they're not really after me. I'm big. They're after Jalen. They always go after the little ones walking home alone.",
                  "Ce soir-là, Tyrese a dit quelque chose qui m'a arrêtée. Madame Naomi, ce n'est pas vraiment moi qu'ils veulent. Je suis grand. C'est Jalen qu'ils veulent. Ils s'en prennent toujours aux petits qui rentrent seuls.",
                  "Esa noche Tyrese dijo algo que me detuvo. Señora Naomi, en realidad no me buscan a mí. Yo soy grande. Buscan a Jalen. Siempre van tras los pequeños que caminan solos a casa.")),
 't0',
 ('n03', 'x3_c', ("Tonight in Cover to Cover we read Deuteronomy twenty-five to twenty-seven. God told Israel to remember what Amalek did. He didn't attack the strong at the front. He went for the ones at the back.",
                  "Ce soir dans Cover to Cover, nous lisons Deutéronome vingt-cinq à vingt-sept. Dieu a dit à Israël de se souvenir de ce qu'Amalek avait fait. Il n'a pas attaqué les forts à l'avant. Il s'en est pris à ceux de l'arrière.",
                  "Esta noche en Cover to Cover leemos Deuteronomio veinticinco al veintisiete. Dios le dijo a Israel que recordara lo que hizo Amalec. No atacó a los fuertes de adelante. Fue tras los de atrás.")),
 ('n04', 'x3_c', V('Deuteronomy 25:18')),
 ('n05', 'x3_d', ("So I called Daddy. He's seventy-nine. He called the old men from his barbershop. They called the church mothers. And by Tuesday at three o'clock, every porch on Jalen's street had somebody sitting on it.",
                  "Alors j'ai appelé Papa. Il a soixante-dix-neuf ans. Il a appelé les vieux de son salon de coiffure. Eux ont appelé les mères de l'église. Et mardi à quinze heures, chaque perron de la rue de Jalen avait quelqu'un assis dessus.",
                  "Así que llamé a Papá. Tiene setenta y nueve años. Llamó a los viejos de su barbería. Ellos llamaron a las madres de la iglesia. Y para el martes a las tres, cada porche de la calle de Jalen tenía a alguien sentado.")),
 ('n06', 'x3_e', ("Folding chairs. Thermoses. Bibles. Ms. King and Auntie Bisi walked the little ones home from the bus stop. Nobody walked at the back alone.",
                  "Des chaises pliantes. Des thermos. Des Bibles. Mme King et Tantie Bisi raccompagnaient les petits depuis l'arrêt de bus. Personne ne marchait seul à l'arrière.",
                  "Sillas plegables. Termos. Biblias. La maestra King y la Tía Bisi acompañaban a los pequeños desde la parada del autobús. Nadie caminaba solo atrás.")),
 ('n07', 'x3_f', ("In the unseen, the whole street changed. Every porch had a light on it. And Fear, which had been circling the little ones, couldn't find a single child walking alone.",
                  "Dans l'invisible, toute la rue a changé. Chaque perron avait une lumière. Et la Peur, qui tournait autour des petits, ne trouvait plus un seul enfant marchant seul.",
                  "En lo invisible, toda la calle cambió. Cada porche tenía una luz. Y el Miedo, que había estado rondando a los pequeños, no encontraba ni un solo niño caminando solo.")),
 ('n08', 'x3_f', CTA(38)),
], {
 'x3_a': f"{JALEN} walking home alone down a snowy Detroit sidewalk past boarded-up houses, a small figure in the gray afternoon" + MOD,
 'x3_b': f"{TYRESE} sitting on the edge of a couch at night speaking earnestly with his hands open, {HOUSE}" + MOD,
 'x3_c': "Amalekite raiders on camels riding down from the hills toward weary stragglers at the back of the long column of Israel in the desert, dust in the air" + BIB,
 'x3_d': f"{WALTER} sitting in a folding chair on the front porch of a Detroit house in winter with a thermos and a Bible on his knee, other elderly men on the neighboring porches" + MOD,
 'x3_e': f"{BISI} walking a group of young children in winter coats home from a school bus stop along a snowy Detroit sidewalk, holding their hands, warm afternoon light" + MOD,
 'x3_f': f"a Detroit street at dusk in the unseen realm, warm golden light glowing over every porch, {FEAR} circling at the far end of the street unable to come closer" + NAMED,
})

ep('uw39', 4, [
 ('n01', 'x4_a', ("Previously, the old men and church mothers took the porches. Nobody walked home alone.",
                  "Précédemment, les vieux et les mères de l'église ont occupé les perrons. Personne ne rentrait seul.",
                  "Anteriormente, los viejos y las madres de la iglesia tomaron los porches. Nadie caminaba solo a casa.")),
 ('n02', 'x4_b', ("Friday came. Tyrese didn't go. At nine o'clock a black car pulled up in front of his house. Then another one. Dre got out, leaned on the hood, and waited.",
                  "Vendredi est arrivé. Tyrese n'y est pas allé. À vingt et une heures, une voiture noire s'est arrêtée devant chez lui. Puis une autre. Dre est sorti, s'est appuyé sur le capot, et a attendu.",
                  "Llegó el viernes. Tyrese no fue. A las nueve de la noche un carro negro se paró frente a su casa. Luego otro. Dre se bajó, se recargó en el cofre y esperó.")),
 't0',
 ('n03', 'x4_c', ("Daddy stood up from his folding chair. Seventy-nine years old. He didn't yell. He just started praying out loud. Then the porch next door joined him. Then the next one. Then the whole street.",
                  "Papa s'est levé de sa chaise pliante. Soixante-dix-neuf ans. Il n'a pas crié. Il s'est juste mis à prier à voix haute. Puis le perron d'à côté s'est joint à lui. Puis le suivant. Puis toute la rue.",
                  "Papá se levantó de su silla plegable. Setenta y nueve años. No gritó. Solo empezó a orar en voz alta. Luego el porche de al lado se le unió. Luego el siguiente. Luego toda la calle.")),
 ('n04', 'x4_d', ("Tonight in Cover to Cover we read Deuteronomy twenty-eight and twenty-nine. Blessings and curses. And one promise I read out on that sidewalk with my voice shaking.",
                  "Ce soir dans Cover to Cover, nous lisons Deutéronome vingt-huit et vingt-neuf. Les bénédictions et les malédictions. Et une promesse que j'ai lue sur ce trottoir d'une voix tremblante.",
                  "Esta noche en Cover to Cover leemos Deuteronomio veintiocho y veintinueve. Bendiciones y maldiciones. Y una promesa que leí en esa banqueta con la voz temblando.")),
 ('n05', 'x4_d', V('Deuteronomy 28:7')),
 ('n06', 'x4_e', ("Marcus told me later what he saw. The angel stepped into the middle of the street in full armor. Helmet. Breastplate. Shield. And for the first time, he wasn't alone. There were others. One on every porch.",
                  "Marcus m'a raconté plus tard ce qu'il a vu. L'ange s'est avancé au milieu de la rue en armure complète. Casque. Cuirasse. Bouclier. Et pour la première fois, il n'était pas seul. Il y en avait d'autres. Un sur chaque perron.",
                  "Marcus me contó después lo que vio. El ángel se paró en medio de la calle con la armadura completa. Yelmo. Coraza. Escudo. Y por primera vez, no estaba solo. Había otros. Uno en cada porche.")),
 ('n07', 'x4_f', ("Fear came down that street one way. And it ran seven. Dre stood there a long time. Then he got back in his car. And the cars drove off. Slowly.",
                  "La Peur est descendue dans cette rue par un chemin. Et elle s'est enfuie par sept. Dre est resté là longtemps. Puis il est remonté dans sa voiture. Et les voitures sont parties. Lentement.",
                  "El Miedo bajó por esa calle por un camino. Y huyó por siete. Dre se quedó ahí mucho tiempo. Luego se subió a su carro. Y los carros se fueron. Despacio.")),
 ('n08', 'x4_g', ("Nobody cheered. Daddy just sat back down, poured some coffee and said, Same time tomorrow.",
                  "Personne n'a applaudi. Papa s'est juste rassis, s'est versé du café et a dit : Même heure demain.",
                  "Nadie aplaudió. Papá solo se volvió a sentar, se sirvió café y dijo: Mañana a la misma hora.")),
 ('n09', 'x4_g', CTA(39)),
], {
 'x4_a': "elderly Black men and women in winter coats sitting on folding chairs on the porches of a row of small Detroit houses at dusk, porch lights on, snow on the ground" + MOD,
 'x4_b': f"{DRE} leaning on the hood of a black car parked on a snowy Detroit street at night, arms folded, waiting, under a streetlight" + MOD,
 'x4_c': f"{WALTER} standing on a porch at night with one hand raised, praying out loud, neighbors on the other porches standing with him" + MOD,
 'x4_d': "Moses reading aloud from an unrolled ancient parchment scroll wound on two wooden rods, the vast assembly of Israel listening in the valley between two mountains, one green and one barren" + BIB,
 'x4_e': f"{ARMOR} standing in the middle of a snowy Detroit street at night, more armored angels with shields standing on the porches behind him, light blazing" + UNSEEN,
 'x4_f': "a swarm of shadowy robed figures scattering and fleeing in seven directions down dark snowy streets away from a blaze of golden light" + UNSEEN,
 'x4_g': f"{WALTER} sitting back down in a folding chair on a porch at night, calm, pouring coffee from a thermos" + MOD,
}, {'x4_e': 'the armored angel raises his shield and sword, the angels on the porches lift their shields in unison, light flares, slow push in',
    'x4_f': 'the shadow figures scatter and flee in every direction as the golden light surges outward, dramatic motion'})

ep('uw40', 5, [
 ('n01', 'x5_a', ("Previously, the whole street prayed. And the cars drove away.",
                  "Précédemment, toute la rue a prié. Et les voitures sont parties.",
                  "Anteriormente, toda la calle oró. Y los carros se fueron.")),
 ('n02', 'x5_b', ("Sunday afternoon, Dre texted Tyrese one line. You think old people on porches can protect you forever? Tyrese showed it to me. His hands were steady this time.",
                  "Dimanche après-midi, Dre a envoyé une seule phrase à Tyrese. Tu crois que des vieux sur des perrons vont te protéger pour toujours ? Tyrese me l'a montrée. Cette fois, ses mains ne tremblaient pas.",
                  "El domingo en la tarde, Dre le mandó a Tyrese una sola línea. ¿Crees que unos viejos en los porches te van a proteger para siempre? Tyrese me la enseñó. Esta vez sus manos estaban firmes.")),
 't0',
 ('n03', 'x5_c', ("He said, Miss Naomi, Dre's not a monster. He's my cousin. He used to take me to the barbershop. Somebody got to him first. Nobody sat on a porch for him.",
                  "Il a dit : Madame Naomi, Dre n'est pas un monstre. C'est mon cousin. Il m'emmenait chez le coiffeur. Quelqu'un l'a eu avant. Personne ne s'est assis sur un perron pour lui.",
                  "Dijo: Señora Naomi, Dre no es un monstruo. Es mi primo. Me llevaba a la barbería. Alguien lo alcanzó primero. Nadie se sentó en un porche por él.")),
 ('n04', 'x5_d', ("Tonight in Cover to Cover we read Deuteronomy thirty to thirty-two. At the end of his life, Moses put two roads in front of Israel. And he told them which one to take.",
                  "Ce soir dans Cover to Cover, nous lisons Deutéronome trente à trente-deux. À la fin de sa vie, Moïse a mis deux chemins devant Israël. Et il leur a dit lequel prendre.",
                  "Esta noche en Cover to Cover leemos Deuteronomio treinta al treinta y dos. Al final de su vida, Moisés puso dos caminos delante de Israel. Y les dijo cuál tomar.")),
 ('n05', 'x5_d', V('Deuteronomy 30:19')),
 ('n06', 'x5_e', ("Tyrese typed for a long time. Then he deleted it all and wrote, I'm not coming. I choose life. And I'm praying for you, cuz. Then he asked Marcus, How do I pray? Marcus said, Just like you're talking to me.",
                  "Tyrese a tapé longtemps. Puis il a tout effacé et a écrit : Je ne viens pas. Je choisis la vie. Et je prie pour toi, cousin. Puis il a demandé à Marcus : Comment on prie ? Marcus a dit : Comme si tu me parlais.",
                  "Tyrese escribió mucho tiempo. Luego lo borró todo y escribió: No voy a ir. Escojo la vida. Y estoy orando por ti, primo. Luego le preguntó a Marcus: ¿Cómo se ora? Marcus dijo: Como si me estuvieras hablando a mí.")),
 ('n07', 'x5_f', ("In the unseen, the moment he pressed send, Fear let go of his neck. It fell off his back onto my kitchen floor and crawled out under the door.",
                  "Dans l'invisible, au moment où il a appuyé sur envoyer, la Peur a lâché son cou. Elle est tombée de son dos sur le sol de ma cuisine et a rampé sous la porte.",
                  "En lo invisible, en el momento en que presionó enviar, el Miedo le soltó el cuello. Se cayó de su espalda al piso de mi cocina y se arrastró por debajo de la puerta.")),
 ('n08', 'x5_g', ("And Marcus saw something else. Across town, the shadow of great wings fell across one dark apartment window. Dre's window.",
                  "Et Marcus a vu autre chose. À l'autre bout de la ville, l'ombre de grandes ailes est tombée sur une fenêtre d'appartement sombre. La fenêtre de Dre.",
                  "Y Marcus vio algo más. Al otro lado de la ciudad, la sombra de unas grandes alas cayó sobre una ventana oscura de un departamento. La ventana de Dre.")),
 ('n09', 'x5_g', CTA(40)),
], {
 'x5_a': "elderly Black men and women praying with raised hands on the porches of a snowy Detroit street at night, porch lights glowing" + MOD,
 'x5_b': f"{TYRESE} at a kitchen table showing his phone screen to {NAOMI}, his face calm and steady, afternoon light, {HOUSE}" + MOD,
 'x5_c': f"{TYRESE} looking out a kitchen window at a gray winter afternoon, thoughtful and sad, {HOUSE}" + MOD,
 'x5_d': "an aged Moses standing where a road divides in the wilderness, the people of Israel behind him, one road leading down to green valleys and the other into barren desert" + BIB,
 'x5_e': f"{TYRESE} with his eyes closed and head bowed at a kitchen table, {MARCUS} beside him with a hand on his shoulder, {HOUSE}" + MOD,
 'x5_f': f"{FEAR} falling off the back of a teenage boy and crawling away across a kitchen floor toward the gap under the door" + NAMED,
 'x5_g': "the outside of a run-down brick apartment building in Detroit at night seen from the street, one lit window high up with the small silhouette of a lone young man inside, the enormous faint shadow of spread angel wings cast across the brick wall around that window" + UNSEEN,
}, {'x5_f': 'the shadow slides off the boy and crawls away fast across the floor, smoke trailing, the boy straightens up'})

ep('uw41', 6, [
 ('n01', 'x6_a', ("Previously, Tyrese told Dre no. And he prayed for the cousin who threatened him.",
                  "Précédemment, Tyrese a dit non à Dre. Et il a prié pour le cousin qui l'avait menacé.",
                  "Anteriormente, Tyrese le dijo que no a Dre. Y oró por el primo que lo amenazó.")),
 ('n02', 'x6_b', ("Monday morning I finally met Tyrese's mother. Lorna. She works nights as a nurse aide. Double shifts. She came to my door still in her scrubs and couldn't get a word out.",
                  "Lundi matin, j'ai enfin rencontré la mère de Tyrese. Lorna. Elle travaille de nuit comme aide-soignante. Doubles gardes. Elle est venue à ma porte encore en blouse et n'arrivait pas à dire un mot.",
                  "El lunes en la mañana por fin conocí a la mamá de Tyrese. Lorna. Trabaja de noche como auxiliar de enfermería. Turnos dobles. Llegó a mi puerta todavía con su uniforme y no le salían las palabras.")),
 't0',
 ('n03', 'x6_c', ("She said, I didn't know. I'm never home. I've been holding this family up by myself for six years, and I didn't know my boys were in danger. Then she just fell into my arms.",
                  "Elle a dit : Je ne savais pas. Je ne suis jamais à la maison. Je porte cette famille toute seule depuis six ans, et je ne savais pas que mes garçons étaient en danger. Puis elle est tombée dans mes bras.",
                  "Dijo: No sabía. Nunca estoy en casa. Llevo seis años sosteniendo a esta familia yo sola, y no sabía que mis muchachos estaban en peligro. Y luego se dejó caer en mis brazos.")),
 ('n04', 'x6_d', ("Tonight in Cover to Cover we read the end of Deuteronomy. Moses' last blessing over Israel. And the last thing he wanted them to know about God.",
                  "Ce soir dans Cover to Cover, nous lisons la fin du Deutéronome. La dernière bénédiction de Moïse sur Israël. Et la dernière chose qu'il voulait qu'ils sachent sur Dieu.",
                  "Esta noche en Cover to Cover leemos el final de Deuteronomio. La última bendición de Moisés sobre Israel. Y lo último que quería que supieran de Dios.")),
 ('n05', 'x6_d', V('Deuteronomy 33:27')),
 ('n06', 'x6_e', ("I told her, Lorna, you were never holding them up by yourself. Underneath you the whole time were arms you couldn't see. Daddy and Mama Pearl invited her to Sunday dinner. Every Sunday.",
                  "Je lui ai dit : Lorna, tu ne les as jamais portés toute seule. Sous toi, tout ce temps, il y avait des bras que tu ne voyais pas. Papa et Maman Pearl l'ont invitée au dîner du dimanche. Chaque dimanche.",
                  "Le dije: Lorna, nunca los sostuviste tú sola. Debajo de ti, todo el tiempo, había unos brazos que no podías ver. Papá y Mamá Pearl la invitaron a la cena del domingo. Todos los domingos.")),
 ('n07', 'x6_f', ("In the unseen, Marcus said there was a great light under Lorna's little house. Like two hands. Holding the whole thing up from below.",
                  "Dans l'invisible, Marcus a dit qu'il y avait une grande lumière sous la petite maison de Lorna. Comme deux mains. Qui soutenaient tout par en dessous.",
                  "En lo invisible, Marcus dijo que había una gran luz debajo de la casita de Lorna. Como dos manos. Sosteniéndola toda desde abajo.")),
 ('n08', 'x6_g', ("Tonight's reading also opens Joshua. Moses is gone, and God tells Joshua, Be strong and of a good courage. Lorna wrote that on a sticky note and put it on her locker at work.",
                  "La lecture de ce soir ouvre aussi Josué. Moïse n'est plus là, et Dieu dit à Josué : Fortifie-toi et sois ferme. Lorna l'a écrit sur un papillon adhésif et l'a collé sur son casier au travail.",
                  "La lectura de esta noche también abre Josué. Moisés ya no está, y Dios le dice a Josué: Esfuérzate y sé valiente. Lorna lo escribió en una nota adhesiva y la pegó en su casillero del trabajo.")),
 ('n09', 'x6_g', CTA(41)),
], {
 'x6_a': f"{TYRESE} alone at a kitchen table at night pressing send on his phone, exhaling with relief, {HOUSE}" + MOD,
 'x6_b': f"{LORNA} standing on a Detroit porch in the early morning in her scrubs, exhausted, at an open front door" + MOD,
 'x6_c': f"{LORNA} weeping in the arms of {NAOMI} in a small kitchen in morning light" + MOD,
 'x6_d': "an aged Moses with long white hair standing on a high hill seen from the side, both arms raised in blessing inside long wide sleeves that cover his arms and wrists completely, the tents of the tribes of Israel spread out below in golden evening light" + BIB,
 'x6_e': f"{WALTER} at the head of a crowded Sunday dinner table, {LORNA} seated beside him smiling for the first time, {GHOUSE}" + MOD,
 'x6_f': "a small Detroit house at night in the unseen realm, held up from beneath by two enormous glowing hands of light rising out of the ground" + UNSEEN,
 'x6_g': "Joshua in bronze armor standing alone at the edge of the Jordan river at dawn, looking across toward the promised land" + BIB,
}, {'x6_f': 'the great hands of light glow brighter and lift gently, light rising through the snow around the house, slow push in'})

ep('uw42', 7, [
 ('n01', 'x7_a', ("Previously, Tyrese's mother found out she had never been holding her family up alone.",
                  "Précédemment, la mère de Tyrese a découvert qu'elle n'avait jamais porté sa famille seule.",
                  "Anteriormente, la mamá de Tyrese descubrió que nunca había sostenido a su familia sola.")),
 ('n02', 'x7_b', ("Saturday morning Marcus came downstairs and said, Mom, I'm going to ask him. I didn't have to ask who.",
                  "Samedi matin, Marcus est descendu et a dit : Maman, je vais lui demander. Je n'ai pas eu besoin de demander qui.",
                  "El sábado en la mañana Marcus bajó y dijo: Mamá, le voy a preguntar. No tuve que preguntar a quién.")),
 't0',
 ('n03', 'x7_c', ("He went out into our backyard in the snow. And the angel stood across from him with his sword drawn. Marcus had seen him for two years. He had never once spoken to him.",
                  "Il est sorti dans notre jardin, dans la neige. Et l'ange se tenait en face de lui, l'épée tirée. Marcus le voyait depuis deux ans. Il ne lui avait jamais parlé.",
                  "Salió a nuestro patio en la nieve. Y el ángel estaba frente a él con la espada desenvainada. Marcus lo había visto por dos años. Nunca le había hablado.")),
 ('n04', 'x7_d', ("Tonight in Cover to Cover we read Joshua two to six. Rahab's scarlet cord. The walls of Jericho. And right before the walls, Joshua met someone standing in his way with a sword.",
                  "Ce soir dans Cover to Cover, nous lisons Josué deux à six. Le cordon écarlate de Rahab. Les murailles de Jéricho. Et juste avant les murailles, Josué a rencontré quelqu'un debout sur son chemin, une épée à la main.",
                  "Esta noche en Cover to Cover leemos Josué dos al seis. El cordón de grana de Rahab. Los muros de Jericó. Y justo antes de los muros, Josué se encontró con alguien parado en su camino con una espada.")),
 ('n05', 'x7_d', V('Joshua 5:13-14')),
 ('n06', 'x7_e', ("Marcus asked the same question Joshua asked. Are you for us? He didn't hear a voice. He said the angel just turned, and looked behind him. And there was an army. Further than he could see. All of them facing the same way. Toward the King.",
                  "Marcus a posé la même question que Josué. Es-tu pour nous ? Il n'a pas entendu de voix. Il a dit que l'ange s'est simplement retourné et a regardé derrière lui. Et il y avait une armée. Plus loin qu'il ne pouvait voir. Tous tournés dans la même direction. Vers le Roi.",
                  "Marcus hizo la misma pregunta que hizo Josué. ¿Eres de los nuestros? No oyó ninguna voz. Dijo que el ángel solo se volteó y miró detrás de él. Y había un ejército. Más lejos de lo que podía ver. Todos mirando hacia el mismo lado. Hacia el Rey.")),
 ('n07', 'x7_f', ("Marcus said, Mom, I've been thinking this was about us. Our family's angel. But he isn't ours. We're His. And this war doesn't depend on how strong we are.",
                  "Marcus a dit : Maman, je croyais que tout ça, c'était à propos de nous. L'ange de notre famille. Mais il n'est pas à nous. C'est nous qui sommes à Lui. Et cette guerre ne dépend pas de notre force.",
                  "Marcus dijo: Mamá, yo pensaba que esto se trataba de nosotros. El ángel de nuestra familia. Pero él no es nuestro. Nosotros somos de Él. Y esta guerra no depende de qué tan fuertes seamos.")),
 ('n08', 'x7_g', ("Sunday, Tyrese, Jalen and Lorna sat in the back row at Mama Pearl's church. And Dre's black car was parked across the street. Engine off. He didn't come in. But he didn't leave either.",
                  "Dimanche, Tyrese, Jalen et Lorna étaient assis au dernier rang de l'église de Maman Pearl. Et la voiture noire de Dre était garée de l'autre côté de la rue. Moteur éteint. Il n'est pas entré. Mais il n'est pas parti non plus.",
                  "El domingo, Tyrese, Jalen y Lorna se sentaron en la última fila de la iglesia de Mamá Pearl. Y el carro negro de Dre estaba estacionado al otro lado de la calle. Con el motor apagado. No entró. Pero tampoco se fue.")),
 ('n09', 'x7_g', CTA(42)),
], {
 'x7_a': f"{LORNA} smiling at a crowded Sunday dinner table, family around her, warm lamplight, {GHOUSE}" + MOD,
 'x7_b': f"{MARCUS} coming down the stairs of a small house in the morning in his hoodie, determined, {HOUSE}" + MOD,
 'x7_c': f"{MARCUS} standing in a snowy backyard facing {ARMOR} who holds his sword of light drawn, both completely still, early morning light" + UNSEEN,
 'x7_d': "Joshua in bronze armor outside the great walls of ancient Jericho, facing a mighty man in shining armor holding a drawn sword, dramatic sky" + BIB,
 'x7_e': f"{ARMOR} turned to the side in a snowy backyard, behind him a vast army of armored angels in ranks of light stretching to the horizon, all facing a great light" + UNSEEN,
 'x7_f': f"{MARCUS} sitting on the back steps of a house in the snow talking with {NAOMI}, his face peaceful, morning light" + MOD,
 'x7_g': f"a black car parked across the street from a small brick church in Detroit on a winter afternoon, {DRE} visible behind the windshield, engine off" + MOD,
}, {'x7_c': 'snow falls slowly between them, the sword of light glows and hums, wings shift slightly, slow push in',
    'x7_e': 'the angel turns his head, the endless ranks of armored angels shimmer with light, camera slowly rises to reveal the army'})

DEF_MOT = ('the figures move slowly and menacingly, smoke curls and drifts, shafts of light sweep across, camera slowly pushes in',
           'people move naturally, breathe and blink, hair and clothes stir, light flickers, camera slowly dollies in')
BIB_MOT = 'robes and dust move in the wind, people move naturally, camera slowly pans across the scene'
for k, d in E.items():
    for s, p in d['shots'].items():
        d['motion'].setdefault(s, BIB_MOT if 'ancient Israel' in p else DEF_MOT[0] if 'unseen spiritual realm' in p else DEF_MOT[1])

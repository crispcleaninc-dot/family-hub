"""The Unseen War, Season 5: The Hallways. Cover to Cover Days 57-63 (Jan 17 - Jan 23): Numbers 33 - Deuteronomy 13.
Marcus's high school. His quiet friend Devon is being pushed into ISOLATION. Same characters and look as Seasons 1-4."""
import sys
sys.path.insert(0, '/home/claude/war')
from kv import v as K
from war_eps import NAOMI, MARCUS, ANGEL, MOD, UNSEEN, BIB, BISI, FUNNY
from war_eps3 import GRACE, NAMED, SP
from war_eps4 import WALTER, PEARL, GHOUSE

DEVON = "a quiet skinny Black teenage boy about sixteen with short twists in his hair and glasses, wearing an oversized navy hoodie with the hood up"
TYRESE = "a tall heavyset Black teenage boy about seventeen in a red varsity jacket with a smirk"
MSK = "a Black woman in her forties with locs tied up, wearing a cardigan and a lanyard, a high school teacher"
SCHOOL = "in a worn Detroit public high school with green lockers, fluorescent lights and scuffed tile floors"
LONE = SP('ISOLATION')

E = {}; TR = {}; VREF = {}
T = {29: ('Pricks in Your Eyes', 'Des épines dans vos yeux', 'Aguijones en vuestros ojos'),
     30: ('A City of Refuge', 'Une ville de refuge', 'Una ciudad de refugio'),
     31: ('Long Enough', 'Assez longtemps', 'Bastante tiempo'),
     32: ('He Shall Fight for You', 'Il combattra pour vous', 'Él peleará por vosotros'),
     33: ('Teach Them Diligently', 'Enseigne-les', 'Las repetirás'),
     34: ('Not by Bread Only', 'Pas de pain seulement', 'No solo de pan'),
     35: ('Write Them on Thy Gates', 'Écris-les sur tes portes', 'Escríbelas en tus portadas')}
def CTA(n):
    nt = T.get(n + 1)
    if nt: return (f"Tomorrow, on The Unseen War: {nt[0]}. Comment Received if this spoke to you. And read along with us every day, free, on Community Covenant.",
                   f"Demain, dans La guerre invisible : {nt[1]}. Commente Reçu si ce message t'a parlé. Et lis avec nous chaque jour, gratuitement, sur Community Covenant.",
                   f"Mañana, en La guerra invisible: {nt[2]}. Comenta Recibido si esto te habló. Y lee con nosotros cada día, gratis, en Community Covenant.")
    return ("The Unseen War returns with Season six. Comment Received if you're praying for a young person in your life. And keep reading with us every day, free, on Community Covenant.",
            "La guerre invisible revient avec la saison six. Commente Reçu si tu pries pour un jeune dans ta vie. Et continue de lire avec nous chaque jour, gratuitement, sur Community Covenant.",
            "La guerra invisible vuelve con la temporada seis. Comenta Recibido si oras por un joven en tu vida. Y sigue leyendo con nosotros cada día, gratis, en Community Covenant.")
def V(ref): return ('V', ref)
def ep(key, n, L, shots):
    en = []; tr = {}; num = int(key[2:])
    for r in L:
        if r == 't0': en.append(('t0',)); continue
        lid, shot, x = r
        if isinstance(x, tuple) and x[0] == 'V':
            en.append((lid, shot, K(x[1]))); VREF[(key, lid)] = x[1]
        else:
            en.append((lid, shot, x[0])); tr[lid] = (x[1], x[2])
    E[key] = dict(n=n, title=(T[num][0].upper(), f'THE UNSEEN WAR · SEASON 5 · EPISODE {n}'), L=en, shots=shots, motion={}, fr_es_title=(T[num][1], T[num][2]))
    TR[key] = tr

ep('uw29', 1, [
 ('n01', 'w1_a', ("Marcus said, Mom, they're at my school too. And there's a lot more of them there. So Monday morning, I drove him in myself. And I prayed in the parking lot.",
                  "Marcus a dit : Maman, ils sont aussi dans mon lycée. Et là-bas, il y en a beaucoup plus. Alors lundi matin, je l'ai conduit moi-même. Et j'ai prié sur le parking.",
                  "Marcus dijo: Mamá, también están en mi escuela. Y allí hay muchos más. Así que el lunes en la mañana lo llevé yo misma. Y oré en el estacionamiento.")),
 ('n02', 'w1_b', ("He was right. In the unseen, the hallways were crowded. Names on every robe. Mockery. Rage. Shame. And one that walked very close behind the quiet kids. Isolation.",
                  "Il avait raison. Dans l'invisible, les couloirs étaient bondés. Des noms sur chaque robe. Moquerie. Rage. Honte. Et un qui marchait tout près derrière les élèves silencieux. Isolement.",
                  "Tenía razón. En lo invisible, los pasillos estaban llenos. Nombres en cada túnica. Burla. Ira. Vergüenza. Y uno que caminaba muy cerca detrás de los chicos callados. Aislamiento.")),
 't0',
 ('n03', 'w1_c', ("Marcus told me about his friend Devon. They used to play ball every day after school. Since Thanksgiving, Devon eats lunch alone in the stairwell. Hood up. Earbuds in. Doesn't answer texts.",
                  "Marcus m'a parlé de son ami Devon. Ils jouaient au ballon tous les jours après les cours. Depuis Thanksgiving, Devon mange seul dans la cage d'escalier. Capuche sur la tête. Écouteurs dans les oreilles. Il ne répond plus aux messages.",
                  "Marcus me habló de su amigo Devon. Jugaban básquet todos los días después de clases. Desde Acción de Gracias, Devon come solo en la escalera. Con la capucha puesta. Audífonos puestos. No contesta los mensajes.")),
 ('n04', 'w1_d', ("And Marcus said something that broke my heart. Mom, I see it standing over him. And I've been letting it stay, because I didn't know what to say.",
                  "Et Marcus a dit quelque chose qui m'a brisé le cœur. Maman, je le vois debout au-dessus de lui. Et je le laisse rester, parce que je ne savais pas quoi dire.",
                  "Y Marcus dijo algo que me partió el corazón. Mamá, lo veo parado encima de él. Y lo he dejado quedarse, porque no sabía qué decir.")),
 ('n05', 'w1_e', ("Tonight in Cover to Cover we read Numbers thirty-three and thirty-four. Forty-two camps in the wilderness. And then one warning before the promised land. Don't let them stay.",
                  "Ce soir dans Cover to Cover, nous lisons Nombres trente-trois et trente-quatre. Quarante-deux campements dans le désert. Et puis un avertissement avant le pays promis. Ne les laisse pas rester.",
                  "Esta noche en Cover to Cover leemos Números treinta y tres y treinta y cuatro. Cuarenta y dos campamentos en el desierto. Y luego una advertencia antes de la tierra prometida. No dejes que se queden.")),
 ('n06', 'w1_e', V('Numbers 33:55')),
 ('n07', 'w1_f', ("I told Marcus, You don't have to know what to say. You just have to sit down. Tomorrow, take your lunch to the stairwell.",
                  "J'ai dit à Marcus : Tu n'as pas besoin de savoir quoi dire. Tu dois juste t'asseoir. Demain, prends ton déjeuner dans la cage d'escalier.",
                  "Le dije a Marcus: No tienes que saber qué decir. Solo tienes que sentarte. Mañana, lleva tu almuerzo a la escalera.")),
 ('n08', 'w1_g', CTA(29)),
], {
 'w1_a': f"{NAOMI} sitting in her parked car outside a large old brick Detroit high school on a snowy morning, eyes closed, praying, students walking past" + MOD,
 'w1_b': f"a crowded high school hallway with green lockers seen in the unseen realm, tall robed shadow figures moving among the students, {LONE} walking close behind a hooded boy" + NAMED,
 'w1_c': f"{DEVON} sitting alone on a concrete stairwell step with his hood up and earbuds in, eating from a paper bag, {SCHOOL}" + MOD,
 'w1_d': f"{MARCUS} sitting on the edge of his bed at night looking at his phone with worry, {NAOMI} sitting beside him with her hand on his back" + MOD,
 'w1_e': "the tribes of Israel camped on the plains of Moab across the Jordan river from the promised land at sunset, Moses on a rise speaking to the leaders" + BIB,
 'w1_f': f"{NAOMI} talking earnestly with {MARCUS} at a kitchen table in the morning, packing a lunch bag" + MOD,
 'w1_g': f"{LONE} standing over a hooded boy sitting alone on a school stairwell, its hand resting on his shoulder" + NAMED,
})

ep('uw30', 2, [
 ('n01', 'w2_a', ("Previously, Marcus saw Isolation standing over his friend Devon. And he'd been letting it stay.",
                  "Précédemment, Marcus a vu l'Isolement debout au-dessus de son ami Devon. Et il le laissait rester.",
                  "Anteriormente, Marcus vio al Aislamiento parado encima de su amigo Devon. Y lo había dejado quedarse.")),
 ('n02', 'w2_b', ("Tuesday, Marcus walked into the stairwell with two bags of chips and sat down one step above Devon. He didn't say a word. Devon didn't either. For twenty minutes.",
                  "Mardi, Marcus est entré dans la cage d'escalier avec deux paquets de chips et s'est assis une marche au-dessus de Devon. Il n'a rien dit. Devon non plus. Pendant vingt minutes.",
                  "El martes, Marcus entró a la escalera con dos bolsas de papitas y se sentó un escalón arriba de Devon. No dijo ni una palabra. Devon tampoco. Durante veinte minutos.")),
 't0',
 ('n03', 'w2_c', ("On Wednesday, Devon took one earbud out. On Thursday, he said, You don't have to sit here, man. Marcus said, I know.",
                  "Mercredi, Devon a retiré un écouteur. Jeudi, il a dit : T'es pas obligé de rester là, mec. Marcus a dit : Je sais.",
                  "El miércoles, Devon se quitó un audífono. El jueves dijo: No tienes que sentarte aquí, hermano. Marcus dijo: Ya sé.")),
 ('n04', 'w2_d', ("Tonight in Cover to Cover we read Numbers thirty-five and thirty-six. God told Israel to set apart cities of refuge. Places where a person running from something could be safe.",
                  "Ce soir dans Cover to Cover, nous lisons Nombres trente-cinq et trente-six. Dieu a dit à Israël de mettre à part des villes de refuge. Des lieux où quelqu'un qui fuit quelque chose pouvait être en sécurité.",
                  "Esta noche en Cover to Cover leemos Números treinta y cinco y treinta y seis. Dios le dijo a Israel que apartara ciudades de refugio. Lugares donde alguien que huía de algo podía estar a salvo.")),
 ('n05', 'w2_d', V('Numbers 35:15')),
 ('n06', 'w2_e', ("Marcus asked Ms. King, the art teacher, if they could eat lunch in her room. She said yes. She said, Baby, I've been praying for somebody to ask me that.",
                  "Marcus a demandé à Mme King, la professeure d'arts plastiques, s'ils pouvaient déjeuner dans sa salle. Elle a dit oui. Elle a dit : Mon grand, je priais pour que quelqu'un me demande ça.",
                  "Marcus le preguntó a la maestra King, la de arte, si podían almorzar en su salón. Dijo que sí. Dijo: Mi niño, he estado orando para que alguien me pidiera eso.")),
 ('n07', 'w2_f', ("In the unseen, Isolation followed them to the door of the art room. And stopped. Like it had hit a wall it couldn't see.",
                  "Dans l'invisible, l'Isolement les a suivis jusqu'à la porte de la salle d'arts plastiques. Et s'est arrêté. Comme s'il avait heurté un mur invisible.",
                  "En lo invisible, el Aislamiento los siguió hasta la puerta del salón de arte. Y se detuvo. Como si hubiera chocado con una pared que no podía ver.")),
 ('n08', 'w2_f', CTA(30)),
], {
 'w2_a': f"{LONE} standing over a hooded boy on a school stairwell" + NAMED,
 'w2_b': f"{MARCUS} sitting one step above {DEVON} on a concrete school stairwell, both silent, two bags of chips, {SCHOOL}" + MOD,
 'w2_c': f"{DEVON} with one earbud out, glancing up at {MARCUS} on a school stairwell, the hint of a guarded half smile" + MOD,
 'w2_d': "a walled ancient city of refuge on a hill with its gates open, a tired man running up the road toward it while elders wait at the gate" + BIB,
 'w2_e': f"{MSK} smiling warmly in the doorway of a bright high school art classroom full of paintings, {MARCUS} and {DEVON} standing in the hall" + MOD,
 'w2_f': f"{LONE} stopped at the doorway of a bright classroom as warm golden light shines from inside, unable to enter" + NAMED,
})

ep('uw31', 3, [
 ('n01', 'w3_a', ("Previously, Marcus sat with Devon in silence. And Ms. King opened her art room as a refuge.",
                  "Précédemment, Marcus s'est assis en silence avec Devon. Et Mme King a ouvert sa salle d'arts plastiques comme un refuge.",
                  "Anteriormente, Marcus se sentó en silencio con Devon. Y la maestra King abrió su salón de arte como refugio.")),
 ('n02', 'w3_b', ("By Friday there were six kids eating lunch in that art room. Every one of them had been eating alone somewhere.",
                  "Vendredi, il y avait six élèves qui déjeunaient dans cette salle. Chacun d'eux mangeait seul quelque part avant.",
                  "Para el viernes había seis chicos almorzando en ese salón de arte. Cada uno de ellos comía solo en algún lado.")),
 't0',
 ('n03', 'w3_c', ("Ms. King asked Marcus to say grace. He froze. He'd never prayed out loud in front of anybody but me. In the unseen, Mockery leaned in the doorway, laughing already.",
                  "Mme King a demandé à Marcus de bénir le repas. Il s'est figé. Il n'avait jamais prié à voix haute devant personne d'autre que moi. Dans l'invisible, la Moquerie s'appuyait dans l'encadrement de la porte, riant déjà.",
                  "La maestra King le pidió a Marcus que bendijera la comida. Se congeló. Nunca había orado en voz alta delante de nadie más que de mí. En lo invisible, la Burla estaba recargada en la puerta, ya riéndose.")),
 ('n04', 'w3_d', ("Tonight in Cover to Cover we begin Deuteronomy. And the first thing Moses remembers is God saying, You've been sitting here too long.",
                  "Ce soir dans Cover to Cover, nous commençons le Deutéronome. Et la première chose dont Moïse se souvient, c'est Dieu qui dit : Vous êtes restés ici trop longtemps.",
                  "Esta noche en Cover to Cover empezamos Deuteronomio. Y lo primero que Moisés recuerda es a Dios diciendo: Ya llevan demasiado tiempo aquí.")),
 ('n05', 'w3_d', V('Deuteronomy 1:6')),
 ('n06', 'w3_e', ("Marcus said later he heard my voice in his head. You don't have to know what to say. So he bowed his head and said, God, thank You that nobody in here has to eat alone anymore. That's it. Thank You.",
                  "Marcus a dit plus tard qu'il avait entendu ma voix dans sa tête. Tu n'as pas besoin de savoir quoi dire. Alors il a baissé la tête et a dit : Dieu, merci que personne ici n'ait plus à manger seul. Voilà. Merci.",
                  "Marcus dijo después que oyó mi voz en su cabeza. No tienes que saber qué decir. Así que inclinó la cabeza y dijo: Dios, gracias porque aquí ya nadie tiene que comer solo. Eso es todo. Gracias.")),
 ('n07', 'w3_f', ("Devon said, Thank You. Out loud. The first thing he'd said to God in a long time. And in the doorway, Mockery stopped laughing.",
                  "Devon a dit : Merci. À voix haute. La première chose qu'il disait à Dieu depuis longtemps. Et dans l'encadrement de la porte, la Moquerie a cessé de rire.",
                  "Devon dijo: Gracias. En voz alta. Lo primero que le decía a Dios en mucho tiempo. Y en la puerta, la Burla dejó de reírse.")),
 ('n08', 'w3_f', CTA(31)),
], {
 'w3_a': f"{MSK} at a high school art classroom table with {MARCUS} and {DEVON} eating lunch among easels and paintings" + MOD,
 'w3_b': f"six diverse teenagers eating lunch around a paint-stained table in a bright high school art classroom, {MARCUS} and {DEVON} among them" + MOD,
 'w3_c': f"{SP('MOCKERY')} leaning in the doorway of a bright art classroom with a cruel grin, teenagers at a table inside" + NAMED,
 'w3_d': "an aged Moses standing on a rock addressing the vast congregation of Israel on the plains of Moab, arms outstretched" + BIB,
 'w3_e': f"{MARCUS} with his head bowed and eyes closed, praying over lunch at a paint-stained art room table, the other teens with heads bowed" + MOD,
 'w3_f': f"{DEVON} looking up with his hood down for the first time, a small honest smile, in a bright art classroom" + MOD,
})

ep('uw32', 4, [
 ('n01', 'w4_a', ("Previously, Marcus prayed out loud for the first time at school. And Devon said thank You to God.",
                  "Précédemment, Marcus a prié à voix haute pour la première fois au lycée. Et Devon a dit merci à Dieu.",
                  "Anteriormente, Marcus oró en voz alta por primera vez en la escuela. Y Devon le dio las gracias a Dios.")),
 ('n02', 'w4_b', ("But Tyrese noticed. He'd been the one taking Devon's lunch money since October. Now Devon had a crew. On Monday, Tyrese told Marcus, After school. Back lot. Just you.",
                  "Mais Tyrese l'a remarqué. C'était lui qui prenait l'argent du déjeuner de Devon depuis octobre. Maintenant Devon avait une bande. Lundi, Tyrese a dit à Marcus : Après les cours. Parking de derrière. Toi seul.",
                  "Pero Tyrese se dio cuenta. Él era el que le quitaba a Devon el dinero del almuerzo desde octubre. Ahora Devon tenía un grupo. El lunes, Tyrese le dijo a Marcus: Después de clases. Estacionamiento de atrás. Tú solo.")),
 't0',
 ('n03', 'w4_c', ("In the unseen, Rage walked behind Tyrese all day. And it whispered to Marcus too. Hit him first. Show him. You're bigger than you think.",
                  "Dans l'invisible, la Rage a marché derrière Tyrese toute la journée. Et elle chuchotait aussi à Marcus. Frappe le premier. Montre-lui. Tu es plus fort que tu ne crois.",
                  "En lo invisible, la Ira caminó detrás de Tyrese todo el día. Y también le susurraba a Marcus. Pégale primero. Demuéstrale. Eres más grande de lo que crees.")),
 ('n04', 'w4_d', ("Tonight in Cover to Cover we read Deuteronomy three and four. Giant kings. Iron beds. And Moses told Joshua the same thing he's telling you.",
                  "Ce soir dans Cover to Cover, nous lisons Deutéronome trois et quatre. Des rois géants. Des lits de fer. Et Moïse a dit à Josué la même chose qu'il te dit à toi.",
                  "Esta noche en Cover to Cover leemos Deuteronomio tres y cuatro. Reyes gigantes. Camas de hierro. Y Moisés le dijo a Josué lo mismo que te dice a ti.")),
 ('n05', 'w4_d', V('Deuteronomy 3:22')),
 ('n06', 'w4_e', ("Marcus texted me at lunch. I went straight to the school. Not to fight. To the principal's office. And then to the back lot with Grace's number on speed dial and a Bible in my coat.",
                  "Marcus m'a envoyé un message à midi. Je suis allée directement au lycée. Pas pour me battre. Au bureau du proviseur. Puis au parking de derrière, avec le numéro de Grace prêt et une Bible dans mon manteau.",
                  "Marcus me escribió a la hora del almuerzo. Fui directo a la escuela. No a pelear. A la oficina del director. Y luego al estacionamiento de atrás, con el número de Grace listo y una Biblia en mi abrigo.")),
 ('n07', 'w4_f', ("When Tyrese got to the back lot, Marcus wasn't alone. Ms. King. The principal. Me. And Devon, who said, If you want him, you're getting me too. Tyrese just stood there. Then he walked away.",
                  "Quand Tyrese est arrivé au parking, Marcus n'était pas seul. Mme King. Le proviseur. Moi. Et Devon, qui a dit : Si tu veux le toucher, tu m'auras aussi. Tyrese est resté planté là. Puis il est parti.",
                  "Cuando Tyrese llegó al estacionamiento, Marcus no estaba solo. La maestra King. El director. Yo. Y Devon, que dijo: Si lo quieres a él, también me tienes que enfrentar a mí. Tyrese se quedó ahí parado. Luego se fue.")),
 ('n08', 'w4_g', ("In the unseen, the angel had been standing in that parking lot since morning. Nobody threw a punch. The Lord fought that one.",
                  "Dans l'invisible, l'ange se tenait sur ce parking depuis le matin. Personne n'a donné de coup. C'est l'Éternel qui a mené ce combat-là.",
                  "En lo invisible, el ángel llevaba desde la mañana parado en ese estacionamiento. Nadie tiró un golpe. Esa pelea la peleó el Señor.")),
 ('n09', 'w4_g', CTA(32)),
], {
 'w4_a': f"{MARCUS} and {DEVON} walking down a high school hallway together laughing, {SCHOOL}" + MOD,
 'w4_b': f"{TYRESE} leaning close to {MARCUS} at a row of green lockers, pointing a finger in his chest, {SCHOOL}" + MOD,
 'w4_c': f"{SP('RAGE')} walking behind a tall teenage boy in a red varsity jacket in a school hallway, ember eyes blazing" + NAMED,
 'w4_d': "Moses laying his hand on young Joshua's shoulder, pointing across the Jordan valley toward fortified cities of giants" + BIB,
 'w4_e': f"{NAOMI} walking quickly into a high school front office in her winter coat, a principal standing up behind his desk" + MOD,
 'w4_f': f"a snowy high school back parking lot at dusk, {MARCUS} standing with {DEVON}, {NAOMI}, {MSK} and a principal in a suit, {TYRESE} facing them alone, then turning away" + MOD,
 'w4_g': f"{ANGEL} standing tall in the middle of a snowy school parking lot at dusk, sword of light lowered, calm" + UNSEEN,
})

ep('uw33', 5, [
 ('n01', 'w5_a', ("Previously, Tyrese came for Marcus in the back lot. And found Marcus wasn't alone.",
                  "Précédemment, Tyrese est venu chercher Marcus au parking de derrière. Et il a découvert que Marcus n'était pas seul.",
                  "Anteriormente, Tyrese fue por Marcus al estacionamiento de atrás. Y descubrió que Marcus no estaba solo.")),
 ('n02', 'w5_b', ("That Sunday, Daddy called. Out of the blue. Since Uncle Ray's funeral he's been calling every week. He said, Bring that boy over here. I want to teach him something.",
                  "Ce dimanche-là, Papa a appelé. Sans prévenir. Depuis l'enterrement d'Oncle Ray, il appelle chaque semaine. Il a dit : Amène ce garçon ici. Je veux lui apprendre quelque chose.",
                  "Ese domingo llamó Papá. De la nada. Desde el funeral del tío Ray llama cada semana. Dijo: Tráeme a ese muchacho. Quiero enseñarle algo.")),
 't0',
 ('n03', 'w5_c', ("Grandpa Walter sat Marcus at the kitchen table on Lillibridge and opened a Bible older than me. He said, Your mother saw things. You see things. I never told anybody, but so did I. When I was your age.",
                  "Grand-père Walter a fait asseoir Marcus à la table de la cuisine, rue Lillibridge, et a ouvert une Bible plus vieille que moi. Il a dit : Ta mère voyait des choses. Tu vois des choses. Je ne l'ai jamais dit à personne, mais moi aussi. Quand j'avais ton âge.",
                  "El abuelo Walter sentó a Marcus en la mesa de la cocina en Lillibridge y abrió una Biblia más vieja que yo. Dijo: Tu madre veía cosas. Tú ves cosas. Nunca se lo dije a nadie, pero yo también. Cuando tenía tu edad.")),
 ('n04', 'w5_d', ("I was standing in the doorway. Forty-three years old. And I'd never known.",
                  "J'étais debout dans l'encadrement de la porte. Quarante-trois ans. Et je ne l'avais jamais su.",
                  "Yo estaba parada en la puerta. Cuarenta y tres años. Y nunca lo había sabido.")),
 ('n05', 'w5_e', ("Tonight in Cover to Cover we read Deuteronomy five to seven. The Ten Commandments again. And then the words every Jewish family still says today.",
                  "Ce soir dans Cover to Cover, nous lisons Deutéronome cinq à sept. Les dix commandements à nouveau. Et puis les paroles que chaque famille juive dit encore aujourd'hui.",
                  "Esta noche en Cover to Cover leemos Deuteronomio cinco al siete. Los diez mandamientos otra vez. Y luego las palabras que toda familia judía todavía dice hoy.")),
 ('n06', 'w5_e', V('Deuteronomy 6:6')),
 ('n07', 'w5_f', V('Deuteronomy 6:7')),
 ('n08', 'w5_g', ("Daddy said, I buried what I saw for sixty years. Bitterness grew in the hole. Don't you bury yours, son. Write it down. Pray over it. And teach your children.",
                  "Papa a dit : J'ai enterré ce que je voyais pendant soixante ans. L'amertume a poussé dans le trou. N'enterre pas le tien, fiston. Écris-le. Prie dessus. Et enseigne-le à tes enfants.",
                  "Papá dijo: Yo enterré lo que veía por sesenta años. La amargura creció en ese hoyo. No entierres lo tuyo, hijo. Escríbelo. Ora por eso. Y enséñaselo a tus hijos.")),
 ('n09', 'w5_g', CTA(33)),
], {
 'w5_a': f"{MARCUS} and {DEVON} sitting on the hood of a car in a school parking lot at sunset, talking" + MOD,
 'w5_b': f"{WALTER} on an old corded wall phone in a kitchen with yellow cabinets, smiling slightly, {GHOUSE}" + MOD,
 'w5_c': f"{WALTER} and {MARCUS} at a small kitchen table with a very old worn Bible open between them, Walter pointing to a page, {GHOUSE}" + MOD,
 'w5_d': f"{NAOMI} standing in a kitchen doorway with her hand over her mouth, eyes wet, watching her father and son, {GHOUSE}" + MOD,
 'w5_e': "an Israelite father sitting with his young son at the doorway of their tent at evening, teaching him from a scroll" + BIB,
 'w5_f': "an Israelite family walking together along a wilderness path, the father talking and gesturing as his children listen" + BIB,
 'w5_g': f"{WALTER} placing a worn old Bible into the hands of {MARCUS} across a kitchen table, both serious, warm light" + MOD,
})

ep('uw34', 6, [
 ('n01', 'w6_a', ("Previously, Grandpa told Marcus he used to see things too. And he gave him his old Bible.",
                  "Précédemment, Grand-père a dit à Marcus qu'il voyait aussi des choses autrefois. Et il lui a donné sa vieille Bible.",
                  "Anteriormente, el abuelo le dijo a Marcus que él también veía cosas. Y le regaló su Biblia vieja.")),
 ('n02', 'w6_b', ("Wednesday, Devon didn't come to school. Or Thursday. Marcus finally went to his house. The lights were off. The electric had been shut off. Devon and his little sisters had been eating dry cereal for three days.",
                  "Mercredi, Devon n'est pas venu au lycée. Ni jeudi. Marcus est finalement allé chez lui. Les lumières étaient éteintes. L'électricité avait été coupée. Devon et ses petites sœurs mangeaient des céréales sèches depuis trois jours.",
                  "El miércoles Devon no fue a la escuela. Ni el jueves. Marcus por fin fue a su casa. Las luces estaban apagadas. Les habían cortado la luz. Devon y sus hermanitas llevaban tres días comiendo cereal seco.")),
 't0',
 ('n03', 'w6_c', ("His mom worked doubles at the hospital. She was doing everything she could. That was the secret Devon had been carrying in that stairwell. Shame had told him nobody could know.",
                  "Sa mère faisait des doubles journées à l'hôpital. Elle faisait tout ce qu'elle pouvait. C'était ça, le secret que Devon portait dans cette cage d'escalier. La Honte lui avait dit que personne ne devait savoir.",
                  "Su mamá hacía doble turno en el hospital. Hacía todo lo que podía. Ese era el secreto que Devon cargaba en esa escalera. La Vergüenza le había dicho que nadie podía saberlo.")),
 ('n04', 'w6_d', ("Tonight in Cover to Cover we read Deuteronomy eight to ten. God let Israel be hungry, then fed them manna, so they would learn something.",
                  "Ce soir dans Cover to Cover, nous lisons Deutéronome huit à dix. Dieu a laissé Israël avoir faim, puis il l'a nourri de manne, pour qu'il apprenne quelque chose.",
                  "Esta noche en Cover to Cover leemos Deuteronomio ocho al diez. Dios dejó que Israel tuviera hambre, luego lo alimentó con maná, para que aprendiera algo.")),
 ('n05', 'w6_d', V('Deuteronomy 8:3')),
 ('h1', 'w6_z', ("I called Auntie Bisi. Forty minutes later she was at Devon's door with three coolers, a space heater, and her whole choir. She said, Manna is coming in a Toyota today.",
                 "J'ai appelé Tantie Bisi. Quarante minutes plus tard, elle était à la porte de Devon avec trois glacières, un chauffage d'appoint, et toute sa chorale. Elle a dit : Aujourd'hui, la manne arrive en Toyota.",
                 "Llamé a la Tía Bisi. Cuarenta minutos después estaba en la puerta de Devon con tres hieleras, un calentador y todo su coro. Dijo: Hoy el maná llega en Toyota.")),
 ('n06', 'w6_e', ("Grace knew someone at the utility company. Ms. King started a fund in the art room. By Saturday the lights were back on. And Devon's mom cried at my kitchen table.",
                  "Grace connaissait quelqu'un à la compagnie d'électricité. Mme King a lancé une collecte dans la salle d'arts plastiques. Samedi, la lumière était revenue. Et la mère de Devon a pleuré à ma table de cuisine.",
                  "Grace conocía a alguien en la compañía de luz. La maestra King empezó una colecta en el salón de arte. Para el sábado ya había luz. Y la mamá de Devon lloró en la mesa de mi cocina.")),
 ('n07', 'w6_f', ("In the unseen, Shame and Isolation stood outside Devon's house in the snow. The door was open. The house was full. There was no room left for them.",
                  "Dans l'invisible, la Honte et l'Isolement se tenaient devant la maison de Devon, dans la neige. La porte était ouverte. La maison était pleine. Il n'y avait plus de place pour eux.",
                  "En lo invisible, la Vergüenza y el Aislamiento estaban afuera de la casa de Devon, en la nieve. La puerta estaba abierta. La casa estaba llena. Ya no quedaba lugar para ellos.")),
 ('n08', 'w6_f', CTA(34)),
], {
 'w6_a': f"{MARCUS} reading a worn old Bible by lamplight on his bed at night" + MOD,
 'w6_b': f"{DEVON} and two little girls in coats sitting in a dark cold living room eating dry cereal from bowls, lit only by a window, {MARCUS} standing in the doorway shocked" + MOD,
 'w6_c': f"a tired Black woman in hospital scrubs asleep sitting up on a couch in her coat, a sticky note of bills on the table in front of her, dim room" + MOD,
 'w6_d': "Israelites in the wilderness at dawn gathering white flakes of manna from the ground into baskets, children helping" + BIB,
 'w6_e': f"a crowded warm kitchen table with {NAOMI}, {GRACE}, {MSK} and a tired woman in scrubs wiping tears, plates of food and coffee mugs, lights on" + MOD,
 'w6_f': f"{SP('SHAME')} and {LONE} standing outside a small snowy Detroit house at night with warm light pouring from the open door and windows full of people" + NAMED,
 'w6_z': f"{BISI} at a front door in the snow holding up a cooler and a space heater with a determined grin, choir women with more coolers behind her" + FUNNY,
})

ep('uw35', 7, [
 ('n01', 'w7_a', ("Previously, Devon's family had no lights and no food. And a whole community showed up at their door.",
                  "Précédemment, la famille de Devon n'avait ni électricité ni nourriture. Et toute une communauté est venue frapper à leur porte.",
                  "Anteriormente, la familia de Devon no tenía luz ni comida. Y toda una comunidad llegó a su puerta.")),
 ('n02', 'w7_b', ("By the next week, Ms. King's art room had twenty-two kids at lunch. Some prayed. Some didn't. Nobody ate alone. The principal called it a club so it could stay.",
                  "La semaine suivante, la salle d'arts plastiques de Mme King accueillait vingt-deux élèves au déjeuner. Certains priaient. D'autres non. Personne ne mangeait seul. Le proviseur l'a déclaré club pour qu'il puisse continuer.",
                  "A la semana siguiente, el salón de arte de la maestra King tenía veintidós chicos en el almuerzo. Algunos oraban. Otros no. Nadie comía solo. El director lo declaró club para que pudiera seguir.")),
 't0',
 ('n03', 'w7_c', ("Devon asked to paint the door of the art room. He wanted words on it. Marcus brought Grandpa's Bible to school to find the right ones.",
                  "Devon a demandé à peindre la porte de la salle d'arts plastiques. Il voulait y mettre des mots. Marcus a apporté la Bible de Grand-père au lycée pour trouver les bons.",
                  "Devon pidió pintar la puerta del salón de arte. Quería ponerle palabras. Marcus llevó la Biblia del abuelo a la escuela para encontrar las correctas.")),
 ('n04', 'w7_d', ("Tonight in Cover to Cover we read Deuteronomy eleven to thirteen. And God told Israel where to put His words. Not only in their hearts.",
                  "Ce soir dans Cover to Cover, nous lisons Deutéronome onze à treize. Et Dieu a dit à Israël où mettre ses paroles. Pas seulement dans leur cœur.",
                  "Esta noche en Cover to Cover leemos Deuteronomio once al trece. Y Dios le dijo a Israel dónde poner Sus palabras. No solo en su corazón.")),
 ('n05', 'w7_d', V('Deuteronomy 11:20')),
 ('n06', 'w7_e', ("So on the art room door, in gold paint, Devon wrote a promise from Deuteronomy thirty-one. He will not fail thee, nor forsake thee. Under it, smaller: Nobody eats alone.",
                  "Alors sur la porte de la salle d'arts plastiques, en peinture dorée, Devon a écrit une promesse de Deutéronome trente et un. Il ne te laissera point, et ne t'abandonnera point. En dessous, plus petit : Personne ne mange seul.",
                  "Así que en la puerta del salón de arte, con pintura dorada, Devon escribió una promesa de Deuteronomio treinta y uno. No te dejará ni te desamparará. Abajo, más pequeño: Nadie come solo.")),
 ('h1', 'w7_z', ("Tyrese walked past that door every day for a week. On Friday he came in and sat at the end of the table. Nobody said anything. Auntie Bisi, who'd come to drop off jollof, just put a plate in front of him.",
                 "Tyrese est passé devant cette porte tous les jours pendant une semaine. Vendredi, il est entré et s'est assis au bout de la table. Personne n'a rien dit. Tantie Bisi, venue déposer du jollof, a juste posé une assiette devant lui.",
                 "Tyrese pasó frente a esa puerta todos los días durante una semana. El viernes entró y se sentó en la punta de la mesa. Nadie dijo nada. La Tía Bisi, que había ido a dejar jollof, solo le puso un plato enfrente.")),
 ('n07', 'w7_f', ("In the unseen, the hallways were still crowded. The war isn't over. But Isolation lost its grip on Devon. And it couldn't get past that door.",
                  "Dans l'invisible, les couloirs étaient toujours bondés. La guerre n'est pas finie. Mais l'Isolement a perdu son emprise sur Devon. Et il n'arrivait pas à franchir cette porte.",
                  "En lo invisible, los pasillos seguían llenos. La guerra no ha terminado. Pero el Aislamiento perdió su control sobre Devon. Y no pudo pasar por esa puerta.")),
 ('n08', 'w7_g', ("That night Marcus said, Mom, Grandpa said when he was my age, he saw an angel at Grandma's church. Same armor. Same sword. Same one I see. It's been with our family a long time.",
                  "Ce soir-là, Marcus a dit : Maman, Grand-père a dit qu'à mon âge, il a vu un ange à l'église de Grand-mère. Même armure. Même épée. Le même que je vois. Il est avec notre famille depuis longtemps.",
                  "Esa noche Marcus dijo: Mamá, el abuelo dijo que a mi edad vio un ángel en la iglesia de la abuela. La misma armadura. La misma espada. El mismo que yo veo. Ha estado con nuestra familia mucho tiempo.")),
 ('n09', 'w7_g', CTA(35)),
], {
 'w7_a': f"a small Detroit house glowing warm on a snowy night, people visible inside the windows" + MOD,
 'w7_b': f"a bright high school art classroom packed with about twenty teenagers eating lunch at long tables, {MSK} smiling at the front, {MARCUS} and {DEVON} in the middle" + MOD,
 'w7_c': f"{DEVON} and {MARCUS} kneeling at a classroom door with paint cans and brushes, an old worn Bible open on the floor beside them, {SCHOOL}" + MOD,
 'w7_d': "an Israelite father painting on the wooden doorpost of his house with a brush while his children watch" + BIB,
 'w7_e': f"a classroom door painted deep blue with a painted white dove and gold brush strokes, {DEVON} stepping back with a paintbrush, proud, {SCHOOL}" + MOD,
 'w7_f': f"a crowded high school hallway in the unseen realm with dark robed figures, one blue classroom door glowing with golden light that they cannot pass" + NAMED,
 'w7_g': f"{MARCUS} sitting on his bed at night holding an old Bible, speaking to his mother, a faint golden winged silhouette reflected in his window" + MOD,
 'w7_z': f"{BISI} setting a plate of jollof rice in front of {TYRESE} at the end of an art room table, he looks up surprised, other teens around" + FUNNY,
})

for k, d in E.items():
    d['motion'] = {s: ('the figures shift slowly, smoke and light drift' if ('unseen spiritual realm' in p) else
                       'subtle natural movement, people breathe and blink, slow gentle camera push in') for s, p in d['shots'].items()}

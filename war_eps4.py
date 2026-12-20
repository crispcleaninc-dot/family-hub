"""The Unseen War, Season 4: The House on Lillibridge. Cover to Cover Days 50-56 (Jan 10 - Jan 16): Numbers 16 - 32.
Naomi's parents (Grandma Pearl, Grandpa Walter). A spirit named BITTERNESS sleeps in the bed between them, rooted in a 46-year
quarrel between Walter and his brother Ray over the family land. Same characters and look as Seasons 1-3."""
import sys
sys.path.insert(0, '/home/claude/war')
from kv import v as K
from war_eps import NAOMI, MARCUS, DARK, ANGEL, MOD, UNSEEN, BIB, BISI, FUNNY
from war_eps3 import GRACE, NAMED, SP

PEARL = "an elderly Black woman in her mid seventies with silver hair in a neat low bun, gold-rimmed glasses and a lavender cardigan"
WALTER = "an elderly Black man in his late seventies with a white mustache, short white hair and a gray flat cap, wearing a brown cardigan over a plaid shirt"
RAY = "a frail elderly Black man in his eighties with a thin white beard, lying in a hospice bed under a quilt"
GHOUSE = "in an old brick bungalow on the east side of Detroit with faded floral wallpaper, wood paneling and family photos on the walls"

E = {}; TR = {}; VREF = {}
T = {22: ('The Rod That Budded', 'La verge qui a fleuri', 'La vara que floreció'),
     23: ('Speak to the Rock', 'Parle au rocher', 'Háblale a la peña'),
     24: ('Look and Live', 'Regarde et vis', 'Mira y vive'),
     25: ('How Shall I Curse', 'Comment maudirais-je', '¿Cómo maldeciré?'),
     26: ('The Daughters Speak Right', 'Les filles ont raison', 'Las hijas dicen bien'),
     27: ('He Shall Not Break His Word', 'Il ne violera pas sa parole', 'No quebrantará su palabra'),
     28: ('Your Sin Will Find You Out', 'Votre péché vous atteindra', 'Vuestro pecado os alcanzará')}
def CTA(n):
    nt = T.get(n + 1)
    if nt: return (f"Tomorrow, on The Unseen War: {nt[0]}. Comment Received if this spoke to you. And read along with us every day, free, on Community Covenant.",
                   f"Demain, dans La guerre invisible : {nt[1]}. Commente Reçu si ce message t'a parlé. Et lis avec nous chaque jour, gratuitement, sur Community Covenant.",
                   f"Mañana, en La guerra invisible: {nt[2]}. Comenta Recibido si esto te habló. Y lee con nosotros cada día, gratis, en Community Covenant.")
    return ("The Unseen War returns with Season five. Comment Received if God set your family free. And keep reading with us every day, free, on Community Covenant.",
            "La guerre invisible revient avec la saison cinq. Commente Reçu si Dieu a libéré ta famille. Et continue de lire avec nous chaque jour, gratuitement, sur Community Covenant.",
            "La guerra invisible vuelve con la temporada cinco. Comenta Recibido si Dios liberó a tu familia. Y sigue leyendo con nosotros cada día, gratis, en Community Covenant.")
def V(ref): return ('V', ref)
def ep(key, n, L, shots):
    en = []; tr = {}
    num = int(key[2:])
    for r in L:
        if r == 't0': en.append(('t0',)); continue
        lid, shot, x = r
        if isinstance(x, tuple) and x[0] == 'V':
            en.append((lid, shot, K(x[1]))); VREF[(key, lid)] = x[1]
        else:
            en.append((lid, shot, x[0])); tr[lid] = (x[1], x[2])
    E[key] = dict(n=n, title=(T[num][0].upper(), f'THE UNSEEN WAR · SEASON 4 · EPISODE {n}'), L=en, shots=shots, motion={}, fr_es_title=(T[num][1], T[num][2]))
    TR[key] = tr
BITTER = SP('BITTERNESS')

ep('uw22', 1, [
 ('n01', 'z1_a', ("Marcus said something sleeps in the bed between Grandma and Grandpa. So on Saturday I went to my parents' house on Lillibridge. The house I grew up in.",
                  "Marcus a dit que quelque chose dort dans le lit entre Grand-mère et Grand-père. Alors samedi, je suis allée chez mes parents, rue Lillibridge. La maison où j'ai grandi.",
                  "Marcus dijo que algo duerme en la cama entre la abuela y el abuelo. Así que el sábado fui a casa de mis padres en la calle Lillibridge. La casa donde crecí.")),
 ('n02', 'z1_b', ("Mama Pearl hugged me at the door. Daddy didn't get up from his chair. Forty-eight years married, and they talked to each other like strangers sharing a bus stop.",
                  "Maman Pearl m'a serrée dans ses bras à la porte. Papa ne s'est pas levé de son fauteuil. Quarante-huit ans de mariage, et ils se parlaient comme deux inconnus à un arrêt de bus.",
                  "Mamá Pearl me abrazó en la puerta. Papá no se levantó de su sillón. Cuarenta y ocho años de casados, y se hablaban como dos desconocidos en una parada de autobús.")),
 't0',
 ('n03', 'z1_c', ("I went upstairs to get the old photo albums. And in the unseen, there it was. Lying on its side in the middle of their bed. With its name on its robe. Bitterness.",
                  "Je suis montée chercher les vieux albums photo. Et dans l'invisible, il était là. Allongé sur le côté au milieu de leur lit. Avec son nom sur sa robe. Amertume.",
                  "Subí a buscar los álbumes de fotos viejos. Y en lo invisible, ahí estaba. Acostado de lado en medio de su cama. Con su nombre en la túnica. Amargura.")),
 ('n04', 'z1_d', ("It didn't even look up at me. It looked like it had been sleeping there a long time. Like it paid rent.",
                  "Il n'a même pas levé les yeux vers moi. On aurait dit qu'il dormait là depuis longtemps. Comme s'il payait un loyer.",
                  "Ni siquiera me miró. Parecía que llevaba mucho tiempo durmiendo ahí. Como si pagara renta.")),
 ('n05', 'z1_e', ("Tonight in Cover to Cover we read Numbers sixteen and seventeen. A rebellion. And then God told Moses to lay twelve dead sticks before Him overnight.",
                  "Ce soir dans Cover to Cover, nous lisons Nombres seize et dix-sept. Une rébellion. Et puis Dieu a dit à Moïse de déposer douze bâtons morts devant lui pour la nuit.",
                  "Esta noche en Cover to Cover leemos Números dieciséis y diecisiete. Una rebelión. Y luego Dios le dijo a Moisés que pusiera doce varas secas delante de Él durante la noche.")),
 ('n06', 'z1_e', V('Numbers 17:8')),
 ('n07', 'z1_f', ("Out back, Mama's rose bush had been dead for years. She called it Walter's bush. He planted it the year they married. He'd stopped watering it. So had she.",
                  "Derrière la maison, le rosier de Maman était mort depuis des années. Elle l'appelait le rosier de Walter. Il l'avait planté l'année de leur mariage. Il avait arrêté de l'arroser. Elle aussi.",
                  "Atrás, el rosal de Mamá llevaba años seco. Ella lo llamaba el rosal de Walter. Él lo plantó el año en que se casaron. Dejó de regarlo. Ella también.")),
 ('n08', 'z1_g', ("I stood in that yard and asked God for one thing. If a dead stick could bud overnight, so could this house.",
                  "Je suis restée dans cette cour et j'ai demandé une seule chose à Dieu. Si un bâton mort pouvait fleurir en une nuit, cette maison aussi.",
                  "Me paré en ese patio y le pedí a Dios una sola cosa. Si una vara seca pudo florecer en una noche, esta casa también.")),
 ('n09', 'z1_g', CTA(22)),
], {
 'z1_a': f"{NAOMI} walking up the steps of an old red brick bungalow on a cold gray Detroit winter afternoon, bare trees, snow on the lawn" + MOD,
 'z1_b': f"{WALTER} sitting stiffly in a worn recliner watching television, not looking up, while {PEARL} stands across the room with her arms folded, {GHOUSE}" + MOD,
 'z1_c': f"{BITTER} lying on its side in the middle of an old double bed with a quilted bedspread in a dim upstairs bedroom" + NAMED,
 'z1_d': f"close view of {BITTER} lying still on a bed with its eyes half closed, dust in the air, faded wallpaper behind it" + NAMED,
 'z1_e': "Aaron's wooden rod lying before the ark in the tabernacle, sprouting green leaves, white blossoms and ripe almonds, golden lamplight" + BIB,
 'z1_f': f"a dead leafless rose bush tied to a wooden stake in a snowy backyard of an old Detroit bungalow, {NAOMI} looking at it" + MOD,
 'z1_g': f"{NAOMI} standing alone in a snowy backyard at dusk with her eyes closed and her hands open, praying, a dead rose bush beside her" + MOD,
})

ep('uw23', 2, [
 ('n01', 'z2_a', ("Previously, I found Bitterness sleeping in my parents' bed. And Mama's rose bush had been dead for years.",
                  "Précédemment, j'ai trouvé l'Amertume endormie dans le lit de mes parents. Et le rosier de Maman était mort depuis des années.",
                  "Anteriormente, encontré a la Amargura durmiendo en la cama de mis padres. Y el rosal de Mamá llevaba años seco.")),
 ('n02', 'z2_b', ("Sunday dinner. I asked Daddy one question. Why don't you ever talk about Uncle Ray? He hit the table so hard the gravy boat jumped.",
                  "Dîner du dimanche. J'ai posé une seule question à Papa. Pourquoi tu ne parles jamais d'Oncle Ray ? Il a frappé la table si fort que la saucière a sauté.",
                  "Cena del domingo. Le hice una sola pregunta a Papá. ¿Por qué nunca hablas del tío Ray? Golpeó la mesa tan fuerte que saltó la salsera.")),
 't0',
 ('n03', 'z2_c', ("Mama told me later, in the kitchen, in a whisper. Nineteen seventy-nine. Granddaddy's land down in Alabama. Daddy and Ray were supposed to split it. Ray sold all of it. Daddy's name was on the papers. Daddy swore he never signed.",
                  "Maman me l'a raconté plus tard, dans la cuisine, à voix basse. Mille neuf cent soixante-dix-neuf. La terre de Grand-papa en Alabama. Papa et Ray devaient la partager. Ray a tout vendu. Le nom de Papa était sur les papiers. Papa a juré qu'il n'avait jamais signé.",
                  "Mamá me lo contó después, en la cocina, en voz baja. Mil novecientos setenta y nueve. La tierra del abuelo en Alabama. Papá y Ray iban a repartirla. Ray la vendió toda. El nombre de Papá estaba en los papeles. Papá juró que nunca firmó.")),
 ('n04', 'z2_d', ("Forty-six years. Two brothers in the same city. Not one word.", "Quarante-six ans. Deux frères dans la même ville. Pas un mot.",
                  "Cuarenta y seis años. Dos hermanos en la misma ciudad. Ni una palabra.")),
 ('n05', 'z2_e', ("Tonight in Cover to Cover we read Numbers eighteen to twenty. God told Moses, speak to the rock. But Moses was tired of these people. So he struck it. Twice.",
                  "Ce soir dans Cover to Cover, nous lisons Nombres dix-huit à vingt. Dieu a dit à Moïse : parle au rocher. Mais Moïse était fatigué de ce peuple. Alors il l'a frappé. Deux fois.",
                  "Esta noche en Cover to Cover leemos Números dieciocho al veinte. Dios le dijo a Moisés: háblale a la peña. Pero Moisés estaba cansado de ese pueblo. Así que la golpeó. Dos veces.")),
 ('n06', 'z2_e', V('Numbers 20:8')),
 ('n07', 'z2_f', ("Water still came out. God is merciful. But Moses never entered the promised land. Anger cost him the very thing he walked forty years toward.",
                  "L'eau est quand même sortie. Dieu est miséricordieux. Mais Moïse n'est jamais entré dans le pays promis. La colère lui a coûté la chose même vers laquelle il avait marché quarante ans.",
                  "El agua salió de todos modos. Dios es misericordioso. Pero Moisés nunca entró a la tierra prometida. La ira le costó lo mismo por lo que caminó cuarenta años.")),
 ('n08', 'z2_g', ("In the unseen, every time Daddy hit something, Bitterness rolled over in the bed and smiled. It wasn't hungry for land. It was hungry for the next forty-six years.",
                  "Dans l'invisible, chaque fois que Papa frappait quelque chose, l'Amertume se retournait dans le lit et souriait. Elle n'avait pas faim de terre. Elle avait faim des quarante-six prochaines années.",
                  "En lo invisible, cada vez que Papá golpeaba algo, la Amargura se daba vuelta en la cama y sonreía. No tenía hambre de tierra. Tenía hambre de los próximos cuarenta y seis años.")),
 ('n09', 'z2_g', CTA(23)),
], {
 'z2_a': f"{BITTER} lying in the middle of an old double bed in a dim bedroom, a window showing snow outside" + NAMED,
 'z2_b': f"{WALTER} at a Sunday dinner table with his fist slammed down, plates rattling, {NAOMI} startled across from him, {GHOUSE}" + MOD,
 'z2_c': f"{PEARL} whispering to {NAOMI} beside a kitchen sink in an old Detroit kitchen with yellow cabinets, both leaning close" + MOD,
 'z2_d': "an old faded 1970s photograph of two young Black brothers in wide-collared shirts standing in front of a cotton field and a small wooden farmhouse in Alabama, lying on a kitchen table, cinematic close-up, photorealistic, no text, no logos",
 'z2_e': "Moses with his staff raised high, striking a great rock in the desert in anger while a thirsty crowd watches, water bursting out" + BIB,
 'z2_f': "an old Moses standing alone on a mountain peak looking out at a green promised land he cannot enter, wind in his white hair" + BIB,
 'z2_g': f"{BITTER} rolling over on a bed and grinning in the dark, ember eyes glowing" + NAMED,
})

ep('uw24', 3, [
 ('n01', 'z3_a', ("Previously, I learned about Uncle Ray and the land. Forty-six years without a word between two brothers.",
                  "Précédemment, j'ai appris l'histoire d'Oncle Ray et de la terre. Quarante-six ans sans un mot entre deux frères.",
                  "Anteriormente, supe lo del tío Ray y la tierra. Cuarenta y seis años sin una palabra entre dos hermanos.")),
 ('n02', 'z3_b', ("Tuesday morning, Mama called me screaming. Daddy collapsed in the driveway shoveling snow. Chest pain. They took him to Henry Ford.",
                  "Mardi matin, Maman m'a appelée en criant. Papa s'est effondré dans l'allée en déblayant la neige. Douleur à la poitrine. Ils l'ont emmené à Henry Ford.",
                  "El martes en la mañana, Mamá me llamó gritando. Papá se desplomó en la entrada paleando nieve. Dolor de pecho. Lo llevaron al Henry Ford.")),
 't0',
 ('n03', 'z3_c', ("The doctor said his heart was carrying too much. Blood pressure he'd ignored for years. I knew it wasn't only blood pressure.",
                  "Le médecin a dit que son cœur portait trop de choses. Une tension qu'il ignorait depuis des années. Je savais que ce n'était pas seulement la tension.",
                  "El médico dijo que su corazón cargaba demasiado. Una presión que había ignorado por años. Yo sabía que no era solo la presión.")),
 ('n04', 'z3_d', ("Tonight in Cover to Cover we read Numbers twenty-one and twenty-two. Fiery serpents bit the people. And God's cure was strange. Make what bit you. Lift it up. Look at it. And live.",
                  "Ce soir dans Cover to Cover, nous lisons Nombres vingt et un et vingt-deux. Des serpents brûlants ont mordu le peuple. Et le remède de Dieu était étrange. Fais ce qui t'a mordu. Élève-le. Regarde-le. Et vis.",
                  "Esta noche en Cover to Cover leemos Números veintiuno y veintidós. Serpientes ardientes mordieron al pueblo. Y la cura de Dios fue extraña. Haz lo que te mordió. Levántalo. Míralo. Y vive.")),
 ('n05', 'z3_d', V('Numbers 21:8')),
 ('n06', 'z3_e', ("That night in the hospital, Mama finally looked at what bit her. She held Daddy's hand and said, Walter, I blamed you too. For forty-six years I thought you signed it. I never said it. I just moved further away in the bed.",
                  "Cette nuit-là à l'hôpital, Maman a enfin regardé ce qui l'avait mordue. Elle a tenu la main de Papa et a dit : Walter, moi aussi je t'ai accusé. Pendant quarante-six ans, j'ai cru que tu avais signé. Je ne l'ai jamais dit. Je me suis juste éloignée dans le lit.",
                  "Esa noche en el hospital, Mamá por fin miró lo que la había mordido. Le tomó la mano a Papá y dijo: Walter, yo también te culpé. Por cuarenta y seis años creí que firmaste. Nunca lo dije. Solo me fui alejando en la cama.")),
 ('n07', 'z3_f', ("Daddy cried. I had never seen my father cry. Not at Granddaddy's funeral. Not ever.",
                  "Papa a pleuré. Je n'avais jamais vu mon père pleurer. Pas à l'enterrement de Grand-papa. Jamais.",
                  "Papá lloró. Nunca había visto llorar a mi padre. Ni en el funeral del abuelo. Nunca.")),
 ('h1', 'z3_z', ("Auntie Bisi brought pepper soup to the hospital and said, In Numbers twenty-two even the donkey spoke up. Walter, if a donkey can talk, you can talk to your brother.",
                 "Tantie Bisi a apporté une soupe pimentée à l'hôpital et a dit : Dans Nombres vingt-deux, même l'ânesse a parlé. Walter, si une ânesse peut parler, tu peux parler à ton frère.",
                 "La Tía Bisi llevó sopa picante al hospital y dijo: En Números veintidós hasta la burra habló. Walter, si una burra puede hablar, tú puedes hablarle a tu hermano.")),
 ('n08', 'z3_g', ("In the unseen, back on Lillibridge, Bitterness sat up in the empty bed for the first time. Listening.",
                  "Dans l'invisible, rue Lillibridge, l'Amertume s'est redressée pour la première fois dans le lit vide. Aux aguets.",
                  "En lo invisible, allá en Lillibridge, la Amargura se sentó por primera vez en la cama vacía. Escuchando.")),
 ('n09', 'z3_g', CTA(24)),
], {
 'z3_a': f"{NAOMI} sitting on the porch steps of an old brick bungalow in the snow, deep in thought, holding an old photograph" + MOD,
 'z3_b': f"{PEARL} on a cordless phone in a doorway in a panic while paramedics load a stretcher into an ambulance in a snowy driveway at morning" + MOD,
 'z3_c': f"{WALTER} lying in a hospital bed with heart monitor leads on his chest, oxygen tube under his nose, eyes closed, dim hospital room at night" + MOD,
 'z3_d': "Moses lifting a bronze serpent on a tall pole in the desert while wounded Israelites on the ground look up at it and are healed" + BIB,
 'z3_e': f"{PEARL} sitting beside a hospital bed at night holding the hand of {WALTER}, both tearful, soft monitor light" + MOD,
 'z3_f': f"close-up of {WALTER} in a hospital bed with a tear running down his cheek, looking at his wife, soft light" + MOD,
 'z3_g': f"{BITTER} sitting upright alone on an empty old double bed in a dark bedroom, head tilted, alert" + NAMED,
 'z3_z': f"{BISI} in a hospital room holding up a large thermos of soup and wagging a finger at an elderly man in a flat cap lying in the hospital bed" + FUNNY,
})

ep('uw25', 4, [
 ('n01', 'z4_a', ("Previously, Daddy was in the hospital. Mama confessed. And Daddy cried for the first time in my life.",
                  "Précédemment, Papa était à l'hôpital. Maman s'est confessée. Et Papa a pleuré pour la première fois de ma vie.",
                  "Anteriormente, Papá estaba en el hospital. Mamá confesó. Y Papá lloró por primera vez en mi vida.")),
 ('n02', 'z4_b', ("Thursday, an unknown number called my phone. It was my cousin Darnell. Uncle Ray's son. Uncle Ray was in hospice in Toledo. Maybe two weeks left. And he was asking for his brother.",
                  "Jeudi, un numéro inconnu m'a appelée. C'était mon cousin Darnell. Le fils d'Oncle Ray. Oncle Ray était en soins palliatifs à Toledo. Peut-être deux semaines. Et il demandait son frère.",
                  "El jueves, un número desconocido me llamó. Era mi primo Darnell. El hijo del tío Ray. El tío Ray estaba en cuidados paliativos en Toledo. Quizás dos semanas. Y estaba preguntando por su hermano.")),
 't0',
 ('n03', 'z4_c', ("I told Daddy. He looked at the ceiling and said, I cursed the day he was born, and I'm not taking it back.",
                  "Je l'ai dit à Papa. Il a regardé le plafond et a dit : J'ai maudit le jour de sa naissance, et je ne le retire pas.",
                  "Se lo dije a Papá. Miró al techo y dijo: Maldije el día en que nació, y no lo retiro.")),
 ('n04', 'z4_d', ("Tonight in Cover to Cover we read Numbers twenty-three to twenty-five. A king paid Balaam to curse Israel. Three times he climbed a mountain to do it. Three times only blessing came out of his mouth.",
                  "Ce soir dans Cover to Cover, nous lisons Nombres vingt-trois à vingt-cinq. Un roi a payé Balaam pour maudire Israël. Trois fois il est monté sur une montagne pour le faire. Trois fois, seule la bénédiction est sortie de sa bouche.",
                  "Esta noche en Cover to Cover leemos Números veintitrés al veinticinco. Un rey le pagó a Balaam para que maldijera a Israel. Tres veces subió a un monte para hacerlo. Tres veces de su boca solo salió bendición.")),
 ('n05', 'z4_d', V('Numbers 23:8')),
 ('n06', 'z4_e', ("I sat on the edge of his hospital bed and read it to him. Daddy, God never cursed Uncle Ray. You did. And that curse has been sleeping in your bed for forty-six years.",
                  "Je me suis assise au bord de son lit d'hôpital et je le lui ai lu. Papa, Dieu n'a jamais maudit Oncle Ray. C'est toi. Et cette malédiction dort dans ton lit depuis quarante-six ans.",
                  "Me senté en la orilla de su cama del hospital y se lo leí. Papá, Dios nunca maldijo al tío Ray. Tú sí. Y esa maldición lleva cuarenta y seis años durmiendo en tu cama.")),
 ('n07', 'z4_f', V('Numbers 23:19')),
 ('n08', 'z4_g', ("He didn't answer. But he didn't send me out either. And in the unseen, the angel who'd stood at the foot of that hospital bed all week took one step closer.",
                  "Il n'a pas répondu. Mais il ne m'a pas mise dehors non plus. Et dans l'invisible, l'ange qui se tenait au pied de ce lit d'hôpital toute la semaine s'est approché d'un pas.",
                  "No respondió. Pero tampoco me echó. Y en lo invisible, el ángel que había estado al pie de esa cama del hospital toda la semana dio un paso más cerca.")),
 ('n09', 'z4_g', CTA(25)),
], {
 'z4_a': f"{WALTER} lying in a hospital bed in the daytime, awake, looking out the window at snow, {PEARL} asleep in a chair beside him" + MOD,
 'z4_b': f"{NAOMI} standing in a hospital hallway holding her phone to her ear, her other hand over her mouth in shock" + MOD,
 'z4_c': f"{WALTER} in a hospital bed staring hard at the ceiling with his jaw set, {NAOMI} sitting beside him" + MOD,
 'z4_d': "Balaam in a long robe standing on a high rocky mountain beside seven stone altars, his arms raised over the vast tents of Israel in the valley below, a Moabite king watching angrily" + BIB,
 'z4_e': f"{NAOMI} sitting on the edge of a hospital bed reading from an open Bible to {WALTER}, gentle lamp light at night" + MOD,
 'z4_f': "Balaam on a mountaintop with his hands lifted in blessing, golden light breaking through clouds over the camp of Israel below" + BIB,
 'z4_g': f"{ANGEL} standing at the foot of a hospital bed where an elderly man in a flat cap sleeps, stepping forward, soft gold light filling the room" + UNSEEN,
})

ep('uw26', 5, [
 ('n01', 'z5_a', ("Previously, Uncle Ray was dying in Toledo and asking for his brother. And Daddy said he wasn't taking his curse back.",
                  "Précédemment, Oncle Ray était mourant à Toledo et demandait son frère. Et Papa a dit qu'il ne retirerait pas sa malédiction.",
                  "Anteriormente, el tío Ray se moría en Toledo y preguntaba por su hermano. Y Papá dijo que no retiraría su maldición.")),
 ('n02', 'z5_b', ("Daddy came home on Saturday. My sister Renee drove in from Chicago. For the first time in years, both his daughters were sitting at his kitchen table.",
                  "Papa est rentré samedi. Ma sœur Renee est venue de Chicago en voiture. Pour la première fois depuis des années, ses deux filles étaient assises à sa table de cuisine.",
                  "Papá volvió a casa el sábado. Mi hermana Renee manejó desde Chicago. Por primera vez en años, sus dos hijas estaban sentadas a la mesa de su cocina.")),
 't0',
 ('n03', 'z5_c', ("Tonight in Cover to Cover we read Numbers twenty-six and twenty-seven. Five sisters. Their father died with no sons. Everyone said they had no inheritance. So they stood before Moses and spoke up.",
                  "Ce soir dans Cover to Cover, nous lisons Nombres vingt-six et vingt-sept. Cinq sœurs. Leur père était mort sans fils. Tout le monde disait qu'elles n'avaient pas d'héritage. Alors elles se sont présentées devant Moïse et elles ont parlé.",
                  "Esta noche en Cover to Cover leemos Números veintiséis y veintisiete. Cinco hermanas. Su padre murió sin hijos varones. Todos decían que no tenían herencia. Así que se pararon delante de Moisés y hablaron.")),
 ('n04', 'z5_c', V('Numbers 27:7')),
 ('n05', 'z5_d', ("So we spoke up. Renee said, Daddy, that land was never our inheritance. Your inheritance is a brother. And you have two weeks to collect it.",
                  "Alors nous avons parlé. Renee a dit : Papa, cette terre n'a jamais été notre héritage. Ton héritage, c'est un frère. Et tu as deux semaines pour le recevoir.",
                  "Así que hablamos. Renee dijo: Papá, esa tierra nunca fue nuestra herencia. Tu herencia es un hermano. Y tienes dos semanas para recibirla.")),
 ('n06', 'z5_e', ("I said, Daddy, Marcus sees what lives in this house. Do you want him to inherit it? Because that's what we leave our children. Not land. Whatever we don't deal with.",
                  "J'ai dit : Papa, Marcus voit ce qui vit dans cette maison. Tu veux qu'il en hérite ? Parce que c'est ça qu'on laisse à nos enfants. Pas de la terre. Tout ce qu'on n'a pas réglé.",
                  "Yo le dije: Papá, Marcus ve lo que vive en esta casa. ¿Quieres que él lo herede? Porque eso es lo que les dejamos a nuestros hijos. No tierra. Todo lo que no resolvemos.")),
 ('n07', 'z5_f', ("Daddy stood up, walked to the back door, and looked out at the dead rose bush for a long time. Then he said, I'll think about it.",
                  "Papa s'est levé, est allé jusqu'à la porte de derrière et a regardé longtemps le rosier mort. Puis il a dit : Je vais y réfléchir.",
                  "Papá se levantó, caminó a la puerta de atrás y se quedó mirando el rosal seco mucho rato. Luego dijo: Lo voy a pensar.")),
 ('n08', 'z5_g', ("In the unseen, Bitterness was off the bed now. Pacing. Something was moving in the house, and it knew it.",
                  "Dans l'invisible, l'Amertume avait quitté le lit. Elle faisait les cent pas. Quelque chose bougeait dans la maison, et elle le savait.",
                  "En lo invisible, la Amargura ya no estaba en la cama. Daba vueltas. Algo se movía en la casa, y lo sabía.")),
 ('n09', 'z5_g', CTA(26)),
], {
 'z5_a': f"{BITTER} standing in a dark upstairs hallway of an old house, looking down the stairs" + NAMED,
 'z5_b': f"{WALTER} sitting at a small kitchen table with {NAOMI} and a Black woman in her late thirties with braids in a green sweater, {PEARL} pouring coffee, {GHOUSE}" + MOD,
 'z5_c': "five young Israelite sisters in modest robes and head coverings standing boldly before Moses, the elders and the priest at the door of the tabernacle" + BIB,
 'z5_d': f"a Black woman in her late thirties with braids in a green sweater leaning forward earnestly across a kitchen table toward {WALTER}, {NAOMI} beside her" + MOD,
 'z5_e': f"{NAOMI} speaking with tears in her eyes at a kitchen table, one hand on her chest, {WALTER} listening silently" + MOD,
 'z5_f': f"{WALTER} standing at a back door with a glass window, looking out at a dead rose bush in a snowy backyard, seen from behind" + MOD,
 'z5_g': f"{BITTER} pacing restlessly back and forth in a dark bedroom, the bed empty and made" + NAMED,
})

ep('uw27', 6, [
 ('n01', 'z6_a', ("Previously, my sister and I spoke up like the daughters of Zelophehad. And Daddy said he'd think about it.",
                  "Précédemment, ma sœur et moi avons parlé comme les filles de Tselophchad. Et Papa a dit qu'il allait y réfléchir.",
                  "Anteriormente, mi hermana y yo hablamos como las hijas de Zelofehad. Y Papá dijo que lo pensaría.")),
 ('n02', 'z6_b', ("Monday, Daddy called me himself. He never calls. He said, Naomi, I can't go. In nineteen seventy-nine I swore before God I would never set foot in Ray's house. I'm a man of my word.",
                  "Lundi, Papa m'a appelée lui-même. Il n'appelle jamais. Il a dit : Naomi, je ne peux pas y aller. En mille neuf cent soixante-dix-neuf, j'ai juré devant Dieu que je ne mettrais jamais les pieds chez Ray. Je suis un homme de parole.",
                  "El lunes, Papá me llamó él mismo. Nunca llama. Dijo: Naomi, no puedo ir. En mil novecientos setenta y nueve juré delante de Dios que nunca pisaría la casa de Ray. Soy un hombre de palabra.")),
 't0',
 ('n03', 'z6_c', ("Tonight in Cover to Cover we read Numbers twenty-eight to thirty. God takes vows seriously. Very seriously.",
                  "Ce soir dans Cover to Cover, nous lisons Nombres vingt-huit à trente. Dieu prend les vœux au sérieux. Très au sérieux.",
                  "Esta noche en Cover to Cover leemos Números veintiocho al treinta. Dios toma los votos en serio. Muy en serio.")),
 ('n04', 'z6_c', V('Numbers 30:2')),
 ('n05', 'z6_d', ("I didn't know what to tell him. So I called Grace. She said, Baby, bring me to your father.",
                  "Je ne savais pas quoi lui dire. Alors j'ai appelé Grace. Elle a dit : Ma chérie, emmène-moi voir ton père.",
                  "No sabía qué decirle. Así que llamé a Grace. Me dijo: Mi niña, llévame con tu papá.")),
 ('n06', 'z6_e', ("Grace sat across from my father and said, Mr. Walter, that wasn't a vow to God. That was a vow to your anger, made in God's name. The Lord never asked you for it. You can lay it down and ask Him to forgive you for making it.",
                  "Grace s'est assise en face de mon père et a dit : Monsieur Walter, ce n'était pas un vœu à Dieu. C'était un vœu à votre colère, fait au nom de Dieu. Le Seigneur ne vous l'a jamais demandé. Vous pouvez le déposer et lui demander pardon de l'avoir fait.",
                  "Grace se sentó frente a mi padre y dijo: Señor Walter, eso no fue un voto a Dios. Fue un voto a su enojo, hecho en el nombre de Dios. El Señor nunca se lo pidió. Puede dejarlo y pedirle perdón por haberlo hecho.")),
 ('n07', 'z6_f', ("Then two old people who had never met bowed their heads at my parents' kitchen table. And my father, in a voice I didn't recognize, said, Lord, I take it back.",
                  "Alors deux personnes âgées qui ne s'étaient jamais rencontrées ont baissé la tête à la table de cuisine de mes parents. Et mon père, d'une voix que je ne reconnaissais pas, a dit : Seigneur, je le retire.",
                  "Entonces dos personas mayores que nunca se habían conocido inclinaron la cabeza en la mesa de la cocina de mis padres. Y mi padre, con una voz que no reconocí, dijo: Señor, lo retiro.")),
 ('n08', 'z6_g', ("In the unseen, Bitterness went for the front door. But the angel was already standing in it.",
                  "Dans l'invisible, l'Amertume a foncé vers la porte d'entrée. Mais l'ange s'y tenait déjà.",
                  "En lo invisible, la Amargura corrió hacia la puerta principal. Pero el ángel ya estaba parado en ella.")),
 ('n09', 'z6_g', CTA(27)),
], {
 'z6_a': f"{WALTER} sitting alone on the edge of a made bed in an old bedroom, elbows on knees, thinking, morning light" + MOD,
 'z6_b': f"{WALTER} holding an old corded wall phone to his ear in a kitchen with yellow cabinets, eyes closed, {GHOUSE}" + MOD,
 'z6_c': "an Israelite man kneeling before the altar at the tabernacle with his hand raised, making a solemn vow, a priest watching" + BIB,
 'z6_d': f"{NAOMI} on her phone in her car in a snowy parking lot at dusk, worried" + MOD,
 'z6_e': f"{GRACE} sitting across a kitchen table from {WALTER}, leaning toward him and speaking gently with her hand on an open Bible, {GHOUSE}" + MOD,
 'z6_f': f"{GRACE} and {WALTER} with their heads bowed in prayer at a kitchen table, {PEARL} standing behind her husband with her hand on his shoulder, warm light" + MOD,
 'z6_g': f"{BITTER} rushing toward the front door of an old house and stopping short before {ANGEL} who blocks the doorway, sword of light raised" + NAMED,
})

ep('uw28', 7, [
 ('n01', 'z7_a', ("Previously, Daddy laid down a vow he made in anger forty-six years ago. Bitterness ran for the door. The angel was already in it.",
                  "Précédemment, Papa a déposé un vœu qu'il avait fait dans la colère il y a quarante-six ans. L'Amertume a couru vers la porte. L'ange s'y tenait déjà.",
                  "Anteriormente, Papá dejó un voto que hizo con ira hace cuarenta y seis años. La Amargura corrió hacia la puerta. El ángel ya estaba en ella.")),
 ('n02', 'z7_b', ("Wednesday morning, I drove my father to Toledo. Mama in the front seat. Marcus in the back. Nobody talked for an hour.",
                  "Mercredi matin, j'ai conduit mon père à Toledo. Maman à l'avant. Marcus à l'arrière. Personne n'a parlé pendant une heure.",
                  "El miércoles en la mañana llevé a mi padre a Toledo. Mamá en el asiento de adelante. Marcus atrás. Nadie habló durante una hora.")),
 't0',
 ('n03', 'z7_c', ("Uncle Ray was so small in that bed. He looked at my father and said, Walter. I forged it. I signed your name. I needed the money, and I was too proud to ask you. I've carried it every day.",
                  "Oncle Ray était si petit dans ce lit. Il a regardé mon père et a dit : Walter. J'ai fait un faux. J'ai signé ton nom. J'avais besoin d'argent, et j'étais trop fier pour te le demander. Je l'ai porté chaque jour.",
                  "El tío Ray se veía tan pequeño en esa cama. Miró a mi padre y dijo: Walter. Lo falsifiqué. Firmé tu nombre. Necesitaba el dinero y era demasiado orgulloso para pedírtelo. Lo he cargado todos los días.")),
 ('n04', 'z7_d', ("Tonight in Cover to Cover we read Numbers thirty-one and thirty-two. Moses said something that sounds like a threat. It's really a mercy.",
                  "Ce soir dans Cover to Cover, nous lisons Nombres trente et un et trente-deux. Moïse a dit quelque chose qui ressemble à une menace. C'est en fait une grâce.",
                  "Esta noche en Cover to Cover leemos Números treinta y uno y treinta y dos. Moisés dijo algo que suena a amenaza. En realidad es una misericordia.")),
 ('n05', 'z7_d', V('Numbers 32:23')),
 ('n06', 'z7_e', ("Ray's sin found him out. Forty-six years late. And my father, who had cursed him, took his brother's hand and said, I forgive you, Ray. Forgive me too.",
                  "Le péché de Ray l'a atteint. Avec quarante-six ans de retard. Et mon père, qui l'avait maudit, a pris la main de son frère et a dit : Je te pardonne, Ray. Pardonne-moi aussi.",
                  "El pecado de Ray lo alcanzó. Cuarenta y seis años tarde. Y mi padre, que lo había maldecido, tomó la mano de su hermano y dijo: Te perdono, Ray. Perdóname tú también.")),
 ('n07', 'z7_f', ("In the unseen, a rope that ran from that hospice bed all the way back to Lillibridge snapped. And Bitterness had nowhere left to sleep.",
                  "Dans l'invisible, une corde qui allait de ce lit de soins palliatifs jusqu'à la rue Lillibridge s'est rompue. Et l'Amertume n'avait plus d'endroit où dormir.",
                  "En lo invisible, una soga que iba desde esa cama de cuidados paliativos hasta Lillibridge se rompió. Y la Amargura ya no tenía dónde dormir.")),
 ('h1', 'z7_z', ("Auntie Bisi heard the news and danced in her kitchen with a wooden spoon. She said, Two old brothers crying in Toledo. Tell me God is not a comedian.",
                 "Tantie Bisi a appris la nouvelle et a dansé dans sa cuisine avec une cuillère en bois. Elle a dit : Deux vieux frères qui pleurent à Toledo. Dis-moi que Dieu n'a pas le sens de l'humour.",
                 "La Tía Bisi oyó la noticia y bailó en su cocina con una cuchara de palo. Dijo: Dos hermanos viejitos llorando en Toledo. Dime que Dios no tiene sentido del humor.")),
 ('n08', 'z7_g', ("Uncle Ray went home to the Lord nine days later. Daddy sat in the front row. And in the spring, Mama's rose bush put out one green leaf.",
                  "Oncle Ray est parti auprès du Seigneur neuf jours plus tard. Papa était au premier rang. Et au printemps, le rosier de Maman a fait une feuille verte.",
                  "El tío Ray se fue con el Señor nueve días después. Papá se sentó en la primera fila. Y en la primavera, el rosal de Mamá sacó una hoja verde.")),
 ('n09', 'z7_h', ("Then Marcus said something I wasn't ready for. Mom, they're at my school too. And there's a lot more of them there.",
                  "Puis Marcus a dit quelque chose auquel je ne m'attendais pas. Maman, ils sont aussi dans mon lycée. Et là-bas, il y en a beaucoup plus.",
                  "Entonces Marcus dijo algo para lo que no estaba lista. Mamá, también están en mi escuela. Y allí hay muchos más.")),
 ('n10', 'z7_h', CTA(28)),
], {
 'z7_a': f"{ANGEL} standing in the open front doorway of an old brick bungalow in winter, light pouring in behind him" + UNSEEN,
 'z7_b': f"inside a car on a snowy Ohio highway, {NAOMI} driving, {WALTER} in the passenger seat looking out the window, {MARCUS} in the back seat, gray morning light" + MOD,
 'z7_c': f"{RAY} reaching out a trembling hand toward {WALTER} who stands beside the bed in his flat cap, a hospice room with soft window light" + MOD,
 'z7_d': "an aged Moses speaking firmly to the leaders of the tribes of Reuben and Gad beside their flocks east of the Jordan river" + BIB,
 'z7_e': f"close-up of two elderly Black brothers' hands clasped together on a quilt, {WALTER} bending over the bed with tears, hospice room" + MOD,
 'z7_f': "a long dark rope stretched across a winter landscape snapping apart in a burst of golden light" + UNSEEN,
 'z7_g': f"a rose bush tied to a wooden stake in a sunny spring backyard with one bright green leaf, {PEARL} and {WALTER} standing together behind it holding hands" + MOD,
 'z7_h': f"{MARCUS} sitting on the edge of his bed at night with a serious face, speaking to his mother in the doorway" + MOD,
 'z7_z': f"{BISI} dancing joyfully in a bright kitchen waving a wooden spoon in the air, eyes closed, laughing" + FUNNY,
})

for k, d in E.items():
    d['motion'] = {s: ('the figures shift slowly, smoke and light drift' if ('unseen spiritual realm' in p) else
                       'subtle natural movement, people breathe and blink, slow gentle camera push in') for s, p in d['shots'].items()}

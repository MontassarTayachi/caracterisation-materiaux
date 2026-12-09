import math
from common import S, EX, Q, write, keys

# ---- calculs de contrôle (constantes du slide 5) ----
h, m, e = 6.63e-34, 9.11e-31, 1.602e-19
def vl(EkeV):
    E = EkeV * 1e3 * e
    v = math.sqrt(2 * E / m); return v / 1e3, h / (m * v) * 1e10
for E, v_, l_ in ((10, 59300, 0.123), (50, 132600, 0.055), (100, 187500, 0.039)):
    v, l = vl(E); assert abs(v - v_) / v_ < 0.003 and abs(l - l_) < 0.001, (E, v, l)
assert abs(1e-2 / 200000 - 50e-9) < 1e-12          # 1 cm à ×200 000 = 50 nm
assert abs(0.30 / 100e-6 - 3000) < 1e-6
# angle de demi-ouverture et profondeur de champ (ordre de grandeur, ajout IA) : D ≈ 0,2 mm / (α·G)
alpha = 5e-3; G = 1000
assert abs(0.2e-3 / (alpha * G) * 1e6 - 40) < 0.1   # 40 µm
# Cu (29) clair, Ti (22) plus sombre : η ≈ -0,0254 + 0,016 Z - 1,86e-4 Z² + 8,3e-7 Z³ (Reuter, ajout IA)
eta = lambda Z: -0.0254 + 0.016 * Z - 1.86e-4 * Z**2 + 8.3e-7 * Z**3
assert eta(29) > eta(22) and abs(eta(29) - 0.30) < 0.01 and abs(eta(22) - 0.25) < 0.01

RKO = lambda A, Z, r, E=20: 0.0276 * A * E**1.67 / (Z**0.89 * r)
assert abs(RKO(55.85, 26, 7.87) - 1.60) < 0.01 and abs(RKO(26.98, 13, 2.70) - 4.19) < 0.01 and abs(RKO(196.97, 79, 19.3) - 0.86) < 0.01
M = "MEB"
L = lambda n: f"#/cours/ch04/{n}"
slides = {}
slides["meb:1"] = S("Page de titre : Microscopie Électronique à Balayage",
    "Titre du cours sur le **MEB** (M. Chérif). Le MEB est l'outil d'**observation** le plus courant en science des matériaux ; il devient aussi un outil d'**analyse** quand on lui ajoute un détecteur de rayons X (EDX).",
    definitions=[("MEB / SEM", "Microscope Électronique à Balayage / Scanning Electron Microscope.")],
    liens=["Les signaux utilisés par le MEB sont expliqués au [chapitre 3](#/cours/ch03)."])
slides["meb:2"] = S("Les microscopies de caractérisation",
    "Quatre familles de microscopes : **microscopie optique**, **MEB** (électronique à balayage), **MET** (électronique en transmission) et **AFM** (à force atomique). Ce cours détaille le MEB.",
    definitions=[("MET / TEM", "microscope électronique en transmission (lame mince)."), ("AFM", "Atomic Force Microscopy : une pointe palpe la surface.")],
    alertes=["L'AFM est cité ici mais n'est détaillé dans aucun support du dossier."],
    liens=["Échelles des microscopes : [chapitre 2, slide 5](#/cours/ch02/5)."])
slides["meb:3"] = S("Différentes techniques d'observation et leurs échelles",
    "Chaque outil a un **pouvoir séparateur** (plus petite distance distinguée) :\n- **œil** : 0,1 mm ;\n- **microscope optique** : de l'ordre de 0,1 à 0,2 µm (limité par la longueur d'onde de la lumière) ;\n- **MEB** : environ **1 nm** (les meilleurs) ;\n- **MET** : résolution **atomique** (< 0,1 nm).",
    alertes=["Dans le texte du PDF, le pouvoir séparateur du microscope optique apparaît comme « 0,1 m » : l'unité (probablement µm) a été perdue à l'export. Le slide 8 donne 0,2 à 0,4 µm."],
    definitions=[("Pouvoir séparateur", "plus petite distance entre deux points vus séparés (= résolution).")],
    exemple=EX("Combien de fois le MEB (1 nm) est-il plus résolu que l'œil (0,1 mm) ?", ["0,1 mm = 10⁻⁴ m ; 1 nm = 10⁻⁹ m.", "Rapport : 10⁻⁴/10⁻⁹ = 10⁵."], "100 000 fois.", "ajout IA"),
    pieges=["Confondre grandissement et résolution : agrandir une image floue n'ajoute pas de détails."],
    liens=["Résolution de l'œil : [chapitre 2, slide 11](#/cours/ch02/11)."])
slides["meb:4"] = S("Application de la dualité onde-corpuscule aux électrons",
    "On égale la quantité de mouvement classique $p = mv$ et quantique $p = \\hbar k = h/\\lambda$ : d'où $\\lambda = h/(mv)$.\n"
    "Pour des électrons : $E = \\tfrac12 mv^2$, donc $v = \\sqrt{2E/m}$.\n**Plus E augmente, plus v augmente et plus λ diminue** : la résolution d'un microscope électronique s'améliore quand on augmente la tension.",
    formules=[("\\lambda = \\frac{h}{mv} \\qquad v = \\sqrt{\\frac{2E}{m}}", ["λ : longueur d'onde (m)", "h = 6,63·10⁻³⁴ J·s", "m = 9,11·10⁻³¹ kg", "v : vitesse (m/s)", "E : énergie cinétique (J)"])],
    exemple=EX("Calculer λ pour E = 10 keV.", ["E = 10⁴ × 1,602·10⁻¹⁹ = 1,602·10⁻¹⁵ J.", "v = √(2E/m) = √(2 × 1,602·10⁻¹⁵ / 9,11·10⁻³¹) = 5,93·10⁷ m/s.", "λ = h/(mv) = 6,63·10⁻³⁴ / (9,11·10⁻³¹ × 5,93·10⁷) = 1,23·10⁻¹¹ m."],
        "λ = 0,123 Å (valeur du slide 5).", "TD1, exercice 2 (vérifié avec Python)"),
    pieges=["Oublier de convertir les keV en joules."],
    td=["td1-ex2"], liens=["Même calcul en détail : [chapitre 1, slide 19](#/cours/ch01/13)."])
slides["meb:5"] = S("Vitesse et longueur d'onde des électrons : tableau",
    "Application numérique ($h$ = 6,63·10⁻³⁴ J·s ; $m_e$ = 9,11·10⁻³¹ kg) :\n- **10 keV** : v = 59 300 km/s ; λ = 0,123 Å ;\n- **50 keV** : v = 132 600 km/s ; λ = 0,055 Å ;\n- **100 keV** : v = 187 500 km/s ; λ = 0,039 Å.\n"
    "En **MET**, E est de l'ordre de **100 keV** : λ est plus petite, donc la **résolution est encore meilleure qu'au MEB**.",
    alertes=["Ces valeurs sont **non relativistes**. À 100 keV, la correction relativiste réduit v à environ 164 400 km/s et λ à 0,037 Å (voir le chapitre 1, slide 19). Le slide ne le précise pas."],
    exemple=EX("Vérifier la ligne 100 keV.", ["E = 10⁵ × 1,602·10⁻¹⁹ = 1,602·10⁻¹⁴ J.", "v = √(2E/m) = 1,875·10⁸ m/s = 187 500 km/s.", "λ = h/(mv) = 3,88·10⁻¹² m = 0,039 Å."],
        "Valeurs du slide retrouvées (calcul Python).", "MEB slide 5 (vérification ajout IA)"),
    pieges=["Oublier qu'à 100 keV la vitesse est déjà 0,6 c : le calcul classique n'est plus exact."],
    td=["td1-ex2"], liens=["Correction relativiste : [chapitre 1, slide 19](#/cours/ch01/13)."])
slides["meb:6"] = S("MET et MEB : deux microscopes électroniques",
    "**MET** (transmission) : échantillons **minces (< 100 nm)**, grandissement élevé jusqu'à la **résolution atomique**, outil de recherche, **cher (> 500 k€)**.\n"
    "**MEB** (balayage) : échantillons **épais** (massifs), grandissement intermédiaire (**jusqu'à 2 nm** de résolution), **usage courant**, abordable (**200 à 300 k€**).",
    exemple=EX("On veut observer la surface de rupture d'une éprouvette de traction en acier. MEB ou MET ?",
        ["L'éprouvette est épaisse : impossible de la traverser.", "On veut le relief de la surface : c'est le rôle du MEB."], "MEB.", "ajout IA"),
    pieges=["Croire que le MET observe des échantillons massifs : il faut une lame mince."],
    liens=["Cible mince et MET : [chapitre 3, slide 22](#/cours/ch03/9)."])
slides["meb:7"] = S("Historique de la microscopie électronique",
    "- **Années 30** : premiers travaux sur le **MET** en Allemagne.\n- **Années 50** : **microanalyse X (EDX)**, Raymond **Castaing** en France (microsonde).\n- **Années 60** : premier **MEB commercial** (Cambridge).",
    ajout_ia="La thèse de Castaing (1951) a fondé la microanalyse quantitative par sonde électronique : c'est l'EPMA du chapitre 5.",
    liens=["EPMA : [chapitre 5](#/cours/ch05)."])
slides["meb:8"] = S("MEB contre microscope optique",
    "**MEB** : résolution **jusqu'à 2 nm** ; **vide nécessaire** ; **profondeur de champ élevée** ; association possible avec l'**analyse chimique (EDX)** ; **préparation spéciale** pour les **matériaux non conducteurs**.\n"
    "**Microscope optique** : résolution **0,2 à 0,4 µm** ; **pas de vide** ; **faible coût**.\n"
    "Le MEB est donc un moyen d'**observation** et d'**analyse**.",
    alertes=["Le slide développe EDX en « Electron Dispersive Energy ». Le nom usuel est **Energy Dispersive X-ray spectroscopy** (spectrométrie X à dispersion d'énergie)."],
    ajout_ia="Pourquoi une préparation pour les isolants : les électrons s'accumulent à la surface (charge) et déforment l'image. On dépose une fine couche conductrice (or, carbone) ou on travaille à basse tension.",
    definitions=[("Métallisation", "dépôt d'une couche conductrice de quelques nm (Au, C) sur un isolant avant observation (ajout IA).")],
    exemple=EX("Un échantillon de céramique (alumine, isolante) donne une image qui « brille » et dérive. Pourquoi, et que faire ?",
        ["L'alumine ne conduit pas : les électrons du faisceau s'accumulent (effet de charge).", "Solution : métalliser (carbone si on fait de l'EDX, or sinon) ou baisser la tension."], "Effet de charge ; métalliser l'échantillon.", "ajout IA"),
    pieges=["Oublier le vide : un échantillon humide ou qui dégaze pose problème au MEB classique."],
    liens=["EDX : [chapitre 5](#/cours/ch05)."])
slides["meb:9"] = S("La profondeur de champ du MEB",
    "Image MEB d'un échantillon très **en relief** (débris, échelle 100 µm) : tout est **net**, du premier plan au fond. C'est la grande **profondeur de champ** du MEB, bien supérieure à celle du microscope optique. Le slide contenait aussi une vidéo (« Qtrela~1.mov ») non disponible ici.",
    ajout_ia="Ordre de grandeur (ajout IA) : la profondeur de champ vaut environ D ≈ 0,2 mm/(α·G), où α est le demi-angle d'ouverture du faisceau (quelques mrad) et G le grandissement. Avec α = 5 mrad et G = 1000 : D ≈ 40 µm, contre moins de 1 µm en optique au même grandissement.",
    formules=[("D \\approx \\frac{0{,}2\\ \\text{mm}}{\\alpha\\,G}", ["D : profondeur de champ (m)", "α : demi-angle d'ouverture du faisceau (rad)", "G : grandissement", "formule d'ordre de grandeur, ajout IA"])],
    exemple=EX("Calculer la profondeur de champ pour α = 5 mrad et G = 1000.", ["D ≈ 0,2·10⁻³ / (5·10⁻³ × 1000) = 4·10⁻⁵ m."], "≈ 40 µm.", "ajout IA (calcul vérifié avec Python)"),
    pieges=["Confondre profondeur de champ (zone nette) et résolution (finesse des détails)."],
    liens=[f"La distance de travail change la profondeur de champ : [slide 25]({L(25)})."])
slides["meb:10"] = S("Principe de fonctionnement du MEB",
    "La colonne du MEB, de haut en bas :\n- **canon à électrons** : produit un faisceau d'électrons accélérés sous **quelques kV à quelques dizaines de kV** ;\n- **lentilles condenseurs** : **réduisent le diamètre** du faisceau ;\n"
    "- **bobines (lentilles) de balayage** : déplacent le faisceau dans le plan horizontal, ligne par ligne, pour former une **image 2D** ;\n- **détecteurs** : captent le **signal**, c'est-à-dire les **particules secondaires réémises** par l'échantillon.",
    definitions=[("Sonde électronique", "faisceau d'électrons focalisé sur l'échantillon (diamètre de 1 nm à 1 µm).")],
    exemple=EX("Dans quel ordre l'électron rencontre-t-il : bobines de balayage, canon, échantillon, condenseurs ?", ["Il est émis par le **canon**.", "Il est focalisé par les **condenseurs**.", "Il est dévié par les **bobines de balayage**.", "Il frappe l'**échantillon**."],
        "Canon → condenseurs → bobines de balayage → échantillon.", "ajout IA"),
    pieges=["Croire que le MEB forme l'image avec une lentille comme un microscope optique : l'image est reconstruite point par point (balayage)."],
    liens=[f"Formation de l'image : [slide 11]({L(11)})."])
slides["meb:11"] = S("Obtention d'une image par balayage",
    "La **microsonde électronique balaie l'objet en lignes et en colonnes**. En même temps, l'écran (tube de visualisation) est **balayé de façon synchrone**.\n"
    "À chaque position du faisceau, le signal détecté (nombre d'électrons secondaires, par exemple) fixe la **luminosité du point correspondant** sur l'écran. L'image se construit donc point par point.",
    ajout_ia="Analogie : comme une ancienne télévision qui « peint » l'image ligne par ligne. Plus le signal est fort à un endroit, plus le pixel correspondant est clair.",
    exemple=EX("Une image de 1024 × 768 pixels est acquise en 30 s. Combien de temps le faisceau reste-t-il sur chaque point ?", ["Nombre de pixels : 1024 × 768 = 786 432.", "Temps par pixel : 30/786 432 = 3,8·10⁻⁵ s."], "≈ 38 µs par pixel.", "ajout IA"),
    pieges=["Oublier qu'un balayage plus lent donne une image moins bruitée (plus de coups par pixel)."],
    liens=[f"Modes de balayage : [slide 29]({L(29)})."])
slides["meb:12"] = S("Observations et analyses sous vide",
    "Le MEB fonctionne **sous vide** :\n- **vide primaire** : 10⁻¹ à 10⁻³ Torr ;\n- **vide secondaire** : 10⁻⁴ à 10⁻⁸ Torr.",
    ajout_ia="Pourquoi le vide : sinon les électrons seraient diffusés par les molécules d'air avant d'atteindre l'échantillon, et le filament chaud s'oxyderait. 1 Torr ≈ 133 Pa.",
    definitions=[("Torr", "unité de pression : 1 Torr = 1 mmHg ≈ 133 Pa ; 760 Torr = 1 atm.")],
    exemple=EX("Convertir 10⁻⁶ Torr en pascals.", ["1 Torr ≈ 133 Pa.", "10⁻⁶ × 133 = 1,33·10⁻⁴ Pa."], "≈ 1,3·10⁻⁴ Pa (vide secondaire).", "ajout IA"),
    pieges=["Confondre vide primaire (pression plus haute) et secondaire (pression plus basse)."],
    liens=[f"Le canon FEG demande un vide encore meilleur : [slide 18]({L(18)})."])
slides["meb:13"] = S("Le canon à électrons : trois types de source",
    "Trois sources d'électrons :\n- **filament de tungstène** (W) ;\n- **filament LaB₆** (hexaborure de lanthane) ;\n- **canon à effet de champ : FEG** (*field emission gun*).",
    liens=[f"Comparaison chiffrée : [slide 18]({L(18)})."])
slides["meb:14"] = S("Filament de tungstène : canon thermo-ionique",
    "Le canon **thermo-ionique** a **3 électrodes** : un **filament** chauffé (qui émet des électrons par effet thermique), le **Wehnelt** (grille), et l'**anode** (qui accélère).\n"
    "Les thermoélectrons sont **focalisés en un point** grâce au Wehnelt : ce point de section minimale s'appelle le **crossover**. Il sert de source pour la suite de la colonne. (Vidéo « Electr~1.mov » non disponible ici.)",
    definitions=[("Émission thermo-ionique", "électrons émis par un métal chauffé (≈ 2700 K pour W)."), ("Wehnelt", "électrode légèrement négative qui entoure le filament et focalise les électrons."), ("Crossover", "zone où le faisceau a sa plus petite section, à la sortie du canon.")],
    pieges=["Confondre le Wehnelt (focalise) et l'anode (accélère)."],
    liens=[f"Photo du filament : [slide 15]({L(15)})."])
slides["meb:15"] = S("Photo d'un filament de tungstène",
    "Image MEB d'un **filament de tungstène** en forme d'épingle (« V ») ; en encart, la pointe recourbée. C'est la pointe chauffée qui émet les électrons.",
    pieges=["Le filament W a une durée de vie courte (30-100 h) : il faut le changer régulièrement."], liens=[f"[Slide 18]({L(18)})."])
slides["meb:16"] = S("Filaments LaB₆ et pointe FEG",
    "À gauche, un **cristal de LaB₆** taillé en pointe (monté sur son support) ; à droite, une **pointe FEG** très fine (rayon de courbure de l'ordre de 100 nm, ajout IA).\n"
    "Plus la source est petite et brillante, plus on peut obtenir une sonde fine et intense, donc une meilleure résolution.",
    definitions=[("LaB₆", "hexaborure de lanthane : émet plus facilement que W (travail de sortie plus faible), à 1800 K.")], liens=[f"[Slide 18]({L(18)})."])
slides["meb:17"] = S("Canon à émission de champ (FEG)",
    "Dans un **FEG**, un **champ électrique très intense** à la pointe très fine arrache les électrons (effet tunnel), sans (ou avec peu de) chauffage. (Slide vidéo « Electr~1.mov », non disponible ici.)",
    ajout_ia="FEG froid : émission à température ambiante ; FEG Schottky (thermique) : pointe chauffée à 1800 K, plus stable. Le FEG demande un ultravide.",
    definitions=[("Émission de champ", "extraction d'électrons par un fort champ électrique (≈ 10⁹ V/m) à une pointe fine.")], liens=[f"[Slide 18]({L(18)})."])
slides["meb:18"] = S("Comparaison des différents filaments",
    "Tableau à connaître (W / LaB₆ / FEG froid / FEG Schottky / FEG thermique) :\n- **température** : 2700 K / 1800 K / ambiante / 1800 K / 1800 K ;\n- **durée de vie** : 30-100 h / 400-1000 h / > 1000 h / > 1800 h / > 1800 h ;\n"
    "- **stabilité** : 1 % / 1-2 % / 5 % / 2 % / 5 % ;\n- **taille de source** : 30-100 µm / 5-50 µm / < 5 nm / 15-30 nm / < 5 nm ;\n- **brillance** : 10⁵ / 10⁶ / 10⁸ / 10⁸ / 10⁸ ;\n"
    "- **résolution** : faible / intermédiaire / haute / bonne / haute ;\n- **coût** : 10 € / 1000 € / 1500 € / 3000 € / 2000 €.\n"
    "Bilan : le **FEG** a une source minuscule et une brillance 1000 fois plus grande que W, donc la **meilleure résolution** ; le **W** est bon marché mais peu résolu.",
    definitions=[("Brillance", "densité de courant par unité d'angle solide (A·cm⁻²·sr⁻¹) : plus elle est grande, plus la sonde peut être fine et intense.")],
    exemple=EX("Combien de fois la brillance d'un FEG est-elle plus grande que celle d'un filament W ? et la taille de source plus petite (W 30 µm, FEG 5 nm) ?",
        ["Brillance : 10⁸/10⁵ = 1000.", "Taille : 30 µm / 5 nm = 30·10⁻⁶ / 5·10⁻⁹ = 6000."], "Brillance ×1000 ; source ≈ 6000 fois plus petite.", "ajout IA (d'après le tableau)"),
    pieges=["Croire que le FEG froid est le plus stable : sa stabilité (5 %) est moins bonne que celle de W (1 %)."],
    liens=[f"Taille du crossover : [slide 20]({L(20)})."])
slides["meb:19"] = S("La colonne du MEB",
    "Vue 3D de la **colonne** : canon en haut, lentilles, puis chambre objet (avec l'échantillon) en bas. (Vidéo « Sem.mov » non disponible ici.)", liens=[f"[Slide 10]({L(10)})."])
slides["meb:20"] = S("Optiques électroniques : lentilles électromagnétiques",
    "Les **lentilles électromagnétiques** (bobines) servent à **« dégrossir » le faisceau**, c'est-à-dire à **réduire son diamètre**.\n- Taille initiale au crossover : **≈ 10 µm** (thermo-ionique) et **≈ 2 nm** (FEG).\n"
    "- Taille finale du spot sur l'échantillon : **aussi fine que possible** (de **1 nm à 1 µm** selon le courant).",
    exemple=EX("Un crossover de 10 µm doit donner une sonde de 5 nm. Quel facteur de réduction global faut-il ?", ["10 µm / 5 nm = 10⁻⁵ / 5·10⁻⁹ = 2000."], "Réduction ×2000 (répartie sur les condenseurs et l'objectif).", "ajout IA"),
    pieges=["Croire que les lentilles agrandissent l'image comme en optique : ici elles **réduisent** la sonde."], liens=[f"[Slide 22]({L(22)})."])
slides["meb:21"] = S("Lentille électromagnétique : trajectoire en spirale",
    "Le champ magnétique **B** d'une lentille a deux composantes : **$B_L$** (longitudinale, le long de l'axe) et **$B_R$** (radiale). Un électron **hors de l'axe** subit une force qui le ramène vers l'axe et le fait **tourner en spirale**. Seuls les électrons sur l'axe ne sont pas déviés.",
    ajout_ia="C'est la force de Lorentz $\\vec F = -e\\,\\vec v \\wedge \\vec B$ : perpendiculaire à la vitesse, elle courbe la trajectoire sans changer l'énergie.",
    formules=[("\\vec F = -e\\,\\vec v \\wedge \\vec B", ["F : force (N)", "e = 1,602·10⁻¹⁹ C", "v : vitesse (m/s)", "B : champ magnétique (T)", "ajout IA"])], liens=[f"[Slide 22]({L(22)})."])
slides["meb:22"] = S("Lentilles condenseurs et lentille objectif",
    "La **lentille objectif** (celle qui forme la sonde) contrôle la **position z du crossover** de la sonde, c'est-à-dire la **mise au point** (focalisation) sur l'échantillon.\nUn MEB contient en général **1 à 3 lentilles condenseurs**.",
    pieges=["Confondre condenseur (réduit la taille, règle le courant) et objectif (mise au point)."], liens=[f"[Slide 23]({L(23)})."])
slides["meb:23"] = S("Le diaphragme final",
    "**Rôle** : **diminuer la taille finale de la sonde** (il coupe les électrons trop inclinés, qui seraient mal focalisés).\n- **Diaphragme réel** : au-dessus de la lentille objectif.\n- **Diaphragme virtuel** : entre la dernière lentille condenseur et l'objectif, de **10 à 50 µm**.",
    ajout_ia="Un petit diaphragme réduit aussi l'angle α : meilleure profondeur de champ et moins d'aberrations, mais moins de courant (image plus bruitée).", liens=[f"[Slide 25]({L(25)})."])
slides["meb:24"] = S("Balayage du faisceau et grandissement",
    "Les **bobines de déflexion** (de balayage) sont **au-dessus de la lentille objectif** et **sous le diaphragme virtuel**. Elles font **balayer le faisceau sur une surface rectangulaire** de l'échantillon.\n"
    "**La taille de la zone balayée définit le grandissement** : plus la zone est petite, plus le grandissement est grand.",
    exemple=EX("On réduit la zone balayée de 100 µm à 10 µm, l'écran restant identique. Que devient le grandissement ?", ["G = largeur de l'écran / largeur balayée.", "Largeur balayée divisée par 10 → G multiplié par 10."], "G est multiplié par 10.", "ajout IA"),
    pieges=["Croire que le grandissement vient des lentilles : au MEB il vient du **balayage**."], liens=[f"Définition chiffrée : [slide 26]({L(26)})."])
slides["meb:25"] = S("Distance de travail (WD)",
    "Augmenter la **distance de travail** (*working distance*, WD : distance entre l'objectif et l'échantillon) donne une **plus grande profondeur de champ** (l'angle α du faisceau diminue), mais **fait perdre en résolution** car les **aberrations sphériques** augmentent ($C_s$ augmente avec la distance focale), surtout visible aux forts grandissements.\n"
    "Exemple : 5 kV, ×540, WD = 10, 20 et 38 mm : le ressort reste de plus en plus net sur toute sa profondeur.",
    definitions=[("Distance de travail (WD)", "distance entre la lentille objectif et la surface de l'échantillon."), ("Aberration sphérique ($C_s$)", "les électrons loin de l'axe sont focalisés plus près que ceux de l'axe : la sonde s'élargit.")],
    exemple=EX("On veut photographier une vis entière (relief de plusieurs mm) à faible grandissement. Petite ou grande WD ?", ["Le relief est important : il faut une grande profondeur de champ.", "Faible grandissement : la perte de résolution est peu visible."], "Grande WD.", "ajout IA"),
    pieges=["Croire que grande WD = meilleure image en tout : la résolution diminue."], liens=[f"Profondeur de champ : [slide 9]({L(9)})."])
slides["meb:26"] = S("Grandissement : définition",
    "**Grandissement** = longueur d'une ligne **sur l'image** / longueur de la **zone balayée sur l'échantillon**.\n"
    "Grandissements typiques (écran 17 pouces) : de **10 à 200 000**. À 200 000, **1 cm sur l'écran = 50 nm sur l'échantillon**.",
    formules=[("G = \\frac{L_{\\text{écran}}}{L_{\\text{balayée}}}", ["G : grandissement (sans unité)", "L : longueurs (même unité)"])],
    exemple=EX("Un écran de 30 cm de large affiche une zone balayée de 100 µm. Quel est G ? Quel G faut-il pour voir 50 nm sur 1 cm ?", ["G = 0,30 / 100·10⁻⁶ = 3000.", "G = 10⁻² / 50·10⁻⁹ = 200 000."], "G = 3000 ; G = 200 000 (valeur maximale du slide).", "ajout IA (vérifié avec Python)"),
    pieges=["Oublier de mettre les deux longueurs dans la même unité.", "Croire qu'un grandissement de 200 000 garantit une résolution de 0,5 nm : la résolution dépend de la sonde."],
    td=["meb-ex2"], liens=[f"Effets de la tension et du courant : [slides 27-28]({L(27)})."])
slides["meb:27"] = S("Grandissement et tension d'accélération",
    "- **À fort grandissement** (×36 000), **augmenter la tension d'accélération** (5 → 25 kV) **améliore la résolution** (netteté de l'image).\n"
    "- **À faible grandissement** (×1 400), **diminuer la tension** (25 → 5 kV) **améliore le contraste des détails de surface**.",
    ajout_ia="Explication : à haute tension, la sonde est plus fine (λ plus petite, moins d'aberrations chromatiques) ; mais les électrons pénètrent plus profondément, et les signaux viennent de plus loin sous la surface, ce qui « efface » les fins détails de surface. À basse tension, la poire est petite et proche de la surface.",
    exemple=EX("On veut voir une fine couche organique déposée sur un métal. Haute ou basse tension ?", ["Le détail est **en surface** et fin.", "Basse tension : poire petite, signal venant de la surface."], "Basse tension (≈ 1-5 kV).", "ajout IA"),
    pieges=["Croire qu'une tension plus haute est toujours meilleure."], td=["meb-ex2"], liens=[f"Poire d'interaction : [slide 33]({L(33)})."])
slides["meb:28"] = S("Grandissement et courant de sonde",
    "**Diminuer le courant de sonde** (1 nA → 0,1 nA → 10 pA) **améliore la résolution** (netteté) et **évite de dégrader l'échantillon**, mais l'**image devient plus granuleuse** car la **statistique de mesure est moins bonne** (moins d'électrons détectés par point). Exemple à 10 kV, ×5400.",
    exemple=EX("À 10 pA pendant 40 µs par pixel, combien d'électrons primaires frappent chaque point ?", ["I = 10⁻¹¹ A ; nombre d'électrons/s = 10⁻¹¹/1,602·10⁻¹⁹ = 6,2·10⁷.", "En 40 µs : 6,2·10⁷ × 4·10⁻⁵ ≈ 2500 électrons.", "Bruit relatif ≈ 1/√2500 = 2 % (et plus encore sur le signal détecté)."],
        "≈ 2500 électrons par pixel : image granuleuse.", "ajout IA"),
    pieges=["Confondre courant de sonde (nombre d'électrons) et tension (énergie des électrons)."], liens=[f"[Slide 27]({L(27)})."])
slides["meb:29"] = S("Modes de balayage",
    "Deux modes illustrés (vidéos « Area.mov » et « Line.mov ») :\n- **balayage de surface** (*area*) : le faisceau parcourt toute une zone → **image** ;\n- **balayage en ligne** (*line*) : le faisceau parcourt une seule ligne → **profil** du signal le long de cette ligne.",
    ajout_ia="Il existe aussi le mode **ponctuel** (faisceau fixe) : on l'utilise pour un spectre EDX en un point.", liens=["Profils et cartographies X : [chapitre 5](#/cours/ch05)."])
slides["meb:30"] = S("Illustration : un disque compact",
    "Un CD observé à grandissement croissant (barres d'échelle 20 µm, 5 µm, 1 µm) : on voit les **creux (« pits »)** qui codent l'information. Le relief apparaît nettement grâce aux électrons secondaires.",
    exemple=EX("Sur l'image à 5 µm, environ 6 pits occupent 10 µm dans une ligne. Quelle est leur période ?", ["Période ≈ 10 µm / 6 ≈ 1,7 µm."], "≈ 1,6-1,7 µm (la piste d'un CD est espacée de 1,6 µm, ajout IA).", "ajout IA (lecture approximative de l'image)"),
    liens=[f"Grandissement : [slide 26]({L(26)})."])
slides["meb:31"] = S("Interaction électrons-échantillon : les signaux",
    "Le faisceau produit plusieurs signaux :\n- **es** : électrons **secondaires** ;\n- **er** : électrons **rétrodiffusés** ;\n- **eA** : électrons **Auger** ;\n- **ed** : électrons **diffusés** (élastiques ou inélastiques, cible mince) ;\n- **ea** : électrons **absorbés** ;\n- **photons X** ;\n- **L** : **lumière** (cathodoluminescence).",
    definitions=[("Cathodoluminescence", "lumière émise par certains matériaux (semi-conducteurs, minéraux) sous le faisceau d'électrons.")],
    pieges=["Oublier les électrons absorbés (courant absorbé), qui peuvent aussi former une image."], td=["meb-ex1"], liens=["Carte des signaux : [chapitre 3, slide 21](#/cours/ch03/8)."])
slides["meb:32"] = S("Interactions électrons-échantillon (animation)",
    "Animation (« Invol.mov », non disponible ici) montrant le faisceau qui pénètre dans l'échantillon et la poire d'interaction qui se forme.", liens=[f"[Slide 33]({L(33)})."])
slides["meb:33"] = S("La poire d'interaction",
    "La **poire d'interaction** est le volume où les électrons perdent leur énergie. Selon la profondeur, on en extrait : électrons **Auger** (tout en haut), **secondaires**, **rétrodiffusés**, **X caractéristiques**, **X continus**, **X de fluorescence** (tout en bas), et la **cathodoluminescence**.\n"
    "- **Résolution de l'image** : fonction du diamètre de la poire, **meilleure avec les ES qu'avec les ERD**.\n- **Diamètre et hauteur** : fonction de **Z** et de **V** (tension).\n- Dimensions typiques : d'une fraction de µm à quelques µm.",
    alertes=["Le slide dit « poire d'autant plus petite que Z faible ». En général c'est **l'inverse** : la pénétration **diminue quand Z augmente** (les noyaux lourds arrêtent et dévient plus vite les électrons). Par exemple, à 20 kV, la profondeur est d'environ 4,2 µm dans l'aluminium et d'environ 0,9 µm dans l'or (formule de Kanaya-Okayama, ajout IA). À confirmer avec le professeur."],
    ajout_ia="La poire grossit quand la tension **augmente** (environ comme $E_0^{1,67}$) et quand **Z diminue** ou que la masse volumique diminue.",
    formules=[("R_{KO}(\\mu\\text{m}) = \\frac{0{,}0276\\,A\\,E_0^{1{,}67}}{Z^{0{,}89}\\,\\rho}", ["R : profondeur de pénétration (µm)", "A : masse molaire (g/mol)", "$E_0$ : énergie (keV)", "ρ : masse volumique (g/cm³)", "formule de Kanaya-Okayama, ajout IA"])],
    exemple=EX("Profondeur de pénétration à 20 keV dans le fer (A = 55,85 ; Z = 26 ; ρ = 7,87) ?",
        ["$E_0^{1,67}$ = 20^1,67 = 148,8.", "$Z^{0,89}$ = 26^0,89 = 18,2.", "R = 0,0276 × 55,85 × 148,8 / (18,2 × 7,87) = 1,60 µm."],
        "R ≈ 1,6 µm (Al : 4,2 µm ; Au : 0,9 µm).", "ajout IA (calcul vérifié avec Python)"),
    pieges=["Confondre la taille de la sonde (nm) et celle de la poire (µm)."], td=["meb-ex1"], liens=["Résolutions par signal : [chapitre 3, slide 30](#/cours/ch03/17)."])
slides["meb:34"] = S("Images en électrons secondaires : énergie et profondeur d'échappement",
    "Le spectre des électrons émis montre un pic de **secondaires (SE)** à basse énergie (**la plupart entre 0 et 5 eV**, et tous sous 50 eV) et un pic de **rétrodiffusés (BSE)** près de l'énergie incidente.\n"
    "Seuls les ES créés dans la **profondeur d'échappement** (le haut de la poire, quelques nm) sortent. D'où : **résolution des images ES ≈ taille de la sonde électronique**.",
    exemple=EX("Pourquoi une sonde de 2 nm donne-t-elle une image ES d'environ 2 nm de résolution, alors que la poire fait 1 µm ?",
        ["Les ES ne s'échappent que des premiers nm, là où le faisceau n'a pas encore eu le temps de s'élargir.", "La zone d'émission utile a donc presque la taille de la sonde."], "Résolution ≈ taille de la sonde.", "ajout IA"),
    pieges=["Croire que la résolution ES vaut la taille de la poire (c'est vrai pour l'analyse X, pas pour les ES)."], td=["meb-ex1"], liens=["Libre parcours moyen : [chapitre 3, slide 28](#/cours/ch03/15)."])
slides["meb:35"] = S("Contraste en électrons secondaires",
    "Le **contraste** d'une image ES vient de la **variation du nombre d'électrons émis** par la surface. Il dépend de l'**angle d'incidence** (relief), de la **chimie**…\n"
    "Les schémas montrent : le détecteur (grille à +250 V) qui attire les ES, et l'effet de l'angle θ : quand la surface est inclinée, la longueur de trajet du faisceau dans la zone d'échappement augmente, donc plus d'ES sortent.",
    formules=[("\\delta(\\theta) \\approx \\frac{\\delta_0}{\\cos\\theta}", ["δ : rendement en électrons secondaires", "θ : angle entre le faisceau et la normale à la surface", "loi d'ordre de grandeur, ajout IA"])],
    exemple=EX("Une face de cristal fait 45° avec le faisceau. Rapport du signal ES par rapport à une face plane ?", ["1/cos 45° = 1/0,707 = 1,41."], "≈ 1,4 fois plus de signal : la face inclinée est plus claire.", "ajout IA"),
    pieges=["Oublier que le contraste ES dépend aussi de la position du détecteur (ombrage)."], td=["meb-ex2"], liens=[f"Les 4 effets de contraste : [slide 48]({L(48)})."])
slides["meb:36"] = S("Électrons secondaires (animation)", "Animation (« Sec.mov », non disponible ici) : les électrons secondaires émis près de la surface sont attirés vers le détecteur.", liens=[f"[Slide 37]({L(37)})."])
slides["meb:37"] = S("Détecteur d'électrons secondaires : Everhart-Thornley",
    "Le détecteur habituel des ES est le **détecteur Everhart-Thornley** : une **grille** polarisée positivement attire les ES ; ils sont ensuite accélérés (≈ 10 kV) vers un **scintillateur** qui les transforme en lumière ; un **photomultiplicateur** amplifie cette lumière en signal électrique.",
    definitions=[("Scintillateur", "matériau qui émet de la lumière quand il est frappé par un électron."), ("Photomultiplicateur", "tube qui transforme un faible signal lumineux en un courant électrique amplifié.")],
    pieges=["Croire que le détecteur ET ne voit que les ES : il reçoit aussi un peu de rétrodiffusés qui arrivent en ligne droite."], liens=[f"Modes d'imagerie : [slide 46]({L(46)})."])
slides["meb:38"] = S("Électrons rétrodiffusés",
    "Les **électrons rétrodiffusés** résultent des **interactions élastiques** entre les électrons incidents et l'échantillon (les noyaux). Leur énergie est proche de l'**énergie incidente**.",
    ajout_ia="Le coefficient de rétrodiffusion η (fraction d'électrons rétrodiffusés) croît avec Z : ≈ 0,06 pour C, 0,15 pour Al, 0,28 pour Fe, 0,30 pour Cu, 0,50 pour Au.",
    pieges=["Dire qu'ils sont inélastiques."], td=["meb-ex1"], liens=["[Chapitre 3, slide 26](#/cours/ch03/13)."])
slides["meb:39"] = S("Électrons rétrodiffusés (animation)", "Animation (« Back.mov », non disponible ici) : les électrons rétrodiffusés repartent vers le haut et sont captés par un détecteur placé au-dessus de l'échantillon.", liens=[f"[Slide 43]({L(43)})."])
slides["meb:40"] = S("Contraste atomique et contraste d'inclinaison en ERD",
    "**Contraste atomique** : la courbe du **coefficient de rétrodiffusion** augmente avec le **numéro atomique** → les images ERD contiennent une **information chimique** (les zones de Z élevé sont claires).\n"
    "**Contraste d'inclinaison** : la **probabilité d'échappement augmente avec l'angle d'inclinaison** (simulation à 0° et 70°) → les images ERD contiennent aussi une **information topographique**.",
    formules=[("\\eta(Z) \\approx -0{,}0254 + 0{,}016\\,Z - 1{,}86\\cdot10^{-4}\\,Z^2 + 8{,}3\\cdot10^{-7}\\,Z^3", ["η : coefficient de rétrodiffusion (incidence normale)", "Z : numéro atomique", "formule de Reuter, ajout IA"])],
    exemple=EX("TD MEB : plaques Cu (Z = 29) et Ti (Z = 22). Laquelle est la plus claire en ERD ?", ["η(Cu) ≈ 0,30 ; η(Ti) ≈ 0,25 (formule ajout IA).", "Plus η est grand, plus la zone est claire."], "Le cuivre apparaît plus clair que le titane.", "TD MEB, question 2 (correction proposée par IA, à vérifier)"),
    pieges=["Oublier que l'image ERD contient aussi du relief (contraste d'inclinaison)."], td=["meb-ex2"], liens=[f"Séparer les deux contrastes : [slides 43-44]({L(43)})."])
slides["meb:41"] = S("Exemple : image ES contre image ERD",
    "Même zone en **électrons secondaires** (beaucoup de détails de relief) et en **électrons rétrodiffusés** (contraste entre phases : les particules riches en éléments lourds ressortent en clair).",
    exemple=EX("Sur quelle image mesurer la fraction de surface d'une phase lourde ?", ["On veut distinguer les phases par leur composition.", "C'est le contraste de Z : image ERD."], "L'image en électrons rétrodiffusés.", "ajout IA"),
    td=["meb-ex2"], liens=[f"[Slide 45]({L(45)})."])
slides["meb:42"] = S("Exemple : contraste de composition",
    "Deux images de minéraux/matériaux polyphasés en **ERD** : chaque phase a son niveau de gris selon son Z moyen ; les fissures (vides) apparaissent noires.",
    td=["meb-ex2"], liens=[f"[Slide 40]({L(40)})."])
slides["meb:43"] = S("Détecteur d'électrons rétrodiffusés : quatre quadrants",
    "Le détecteur ERD est un **détecteur solide à quatre quadrants** (cristal de **silicium dopé**), placé sous l'objectif, autour du faisceau.\n**Si les quatre quadrants sont additionnés, l'image montre un contraste de nombre atomique** (le relief se compense).",
    exemple=EX("Pourquoi l'addition des 4 quadrants annule-t-elle le relief ?", ["Une pente envoie plus d'ERD vers le quadrant situé « en face » et moins vers le quadrant opposé.", "En additionnant tout, ces différences se compensent ; il ne reste que l'effet de Z."], "Somme A+B+C+D : contraste de Z ; différence A−B : relief.", "ajout IA"),
    td=["meb-ex2"], liens=[f"[Slide 44]({L(44)})."])
slides["meb:44"] = S("Deux quadrants : information topographique",
    "**Si deux quadrants sont utilisés** (on soustrait leurs signaux), **l'image donne une information topographique** : la lettre « F » apparaît en relief, comme éclairée de côté. On peut **combiner les quatre quadrants** pour renforcer le contraste souhaité.",
    pieges=["Croire que le détecteur ERD donne uniquement du contraste chimique : tout dépend de la combinaison des quadrants."], td=["meb-ex2"], liens=[f"[Slide 43]({L(43)})."])
slides["meb:45"] = S("Modes d'imagerie : électrons secondaires et rétrodiffusés (tableau)",
    "**Électrons secondaires** : électrons **arrachés aux atomes** lors d'interactions **inélastiques** avec pertes d'énergie aléatoires.\n- **Faible énergie (≈ 50 eV au plus)** → on n'observe que les électrons émis **près de la surface** ;\n- **large dispersion en énergie** → leur spectre **n'est pas caractéristique** des atomes émetteurs ;\n- **grande section efficace** → **signal intense** ;\n- section efficace **légèrement** dépendante de la nature des atomes (**∝ Z**).\n"
    "**Électrons rétrodiffusés** : électrons incidents **diffusés élastiquement vers l'arrière (2θ > 90°)**.\n- **Énergie élevée (≈ $E_0$)** → peuvent provenir de **profondeurs importantes** ;\n- **faible section efficace** → **intensité plus faible** qu'en mode ES ;\n- section efficace **fortement** dépendante de la nature des atomes (**∝ Z²**) → **cartographie en éléments**.",
    definitions=[("Section efficace", "probabilité d'une interaction, exprimée comme une surface (cm²)."), ("2θ > 90°", "angle de diffusion : l'électron repart vers l'arrière.")],
    exemple=EX("TD MEB, question 1 : rappeler et commenter les modes d'imagerie.", ["ES : inélastiques, < 50 eV, surface (nm), signal intense, peu sensibles à Z → **topographie**, meilleure résolution.", "ERD : élastiques, ≈ E₀, profondeur 0,1-0,5 µm, signal faible, ∝ Z² → **contraste chimique** (+ inclinaison).", "On peut ajouter : électrons diffractés (EBSD, orientation des grains), électrons absorbés, X (cartographie EDX), cathodoluminescence."],
        "ES = relief ; ERD = composition (Z).", "TD MEB, question 1 (correction proposée par IA, à vérifier)"),
    pieges=["Inverser ∝ Z (ES) et ∝ Z² (ERD).", "Dire que les ES ont un spectre caractéristique."], td=["meb-ex1"], liens=["[Chapitre 3, slides 26-28](#/cours/ch03/13)."])
slides["meb:46"] = S("Modes d'imagerie : réglage du détecteur Everhart-Thornley",
    "Le même détecteur à scintillation sert aux deux modes :\n- **(a) mode électrons secondaires** : la grille collectrice est polarisée **positivement** (**$V_c$ ≈ +200 V**) et le scintillateur à **$V_d$ ≈ 10 kV** : les ES, très lents, sont **attirés** même s'ils partent dans d'autres directions (y compris depuis les zones cachées) ;\n"
    "- **(b) mode électrons rétrodiffusés** : **$V_d$ = 0** et grille à **≈ −200 V** : les ES sont **repoussés** ; seuls les ERD qui partent **en ligne droite** vers le détecteur sont comptés (effet d'ombre marqué).\n$V_c$ : tension de grille collectrice ; $V_d$ : tension d'accélération.",
    alertes=["Le signe de $V_c$ en mode (b) est peu lisible sur le slide (« ≈ 200 V »). Le principe habituel est une grille **négative** pour repousser les ES (ajout IA)."],
    pieges=["Oublier qu'en mode ES les électrons « contournent » le relief (pas d'ombre franche), alors qu'en mode ERD l'ombrage est fort."], td=["meb-ex1"], liens=[f"[Slide 37]({L(37)})."])
slides["meb:47"] = S("Détection des électrons rétrodiffusés par détecteur à semi-conducteur",
    "Structure du détecteur : **silicium dopé n** (massif), **jonction p-n** (100-1000 µm), **silicium dopé p** (0,1 µm), et une **fine couche d'or** (quelques dizaines de nm) en surface. Il est placé au-dessus de l'échantillon, autour du faisceau.\n"
    "- Détection sur un **grand angle solide**.\n- **Seuls les ERD sont détectés** car les ES **n'ont pas assez d'énergie pour traverser la couche inactive** (or + Si p) jusqu'à la jonction.",
    ajout_ia="Dans la jonction, chaque ERD crée des paires électron-trou (≈ 3,6 eV par paire dans Si) : le courant mesuré est proportionnel au nombre et à l'énergie des ERD.",
    exemple=EX("Un ERD de 18 keV crée combien de paires électron-trou dans le silicium (3,6 eV par paire) ?", ["N = 18 000 / 3,6 = 5000 paires."], "≈ 5000 paires (signal mesurable).", "ajout IA"),
    pieges=["Croire que ce détecteur voit les ES : ils sont arrêtés par la couche morte."], liens=[f"[Slide 43]({L(43)})."])
slides["meb:48"] = S("Les effets de contraste en électrons secondaires",
    "Quatre effets (schémas a à d) :\n- **effet d'inclinaison** (a) : l'émission secondaire est **minimale en incidence normale** et **maximale en incidence rasante** ;\n"
    "- **effet d'arête et de pointe** (b, c) : l'émission est **plus intense sur les pointes et les arêtes fines** → **surbrillance** ;\n"
    "- **effet d'ombrage** : le détecteur est **sur le côté** ; les parties de l'échantillon qu'il **ne « voit » pas** ont moins de chances d'envoyer leurs électrons vers lui : elles sont **plus sombres** (« à l'ombre ») ;\n"
    "- **effet de composition** : un élément de **Z élevé rétrodiffuse davantage**, et ces ERD créent des ES en plus sur leur trajet de sortie → légère **surintensité**. Ce contraste est visible si le relief est doux ou si la différence de Z est grande.",
    exemple=EX("TD MEB, image du globule métallique : pourquoi le bord du globule est-il très brillant et le centre plus sombre ?",
        ["Au centre, la surface est perpendiculaire au faisceau : incidence normale → émission minimale (effet d'inclinaison).", "Au bord, la surface est rasante et les ES s'échappent aussi par le côté → **effet de bord** (arête)."],
        "Bord brillant (effet d'arête/inclinaison), centre plus sombre.", "TD MEB, question 2 (correction proposée par IA, à vérifier)"),
    pieges=["Interpréter une zone sombre comme un élément léger alors qu'elle est seulement à l'ombre du détecteur."], td=["meb-ex2"], liens=[f"[Slide 35]({L(35)})."])

td = {"exercices": [
    {"id": "meb-ex1", "titre": "TD MEB, question 1 : les modes d'imagerie", "doc": "td_meb", "pages": [1], "corrige_prof": False,
     "enonce_texte": "1- Rappeler et commenter les différents modes d'imagerie au microscope électronique à balayage.",
     "slides_lies": [f"[MEB slide 45 : modes d'imagerie]({L(45)})", f"[MEB slide 46 : détecteur ET]({L(46)})", f"[MEB slide 33 : poire]({L(33)})", "[Chap 2 slides 26-28](#/cours/ch03/13)"],
     "questions": [{"num": "1", "texte": "Rappeler et commenter les différents modes d'imagerie au MEB.",
        "etapes": ["**Électrons secondaires (ES)** : arrachés aux atomes de l'échantillon par chocs inélastiques ; énergie < 50 eV (le plus souvent quelques eV) ; ne sortent que des premiers nm → **contraste topographique** (inclinaison, arêtes, ombrage), résolution ≈ taille de sonde (quelques nm), signal intense ; peu sensibles à Z (∝ Z). Détecteur : Everhart-Thornley (grille positive).",
                   "**Électrons rétrodiffusés (ERD)** : électrons primaires renvoyés élastiquement (2θ > 90°) ; énergie ≈ E₀ ; viennent de 0,1-0,5 µm → **contraste de numéro atomique** (∝ Z² : phases lourdes claires) + contraste d'inclinaison ; résolution moins bonne ; signal plus faible. Détecteur : semi-conducteur à 4 quadrants (somme = Z, différence = relief).",
                   "Autres signaux exploitables (ajout IA) : **électrons diffractés** (EBSD : orientation des grains), **électrons absorbés** (courant d'échantillon), **rayons X** (cartographie EDX, chapitre 5), **cathodoluminescence**.",
                   "Choix : relief → ES ; composition → ERD (4 quadrants) puis confirmation par EDX."],
        "resultat": "ES = topographie à haute résolution ; ERD = contraste chimique (Z) et d'inclinaison."}]},
    {"id": "meb-ex2", "titre": "TD MEB, question 2 : commenter des images MEB", "doc": "td_meb", "pages": [1, 2], "corrige_prof": False,
     "enonce_texte": "2- Commenter les images suivantes obtenues par microscopie électronique à balayage, en illustrant les différents types de contraste : globule métallique ; clivage de galène PbS ; grain de lin ; pores à la surface de fracture d'une rétinite (roche volcanique), images (a) et (b) ; 2 plaques (l'une de Cu et l'autre de Ti) soudées par explosion ; image d'une section plane de quartzite polycristalline obtenue par diffraction des électrons.",
     "alertes": ["L'énoncé ne précise pas le mode (ES ou ERD) des images (a) et (b) de la rétinite : l'attribution proposée est une interprétation."],
     "slides_lies": [f"[MEB slide 48 : effets de contraste]({L(48)})", f"[MEB slide 40 : contraste atomique]({L(40)})", f"[MEB slides 43-44 : quadrants]({L(43)})"],
     "questions": [
        {"num": "a", "texte": "Globule métallique (barre 20 µm).", "etapes": ["Mode probable : **ES** (contraste topographique).", "Bord du globule très brillant : **effet de bord** (les ES s'échappent aussi par le côté) ; centre, face au faisceau, plus sombre : **effet d'inclinaison** (incidence normale = émission minimale).", "Grande **profondeur de champ** : le globule et le fond rugueux sont nets en même temps."], "resultat": "Contraste topographique (inclinaison + bord)."},
        {"num": "b", "texte": "Clivage de galène PbS (barre 10 µm).", "etapes": ["Mode probable : **ES**.", "Composition uniforme (PbS partout) : le contraste vient seulement du relief.", "Les faces de clivage (cubiques) ont des gris différents selon leur **inclinaison** et leur orientation vers le détecteur (**ombrage**) ; les arêtes des marches sont brillantes (**effet d'arête**)."], "resultat": "Contraste topographique : inclinaison, arêtes, ombrage."},
        {"num": "c", "texte": "Grain de lin (barre 20 µm).", "etapes": ["Mode probable : **ES**.", "Petites bosses régulières brillantes à leur sommet : **effet de pointe**.", "Relief en 3D bien lisible grâce à la profondeur de champ."], "resultat": "Contraste topographique (effet de pointe)."},
        {"num": "d", "texte": "Pores à la surface de fracture d'une rétinite, images (a) et (b).", "etapes": ["(a) : nombreux détails fins, bords de pores brillants → **ES** (topographie, haute résolution).", "(b) : même zone plus « plate », pores très sombres, ombrage marqué → probablement **ERD** (ou détecteur ET en mode rétrodiffusé : ombres franches, moins de détails fins car signal venant de plus profond).", "À vérifier avec le professeur : l'énoncé ne précise pas les modes."], "resultat": "(a) ES ; (b) probablement ERD."},
        {"num": "e", "texte": "Deux plaques Cu et Ti soudées par explosion (barre 100 µm).", "etapes": ["Mode probable : **ERD** (contraste de Z).", "Cu (Z = 29, η ≈ 0,30) apparaît **clair** ; Ti (Z = 22, η ≈ 0,25) **plus sombre** (η par la formule de Reuter, ajout IA, vérifié avec Python).", "On voit l'**interface ondulée** et les tourbillons de mélange typiques du soudage par explosion."], "resultat": "Contraste chimique : Cu clair, Ti sombre.", "verif": "η(Cu) > η(Ti) calculé avec Python."},
        {"num": "f", "texte": "Section plane de quartzite polycristalline (diffraction des électrons).", "etapes": ["Tout est du quartz (SiO₂, même Z) : pas de contraste chimique.", "Contraste d'**orientation cristalline** (diffraction/canalisation des électrons, EBSD) : chaque grain a son propre niveau de gris selon son orientation.", "On mesure ainsi la **taille et la forme des grains** (microstructure).", "Cette notion n'est pas détaillée dans les slides fournis (ajout IA)."], "resultat": "Contraste d'orientation cristalline (grains)."},
     ]},
]}
fiche = {
    "essentiel": ["Le MEB balaie une **sonde d'électrons** (1 nm-1 µm, 1-30 kV) et forme l'image point par point avec les signaux émis.",
                  "**Grandissement** = taille de l'écran / taille de la zone balayée (10 à 200 000) ; **résolution** ≈ taille de sonde (jusqu'à 1-2 nm).",
                  "Sources : **W** (bon marché, faible brillance), **LaB₆**, **FEG** (brillance ×1000, meilleure résolution).",
                  "**ES** : < 50 eV, surface, **topographie** (inclinaison, arêtes, ombrage) ; détecteur Everhart-Thornley.",
                  "**ERD** : ≈ E₀, élastiques, **contraste de Z** (∝ Z²) + inclinaison ; détecteur à 4 quadrants (somme = Z, différence = relief)."],
    "definitions": [{"terme": "Crossover", "def": "plus petite section du faisceau à la sortie du canon."}, {"terme": "Wehnelt", "def": "électrode qui focalise les électrons du filament."},
                    {"terme": "Distance de travail (WD)", "def": "distance objectif-échantillon ; grande WD = plus de profondeur de champ, moins de résolution."},
                    {"terme": "Brillance", "def": "courant par unité de surface et d'angle solide ; W 10⁵, LaB₆ 10⁶, FEG 10⁸."},
                    {"terme": "Poire d'interaction", "def": "volume où les électrons perdent leur énergie (fraction de µm à quelques µm), dépend de Z et de V."}],
    "formules": [{"tex": "\\lambda = \\frac{h}{mv} \\qquad v = \\sqrt{2E/m}", "symboles": ["10 keV : 0,123 Å ; 100 keV : 0,039 Å (non relativiste)"]},
                 {"tex": "G = L_{\\text{écran}}/L_{\\text{balayée}}", "symboles": ["×200 000 : 1 cm écran = 50 nm"]},
                 {"tex": "\\delta \\approx \\delta_0/\\cos\\theta", "symboles": ["rendement ES selon l'inclinaison (ajout IA)"]}],
    "methode": ["Commenter une image MEB : 1) identifier le mode (ES ou ERD) ; 2) dire d'où vient le contraste (relief : inclinaison, arêtes, ombrage ; ou Z) ; 3) décrire ce qu'on voit (grains, phases, défauts) avec l'échelle ; 4) proposer un complément (EDX).",
                "Régler le MEB : fort grandissement → haute tension, petit courant ; détails de surface → basse tension ; grand relief → grande WD."],
    "pieges": ["Grandissement ≠ résolution.", "ES = relief, ERD = Z (pas l'inverse).", "La poire est plus **petite** quand Z est **grand** (le slide 33 dit l'inverse : à vérifier).", "Zone sombre en ES = peut-être seulement à l'ombre.", "Isolants : effet de charge, métalliser."],
    "a_apprendre": ["Schéma de la colonne : canon, condenseurs, diaphragme, bobines de balayage, objectif, détecteurs.", "Le tableau des filaments (slide 18).", "Effets de la tension, du courant et de la WD (slides 25-28).",
                    "Tableau ES / ERD (slide 45) et les détecteurs (ET, semi-conducteur 4 quadrants).", "Les 4 effets de contraste ES (slide 48).", "Commenter les 6 images du TD MEB."],
    "sources": "Présentation-MEB (M. Chérif), slides 1-48 ; TD MEB.",
}
quiz = [
    Q("Au MEB, le grandissement est fixé par :", ["la tension d'accélération", "la taille de la zone balayée", "le courant de sonde", "le diaphragme"], 1, "Slide 24 : la taille de la zone balayée définit le grandissement."),
    Q("Quelle source a la plus grande brillance ?", ["Filament W", "LaB₆", "FEG", "Toutes égales"], 2, "Slide 18 : FEG 10⁸, LaB₆ 10⁶, W 10⁵."),
    Q("Augmenter la distance de travail :", ["augmente la profondeur de champ et diminue la résolution", "augmente la résolution", "ne change rien", "diminue la profondeur de champ"], 0, "Slide 25."),
    Q("Diminuer le courant de sonde :", ["image plus nette mais plus granuleuse", "image moins nette", "augmente la tension", "augmente le grandissement"], 0, "Slide 28."),
    Q("Les électrons rétrodiffusés ont une section efficace proportionnelle à :", ["Z", "Z²", "1/Z", "indépendante de Z"], 1, "Slide 45 : ERD ∝ Z² ; ES ∝ Z."),
    Q("Avec un détecteur ERD à 4 quadrants, la somme des 4 signaux donne :", ["un contraste topographique", "un contraste de numéro atomique", "un spectre X", "une image de diffraction"], 1, "Slide 43."),
    Q("Le détecteur Everhart-Thornley utilise :", ["une diode Si(Li)", "une grille + un scintillateur + un photomultiplicateur", "un cristal LiF", "un compteur proportionnel"], 1, "Slides 37 et 46."),
    Q("Pourquoi le bord d'un objet est-il brillant en image ES ?", ["Z plus élevé", "Effet de bord : plus d'ES s'échappent", "Charge électrique", "Fluorescence X"], 1, "Slide 48 : effet d'arête et de pointe."),
    Q("Résolution maximale typique d'un MEB (slides 6 et 8) :", ["0,1 mm", "0,2 µm", "≈ 2 nm", "0,01 nm"], 2, "Jusqu'à 2 nm (1 nm pour les meilleurs)."),
    Q("Au MEB, les ES ne peuvent pas être détectés par le détecteur à semi-conducteur car :", ["ils sont trop rapides", "ils n'ont pas assez d'énergie pour traverser la couche inactive", "ils sont chargés positivement", "ils sont absorbés par le vide"], 1, "Slide 47."),
]
cartes = [("Rôle des condenseurs, de l'objectif, des bobines de balayage ?", "Réduire la sonde ; mise au point (z du crossover) ; balayer (définit le grandissement)."),
          ("Tableau W / LaB₆ / FEG : brillance et taille de source ?", "10⁵ / 10⁶ / 10⁸ ; 30-100 µm / 5-50 µm / < 5 nm (froid)."),
          ("Effet de la tension sur l'image ?", "Haute tension : meilleure résolution à fort grandissement ; basse tension : meilleurs détails de surface."),
          ("Effet du courant de sonde ?", "Petit courant : plus net, moins de dégâts, mais plus granuleux."),
          ("Effet de la distance de travail ?", "Grande WD : plus de profondeur de champ, moins de résolution (aberration sphérique)."),
          ("ES : origine, énergie, information ?", "Inélastiques, < 50 eV, surface (nm), topographie ; ∝ Z faible."),
          ("ERD : origine, énergie, information ?", "Élastiques (2θ > 90°), ≈ E₀, profondeur 0,1-0,5 µm, contraste de Z (∝ Z²) + inclinaison."),
          ("Les 4 effets de contraste ES ?", "Inclinaison, arêtes/pointes, ombrage, composition."),
          ("4 quadrants : somme et différence ?", "Somme : contraste de Z ; différence de 2 quadrants : relief."),
          ("Résolution d'une image ES ?", "≈ taille de la sonde électronique.")]
write("ch04", slides, td, fiche, quiz, cartes, keys("meb", range(1, 49)))

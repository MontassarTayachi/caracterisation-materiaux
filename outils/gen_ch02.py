import math
from common import S, EX, Q, write, keys

# ---- calculs de contrôle ----
eye = 0.25 * math.tan(math.radians(1 / 60)) * 1e3          # mm
assert abs(eye - 0.0727) < 1e-3
year = 365.25 * 24 * 3600
assert abs(100 * year * 1e-12 * 1e3 - 3.16) < 0.01            # ms
assert abs(4.0075e7 * 1e-12 * 1e6 - 40) < 0.1                 # µm
M = {"Fe": 55.845, "Cr": 51.996, "Ni": 58.693, "Mn": 54.938}
w = {"Fe": 68.5, "Cr": 18, "Ni": 12, "Mn": 1.5}
n = {k: w[k] / M[k] for k in w}; tot = sum(n.values())
at = {k: 100 * n[k] / tot for k in n}
assert abs(at["Cr"] - 19.2) < 0.1 and abs(at["Fe"] - 68.0) < 0.1
hbar_eVs = 6.582e-16
assert abs(hbar_eVs / 1e-15 - 0.66) < 0.01
d_lif = 2.013  # Å, LiF(200)
th = lambda E: math.degrees(math.asin(12.398 / E / (2 * d_lif)))
assert abs(abs(th(5.899) - th(5.947)) - 0.28) < 0.01   # Mn Kα / Cr Kβ : environ 0,3° en θ

CDM = "Cours_CdM_partie1"
slides = {}
slides["cdm:1"] = S("Page de titre du cours",
    "Page de titre : cours de **Caractérisation des matériaux** de M. Chérif (Laboratoire des Sciences des Procédés et des Matériaux), Master 1 SGM, Université Paris 13.\n"
    "Ce fichier (« partie 1 ») pose le vocabulaire commun à toutes les techniques vues ensuite.",
    ajout_ia="Ce PDF est un **scan** : le texte n'est pas sélectionnable. Les explications ci-contre ont été rédigées à partir de la lecture des images.",
    liens=["Ordre conseillé : ce chapitre, puis [Interactions rayonnement-matière (chapitre 3)](#/cours/ch03)."])
slides["cdm:2"] = S("1. Introduction : des instruments de caractérisation",
    "Le slide montre deux **instruments de laboratoire** :\n- à gauche, un **goniomètre de diffraction des rayons X** (tube X, échantillon et détecteur sur un cercle) ;\n- à droite, un **microscope électronique à balayage** (« Stereoscan 440 ») avec sa colonne et ses écrans.\n"
    "Ce sont deux grandes familles d'outils du cours : la **diffraction** (structure cristalline) et la **microscopie électronique** (image et analyse).",
    ajout_ia="L'identification des appareils sur les photos est une interprétation (ajout IA) : le slide n'a pas de légende.",
    liens=["DRX : [chapitre 8](#/cours/ch08) ; MEB : [chapitre 4](#/cours/ch04)."])
slides["cdm:3"] = S("Plan du cours",
    "Le plan du professeur :\n1. Introduction et rappels (atome, dualité onde-corpuscule).\n2. **Interactions rayonnement-matière** (électrons, photons).\n3. **Techniques d'observation** : MEB ; microscopies à champ proche.\n"
    "4. **Analyse élémentaire** : microanalyse X par sonde électronique (EPMA) ; analyse de surface : Auger, XPS (ESCA), SIMS.\n5. **Analyse structurale** : diffraction des rayons X (DRX).",
    alertes=["Les **microscopies à champ proche** (AFM, STM) et la **SIMS** sont annoncées dans le plan, mais **aucun support de cours ni TD du dossier ne les traite**. Si elles sont au programme de l'examen, demandez le support au professeur."],
    definitions=[("ESCA", "Electron Spectroscopy for Chemical Analysis : autre nom de l'XPS."), ("SIMS", "Secondary Ion Mass Spectrometry : spectrométrie de masse des ions secondaires.")],
    liens=["Correspondance avec le site : 1 → [ch. 1](#/cours/ch01) ; 2 → [ch. 3](#/cours/ch03) ; 3.1 → [ch. 4](#/cours/ch04) ; 4.1 → [ch. 5](#/cours/ch05) ; 4.2 → [ch. 6](#/cours/ch06) et [ch. 7](#/cours/ch07) ; 5 → [ch. 8](#/cours/ch08)."])
slides["cdm:4"] = S("Observations et/ou analyses : quelles informations ?",
    "Au centre, la question : **que veut-on savoir sur le matériau ?** Cinq réponses :\n"
    "- **composition chimique** (spectre) → **techniques d'analyse** ;\n- **cristallographie, texture** (cliché de diffraction) → analyse ;\n"
    "- **topographie** (relief, rugosité) et **microstructure** (grains, phases) → **techniques d'observation** (images) ;\n- **caractérisation mécanique** : dureté, traction, fatigue, fluage, résilience, ténacité.\n"
    "On distingue donc **analyser** (mesurer un spectre : *quoi ?*) et **observer** (faire une image : *où, quelle forme ?*).",
    definitions=[("Texture", "orientation préférentielle des grains d'un polycristal."), ("Microstructure", "organisation des grains, phases et défauts, visible au microscope."), ("Topographie", "relief de la surface (rugosité, marches…).")],
    exemple=EX("Pour chaque question, dire s'il faut une technique d'analyse ou d'observation : a) quelle est la taille des grains ? b) l'acier contient-il du chrome ? c) le fer est-il cubique centré ?",
        ["a) taille des grains : **microstructure**, donc observation (MEB, microscope optique).", "b) présence de Cr : **composition chimique**, donc analyse (EDX).", "c) structure cristalline : **cristallographie**, donc analyse structurale (DRX)."],
        "a) observation ; b) analyse élémentaire ; c) analyse structurale.", "ajout IA"),
    pieges=["Croire que le MEB ne fait que des images : couplé à l'EDX, il fait aussi de l'analyse."],
    liens=["Le MEB donne la topographie et la microstructure ([chapitre 4](#/cours/ch04)) ; la DRX la cristallographie ([chapitre 8](#/cours/ch08))."])
slides["cdm:5"] = S("1) Les différentes échelles",
    "Une frise de tailles, du **mètre à l'ångström**, avec l'outil adapté à chaque échelle :\n"
    "- **macroscopie** (m à mm) : l'**œil** (ex. une turbine, une cassure) ;\n- **microstructure** (mm à µm) : **microscope optique**, puis **MEB** (microscopie électronique à balayage) ;\n"
    "- **nanoscopie / échelle atomique** (nm à Å) : **MET/TEM** (en transmission), **microscopies à champ proche** (AFM, STM) et sonde atomique.\n"
    "Chaque outil a une **limite de résolution** : pour voir plus petit, il faut changer d'outil.",
    ajout_ia="Ordres de grandeur utiles : œil ≈ 0,1 mm ; microscope optique ≈ 0,2 µm (limité par la longueur d'onde de la lumière) ; MEB ≈ 1 à 10 nm ; MET ≈ 0,1 nm.",
    definitions=[("MEB / SEM", "microscope électronique à balayage (image de surface)."), ("MET / TEM", "microscope électronique en transmission (lame mince, résolution atomique)."), ("AFM / STM", "microscopes à force atomique / à effet tunnel (une pointe balaie la surface).")],
    exemple=EX("Quel instrument choisir pour voir des grains de 20 µm ? et des colonnes d'atomes espacées de 0,2 nm ?",
        ["20 µm est bien au-dessus de 0,2 µm : un **microscope optique** suffit (ou le MEB).", "0,2 nm est l'échelle atomique : il faut un **MET haute résolution** ou un STM."],
        "Optique (ou MEB) pour 20 µm ; MET ou STM pour 0,2 nm.", "ajout IA"),
    pieges=["Placer le MEB à l'échelle atomique : il ne résout pas les atomes (résolution de quelques nm)."],
    liens=["La résolution est limitée par la longueur d'onde : électrons de 10 keV, λ = 0,012 nm ([chapitre 1, slide 19](#/cours/ch01/13))."])
slides["cdm:6"] = S("2) Les différentes techniques : analyse et observation",
    "Deux grandes branches :\n- **Analyse** : **chimique** ou **propriétés physiques et mécaniques**. L'analyse chimique est soit **élémentaire** (quels éléments sont présents ?), soit de l'**environnement chimique** (liaisons, environnement des atomes, cristallographie). Ensemble, ce sont les **méthodes d'analyse chimique**.\n"
    "- **Observation** : **techniques d'imagerie**, de la surface ou en volume, en 2D ou en 3D : microscopies optiques, électroniques, à champ proche, tomographies…",
    definitions=[("Analyse élémentaire", "identifier (et doser) les éléments chimiques : Fe, Cr, O…"), ("Environnement chimique", "état de liaison d'un élément (ex. Fe métallique ou Fe dans Fe₂O₃)."), ("Tomographie", "reconstruction 3D à partir de nombreuses images 2D.")],
    exemple=EX("Une pièce d'acier rouille. Veut-on une analyse élémentaire ou de l'environnement chimique pour savoir si le fer est oxydé ?",
        ["L'analyse élémentaire dirait seulement « Fe et O sont présents ».", "Savoir si le fer est **lié à l'oxygène** (Fe³⁺) est une question d'**environnement chimique**.", "L'XPS le fait grâce au déplacement chimique."],
        "Environnement chimique (par exemple par XPS).", "ajout IA (lien avec l'XPS)"),
    pieges=["Confondre « élémentaire » (quels atomes) et « environnement chimique » (comment ils sont liés)."],
    liens=["Déplacement chimique en XPS : [chapitre 7](#/cours/ch07)."])
slides["cdm:7"] = S("Méthodes d'analyse chimique : l'arbre de classement",
    "Ce schéma est **à savoir refaire**. Les méthodes sont **chimiques** (réactions) ou **physiques** (interactions rayonnement-matière). Elles sont :\n"
    "- **en volume (globales)** : on analyse de mm³ à cm³ (chimie, fluorescence X, spectrométries d'émission/absorption, analyseurs de gaz) ; pour les **traces** (ppb à ppt) : ICP, absorption atomique ;\n"
    "- **localisées** :\n  - **ponctuelles** : microanalyse (**µm³** : EPMA, MEB-EDS, Auger) ; « nanoanalyse » (**nm³** : STEM, EELS) ; atomique (sonde atomique, STM-AFM) ;\n  - **en surface** (**1 à 10 nm**) : Auger, XPS, SIMS, HREELS ;\n  - **en profondeur** (profils de concentration) : SIMS, SDL, RBS.\n"
    "Les méthodes **non élémentaires** donnent l'environnement et la liaison chimique : infrarouge, Raman, RMN.",
    definitions=[("EPMA", "Electron Probe Micro-Analysis : microsonde électronique (microanalyse X)."), ("EELS", "Electron Energy Loss Spectroscopy : spectroscopie de pertes d'énergie des électrons (en MET/STEM)."),
                 ("RBS", "Rutherford Backscattering Spectrometry : rétrodiffusion d'ions (profils)."), ("SDL", "Spectrométrie de Décharge Luminescente (profils en profondeur)."), ("Profil de concentration", "composition mesurée en fonction de la profondeur.")],
    exemple=EX("Classer avec l'arbre : on veut la répartition de l'azote dans les 2 premiers µm d'un acier nitruré.",
        ["On ne veut pas une moyenne : la méthode est **localisée**.", "On veut l'évolution avec la profondeur : c'est un **profil de concentration**.", "Méthodes du slide : SIMS, SDL, RBS."],
        "Analyse localisée en profondeur : SIMS ou SDL.", "ajout IA"),
    pieges=["Ranger l'EPMA dans les techniques de surface : elle analyse environ 1 µm³ (volume).", "Oublier que l'Auger apparaît deux fois : microanalyse (ponctuelle) et surface."],
    liens=["EPMA : [chapitre 5](#/cours/ch05) ; Auger : [chapitre 6](#/cours/ch06) ; XPS : [chapitre 7](#/cours/ch07)."])
slides["cdm:8"] = S("Les moyens : mesurer des spectres",
    "Les techniques d'analyse physiques **mesurent presque toujours un spectre** : une distribution des signaux émis par l'échantillon.\n"
    "- **Spectre de raies** : rayonnements électromagnétiques (émission, ionisation, absorption), une suite discrète d'**énergies**. Exemples : spectre d'**émission X** (pics C K, O K, Mg K, Al K, Si K…) et spectre d'**absorption infrarouge** (en nombre d'onde, cm⁻¹).\n"
    "- **Spectre de masse** : émission d'ions par **pulvérisation**, une suite de **masses** atomiques ou moléculaires (exemple : polyméthylacrylate, pics à 15, 27, 29, 55, 59).\n"
    "Lire un spectre = repérer la **position** d'un pic (qui identifie l'élément) et son **intensité** (qui donne la quantité).",
    definitions=[("Spectre", "intensité mesurée en fonction de l'énergie, de la longueur d'onde ou de la masse."), ("Pulvérisation", "arrachement d'atomes ou d'ions de la surface par un faisceau d'ions (principe de la SIMS).")],
    exemple=EX("Sur un spectre d'émission X, un pic apparaît à 1,74 keV. Quel élément ?",
        ["La position du pic identifie l'élément (énergie caractéristique).", "Table : Si Kα = 1,74 keV.", "Sur le spectre du slide, le pic le plus haut est justement Si K."],
        "Silicium (raie Kα).", "ajout IA (valeur tabulée), lien TD EDX"),
    pieges=["Confondre l'axe d'un spectre de raies (énergie) et celui d'un spectre de masse (masse/charge)."],
    td=["edx-ex1"], liens=["Identification de pics : [TD EDX](#/cours/ch05), [TD Auger](#/cours/ch06), [TD XPS](#/cours/ch07)."])
slides["cdm:9"] = S("Terminologie : spectrographe, spectromètre, intensité, flux, comptage",
    "- **Spectrographe** : enregistre le spectre sur un support (film).\n- **Spectromètre** : mesure directement le spectre (numériquement) et l'affiche sur un écran.\n"
    "On détecte en général des **particules** (photons, ions, électrons), parfois une grandeur physique (courant tunnel).\n"
    "Trois grandeurs : **intensité I** (particules par seconde, en **cps**), **flux F = I/S** (cps/cm²), **comptage N = I·t** (nombre total pendant t).\n"
    "Que mesure-t-on ? Un **contenu A** (moles, grammes, cm³, atomes) dans un **contenant M**. Unités d'usage : mol/L (chimie en solution), cm³/100 g (gaz dans les métaux), atomes/cm³ (semi-conducteurs), **fraction de monocouche (1 monocouche = 10¹⁵ atomes/cm²)** en analyse de surface.",
    definitions=[("cps", "coups par seconde."), ("Monocouche", "une couche d'atomes en surface, environ 10¹⁵ atomes/cm².")],
    formules=[("I = \\frac{N}{t} \\qquad F = \\frac{I}{S} \\qquad N = I\\,t", ["I : intensité (cps)", "N : nombre de coups (sans unité)", "t : durée de mesure (s)", "F : flux (cps/cm²)", "S : surface (cm²)"])],
    exemple=EX("Un détecteur EDX reçoit 2000 cps pendant 60 s. Combien de coups au total ? Quelle est l'incertitude statistique relative (ajout IA : loi de Poisson, √N/N) ?",
        ["N = I·t = 2000 × 60 = 120 000 coups.", "√N = √120 000 ≈ 346.", "√N/N = 346/120 000 ≈ 0,29 %."],
        "N = 1,2·10⁵ coups ; incertitude environ 0,3 %.", "ajout IA"),
    pieges=["Confondre intensité (par seconde) et comptage (total).", "Oublier que plus on compte longtemps, plus la mesure est précise (√N/N diminue)."],
    liens=["Mêmes grandeurs I et F au [chapitre 1, slide 17](#/cours/ch01/11)."])
slides["cdm:10"] = S("Concentration ou titre ? Préfixes ppm, ppb, ppt",
    "1) **Concentration** : quantité **par unité de volume** (atomes/cm³ ou g/cm³). Atomique : $C_A^{atm} = n_A/V$ ; massique : $C_A = m_A/V$ (une masse volumique).\n"
    "2) **Titre** : **rapport sans dimension**. Atomique : $n_A/\\sum n_i$ ; massique : $m_A/\\sum m_i$.\n"
    "Préfixes : 1 = 100 % ; 10⁻² = 1 % ; 10⁻³ = 1 ‰ (millièmes, utilisé par les métallurgistes) ; 10⁻⁶ = **ppm** (1 µg/g) ; 10⁻⁹ = **ppb** (1 ng/g) ; 10⁻¹² = **ppt** (1 pg/g), la **limite actuelle des techniques analytiques**.\n"
    "Pour se représenter 10⁻¹² : **3 ms dans la vie d'un centenaire**, ou **40 µm sur la circonférence de la Terre**.",
    definitions=[("ppm", "partie par million, 10⁻⁶."), ("ppb", "partie par milliard (billion), 10⁻⁹."), ("ppt", "partie par billion (trillion), 10⁻¹².")],
    formules=[("C_A^{atm} = \\frac{n_A}{V} \\qquad C_A = \\frac{m_A}{V}", ["$n_A$ : nombre d'atomes de A", "$m_A$ : masse de A (g)", "V : volume (cm³)"]),
              ("C_A^{atm} = \\frac{n_A}{\\sum_i n_i} \\qquad C_A = \\frac{m_A}{\\sum_i m_i}", ["titres atomique et massique (sans unité)"])],
    exemple=EX("Acier inox Fe-18Cr-12Ni-1,5Mn (titres massiques, slide 16). Calculer le titre atomique du chrome.",
        ["Pour 100 g : Fe 68,5 g ; Cr 18 g ; Ni 12 g ; Mn 1,5 g.", f"n = m/M : Fe {n['Fe']:.3f} ; Cr {n['Cr']:.3f} ; Ni {n['Ni']:.3f} ; Mn {n['Mn']:.3f} mol (total {tot:.3f}).".replace(".", ","),
         f"Titre atomique Cr = {n['Cr']:.3f}/{tot:.3f} = {at['Cr']:.1f} %.".replace(".", ",")],
        f"Cr ≈ {at['Cr']:.1f} % at. (Fe {at['Fe']:.1f} %, Ni {at['Ni']:.1f} %, Mn {at['Mn']:.1f} %) ; calcul vérifié avec Python.".replace(".", ","), "ajout IA (composition du slide 16)"),
    pieges=["Confondre concentration (avec unité) et titre (sans unité).", "Ne pas préciser % massique (wt %) ou % atomique (at %)."],
    liens=["Les limites de détection de chaque technique sont au [slide 14](#/cours/ch02/14)."])
slides["cdm:11"] = S("Exemple : la résolution de l'œil",
    "La **résolution** est la plus petite distance entre deux points qu'on voit encore séparés. Pour l'œil, c'est un **angle** : environ **1 minute d'arc** (1/60 de degré).\n"
    "La taille correspondante dépend de la distance : à 25 cm on sépare environ **0,1 mm**, à 1,25 m environ 0,5 mm, à 2,5 m environ 1 mm.\n"
    "Conclusion du slide : cela correspond à environ **0,1 mm sur un écran d'observation**. C'est pourquoi le grandissement d'un microscope doit amener les détails à au moins 0,1 mm sur l'écran.",
    definitions=[("Résolution angulaire", "plus petit angle α sous lequel deux points sont vus séparés."), ("Minute d'arc", "1' = 1/60° ≈ 2,9·10⁻⁴ rad.")],
    formules=[("d \\approx L\\,\\tan\\alpha \\approx L\\,\\alpha", ["d : plus petite distance séparée (m)", "L : distance d'observation (m)", "α : résolution angulaire (rad)"])],
    exemple=EX("Calculer la résolution de l'œil à 25 cm, puis le grandissement nécessaire pour voir des détails de 10 nm au MEB.",
        ["α = 1' = (1/60)° = 2,91·10⁻⁴ rad.", f"d = 0,25 m × 2,91·10⁻⁴ = 7,3·10⁻⁵ m ≈ {eye:.2f} mm (le slide arrondit à 0,1 mm).".replace(".", ",", 1).replace("0.07", "0,07"),
         "Grandissement : 0,1 mm / 10 nm = 10⁻⁴ / 10⁻⁸ = 10 000."],
        "Environ 0,07 mm à 25 cm ; il faut un grandissement d'environ ×10 000.", "ajout IA (calcul vérifié avec Python)"),
    pieges=["Oublier de convertir les minutes d'arc en radians."],
    liens=["Grandissement et résolution au MEB : [chapitre 4](#/cours/ch04)."])
slides["cdm:12"] = S("Résolution spatiale = volume d'où vient l'information",
    "Pour les techniques à **balayage** ou à **faisceau fixe**, la **résolution spatiale** correspond au **volume de l'échantillon qui émet le signal utile**.\n"
    "Elle a deux composantes, très variables d'une technique à l'autre (du nm au cm) :\n- **résolution latérale** : diamètre de la surface analysée ;\n- **résolution en profondeur** : épaisseur analysée.\n"
    "Volumes typiques : **fluorescence X ≈ cm³ ; microanalyse X ≈ µm³ ; STEM ≈ nm³**.\n"
    "Le schéma compare : la **microanalyse X** (une « boule » d'environ 1 µm sous la surface), la **spectrométrie Auger** (environ 10 nm de large, quelques nm de profondeur) et l'**XPS** (environ 100 µm de large, environ 10 nm de profondeur).",
    definitions=[("Résolution latérale", "taille de la zone analysée dans le plan de la surface."), ("Résolution en profondeur", "épaisseur d'où provient le signal.")],
    exemple=EX("On veut analyser une couche d'oxyde de 5 nm sur un métal. L'EDX (microanalyse X) convient-il ?",
        ["L'EDX analyse un volume d'environ 1 µm de profondeur.", "La couche de 5 nm ne représente que 5/1000 = 0,5 % du volume analysé : le signal du métal domine.", "Il faut une technique de surface (Auger, XPS : quelques nm)."],
        "Non : utiliser l'Auger ou l'XPS.", "ajout IA"),
    pieges=["Croire qu'une bonne résolution latérale implique une bonne résolution en profondeur : l'XPS a une mauvaise résolution latérale mais une excellente résolution en profondeur."],
    liens=["L'origine physique (poire d'interaction, libre parcours moyen) est au [chapitre 3](#/cours/ch03)."])
slides["cdm:13"] = S("Résolution latérale et en profondeur : comparaison des techniques",
    "Graphique à deux axes : **résolution latérale** (horizontal, de 1 Å à quelques mm) et **résolution en profondeur** (vertical, de la monocouche à 1 mm). Chaque technique occupe une zone :\n"
    "- **STM-AFM** et microsonde atomique : quelques Å, en surface ;\n- **STEM** : environ 1 nm latéral, quelques dizaines de nm de profondeur ;\n- **SIMS** : environ 1 nm en profondeur, résolution latérale moyenne ;\n"
    "- **ESCA-XPS** : en surface (quelques nm), mais large latéralement (µm à mm) ;\n- **EPMA** : environ 1 µm dans les deux directions ;\n- **SDL** et **XRF** : profondeurs de 10 µm à 1 mm ;\n- **analyses chimiques** : globales (mm et plus).",
    exemple=EX("Lire le graphique : quelle technique combine la meilleure résolution latérale et une analyse sur environ 1 µm de profondeur ?",
        ["Zone « 1 µm en profondeur » : EPMA.", "Sa résolution latérale est d'environ 1 µm aussi."],
        "L'EPMA (microsonde), environ 1 µm³.", "ajout IA (lecture du graphique)"),
    pieges=["Lire l'axe vertical à l'envers : vers le bas, on va plus profond (moins « surface »)."],
    liens=["Les mêmes valeurs sont dans le tableau du [slide 14](#/cours/ch02/14)."])
slides["cdm:14"] = S("Tableau comparatif des résolutions (à connaître)",
    "Le tableau à apprendre :\n"
    "(concentration minimale ; résolution latérale ; résolution en profondeur ; Δc/c)\n"
    "- **XRF** : 10⁻⁶ ; 1 à 10 mm ; 1 mm ; 0,1 %\n- **EPMA** : 10⁻⁴ ; 1 µm ; 1 µm ; 1 %\n- **XPS** : 10⁻³ ; 1 µm à 1 mm ; **1 nm** ; 10 à 30 %\n- **AES** : 10⁻² ; 0,1 à 10 µm ; **1 nm** ; 10 à 30 %\n- **EELS** : 10⁻⁴ ; 1 à 20 nm ; 50 nm ; 5 à 30 %\n- **SIMS** : **10⁻⁸** ; 0,1 à 1 µm ; **1 nm** ; 10 à 50 %\n"
    "Question du cours : **classer ces techniques en techniques de surface et de volume** (annotations manuscrites « volume » à côté de XRF et EPMA sur le scan).",
    definitions=[("Δc/c", "précision relative de la quantification (incertitude sur la concentration)."), ("Conc. minimale", "limite de détection (titre le plus faible mesurable).")],
    exemple=EX("Question du slide : classer en surface et volume.",
        ["**Surface** (profondeur ≈ 1 nm) : XPS, AES, SIMS : on y détecte des électrons ou des ions de basse énergie, qui ne sortent que des premières couches.",
         "**Volume** : XRF (1 mm), EPMA (1 µm) : on détecte des photons X, qui traversent la matière.",
         "**EELS** : traverse toute une lame mince (≈ 50 nm) : analyse en volume à l'échelle nanométrique."],
        "Surface : XPS, AES, SIMS. Volume : XRF, EPMA (et EELS sur lame mince).", "Cours CdM slide 14 (réponse proposée par IA, à vérifier)"),
    pieges=["Croire que l'XPS a une bonne résolution latérale.", "Oublier que la SIMS est la plus sensible (10⁻⁸) mais la moins précise (Δc/c jusqu'à 50 %)."],
    liens=["EPMA : [chapitre 5](#/cours/ch05) ; AES : [chapitre 6](#/cours/ch06) ; XPS : [chapitre 7](#/cours/ch07)."])
slides["cdm:15"] = S("3) La résolution spectrale (ou énergétique)",
    "La **résolution spectrale** est la capacité d'un système à **séparer deux rayonnements d'énergies très proches**.\n"
    "Chaîne de mesure : **source** (atome, nuage électronique, noyau : émission X, radioactive, électronique) → **instrument** (spectromètre) → **observateur**.\n"
    "- La raie a une **largeur naturelle** (largeur à mi-hauteur) due au **principe d'incertitude** : la durée de vie τ d'un état excité ou ionisé limite la précision sur l'énergie. Avec τ ≈ 10⁻¹⁵ s, ΔE < 1 eV.\n"
    "- Le spectromètre ajoute sa **propre dispersion** qui **élargit la raie**. D'où un risque d'erreur d'identification.\n"
    "Comparaison : **WDS (cristal monochromateur) ≈ 10 eV ; EDS (détecteur solide Si(Li)) ≈ 135 eV ; détecteur à scintillation ≈ 500 eV**. Sur la figure, Mn Kα et Mn Kβ sont bien séparés en WDS, mais s'élargissent beaucoup avec le Si(Li) et le scintillateur.",
    alertes=["Le slide écrit « τ·ΔE < h/2π ». La relation d'incertitude s'écrit habituellement **τ·ΔE ≳ ℏ** (≥). L'idée du slide (largeur naturelle ΔE ≈ ℏ/τ ≈ 0,66 eV, donc < 1 eV) reste juste. Notation à confirmer avec le professeur."],
    definitions=[("Largeur à mi-hauteur (FWHM)", "largeur d'un pic mesurée à la moitié de sa hauteur maximale."), ("WDS", "spectrométrie à dispersion de longueur d'onde (cristal + loi de Bragg)."), ("EDS / EDX", "spectrométrie à dispersion d'énergie (détecteur semi-conducteur).")],
    formules=[("\\tau\\,\\Delta E \\approx \\hbar = \\frac{h}{2\\pi} = 6{,}6\\cdot10^{-16}\\ \\text{eV·s}", ["τ : durée de vie de l'état excité (s)", "ΔE : largeur naturelle de la raie (eV)", "ℏ : constante de Planck réduite"])],
    exemple=EX("Largeur naturelle d'une raie si l'état ionisé vit τ = 10⁻¹⁵ s ?",
        ["ΔE ≈ ℏ/τ = 6,6·10⁻¹⁶ eV·s / 10⁻¹⁵ s.", "ΔE ≈ 0,66 eV."],
        "ΔE ≈ 0,7 eV < 1 eV : bien plus petit que la résolution de l'EDS (135 eV) ; c'est l'instrument qui limite.", "Cours CdM slide 15 (calcul vérifié avec Python)"),
    pieges=["Confondre résolution spectrale (en eV) et résolution spatiale (en m).", "Croire que la largeur mesurée d'un pic EDX est celle de la raie : c'est surtout l'élargissement du détecteur."],
    td=["edx-ex1"], liens=["Résolution de l'EDS mesurée dans le [TD EDX, question 1](#/cours/ch05) ; WDS et loi de Bragg : [chapitre 5](#/cours/ch05)."])
slides["cdm:16"] = S("Exemple : analyse d'un acier inoxydable (Fe-18Cr-12Ni-1,5Mn), WDS contre EDS",
    "Le même acier est analysé par deux spectromètres :\n- à gauche, **WDS** (dispersion de longueur d'onde, cristal **LiF**) : raies très fines, Fe Kα, Fe Kβ, Cr Kα, Ni Kα… et **Mn Kα séparée de Cr Kβ** ;\n"
    "- à droite, **EDS** (sélection d'énergie, détecteur solide **Si(Li)**) : pics larges ; **la séparation entre Mn Kα et Cr Kβ n'est pas possible** avec le détecteur solide.\n"
    "Morale : pour séparer des raies voisines, il faut une **bonne résolution spectrale** (WDS). L'EDS est plus rapide (tout le spectre d'un coup) mais moins résolu.",
    definitions=[("LiF", "fluorure de lithium, cristal analyseur courant en WDS (d(200) = 2,013 Å)."), ("Si(Li)", "diode silicium dopée au lithium : détecteur EDS classique.")],
    exemple=EX("Mn Kα = 5,899 keV et Cr Kβ = 5,947 keV. Peut-on les séparer en EDS (135 eV) ? en WDS (10 eV) ?",
        ["Écart : 5947 − 5899 = 48 eV.", "EDS : 48 eV < 135 eV : les deux pics se recouvrent.", "WDS : 48 eV > 10 eV : séparés. Avec un cristal LiF (2d = 4,026 Å), les angles de Bragg θ diffèrent d'environ 0,3° (31,5° et 31,2°)."],
        "Séparables en WDS, pas en EDS : c'est ce que montre le slide.", "ajout IA (énergies tabulées ; calcul vérifié avec Python)"),
    pieges=["Lire l'axe du spectre WDS comme une énergie croissante vers la droite : sur le spectre de gauche, la flèche indique que l'énergie augmente vers la **gauche** (axe en longueur d'onde)."],
    td=["edx-ex1"], liens=["Spectre EDS d'un acier inox (Cr, Fe, Ni) dans le [TD EDX](#/cours/ch05)."])
slides["cdm:17"] = S("Conclusion provisoire",
    "Bien utiliser les techniques expérimentales demande :\n1. une bonne connaissance de la **structure des milieux analysés** (atome, cristal : [chapitre 1](#/cours/ch01)) ;\n"
    "2. une bonne connaissance des **interactions rayonnement-matière** ([chapitre 3](#/cours/ch03)) ;\n3. pour chaque technique, la connaissance de ses **performances, ses limites et ses domaines d'application** (chapitres 4 à 8).",
    ajout_ia="C'est exactement l'ordre de révision conseillé sur la page d'accueil : 1 → 2 → 3 → techniques.",
    liens=["[Accueil : plan et ordre conseillé](#/)."])

td = {"exercices": []}
fiche = {
    "essentiel": ["Caractériser = savoir **quoi** (composition), **comment c'est lié** (environnement chimique, cristallographie) et **à quoi ça ressemble** (topographie, microstructure).",
                  "Analyse **globale** (mm³-cm³) ou **localisée** : ponctuelle (µm³, nm³), en surface (1-10 nm), en profondeur (profils).",
                  "Les techniques physiques mesurent un **spectre** : la position d'un pic identifie, son intensité quantifie.",
                  "**Résolution spatiale** = volume d'où vient le signal (latérale et en profondeur) ; surface : XPS, AES, SIMS ; volume : XRF, EPMA.",
                  "**Résolution spectrale** : WDS ≈ 10 eV < EDS ≈ 135 eV < scintillateur ≈ 500 eV."],
    "definitions": [{"terme": "Intensité, flux, comptage", "def": "I (cps), F = I/S (cps/cm²), N = I·t (coups)."},
                    {"terme": "Concentration / titre", "def": "par unité de volume (avec unité) / rapport sans dimension."},
                    {"terme": "ppm, ppb, ppt", "def": "10⁻⁶, 10⁻⁹, 10⁻¹² (ppt = limite actuelle)."},
                    {"terme": "Monocouche", "def": "≈ 10¹⁵ atomes/cm²."},
                    {"terme": "Résolution spectrale", "def": "capacité à séparer deux raies d'énergies voisines."}],
    "formules": [{"tex": "I = N/t \\qquad F = I/S", "symboles": ["I en cps ; F en cps/cm² ; N en coups ; t en s ; S en cm²"]},
                 {"tex": "C_A = \\frac{m_A}{\\sum m_i} \\qquad C_A^{atm} = \\frac{n_A}{\\sum n_i}", "symboles": ["titres massique et atomique"]},
                 {"tex": "\\tau\\,\\Delta E \\approx \\hbar", "symboles": ["largeur naturelle d'une raie ; ℏ = 6,6·10⁻¹⁶ eV·s"]}],
    "methode": ["Que cherche-t-on : éléments, liaisons, structure cristalline, image ?", "Où : surface (nm), volume (µm), point précis, profil ?", "Combien : majeur (> 1 %), mineur, trace (ppm) ?",
                "Comparer au tableau du slide 14 et choisir (ex. oxyde de surface → XPS ; inclusion de 2 µm → MEB-EDX ; traces de dopant → SIMS ; phase → DRX)."],
    "pieges": ["Confondre concentration et titre ; massique et atomique.", "Croire que l'XPS a une bonne résolution latérale.", "Mélanger résolution spatiale (m) et spectrale (eV).", "Oublier que l'EELS se fait sur lame mince.", "Oublier que l'AFM/STM et la SIMS ne sont pas couverts par les supports du dossier."],
    "a_apprendre": ["L'arbre des méthodes d'analyse (slide 7).", "Le tableau comparatif XRF, EPMA, XPS, AES, EELS, SIMS (slide 14) et le classement surface/volume.",
                    "I, F, N ; concentration et titre ; ppm, ppb, ppt.", "La résolution de l'œil (1', ≈ 0,1 mm).", "WDS 10 eV, EDS 135 eV, scintillateur 500 eV ; l'exemple Mn Kα / Cr Kβ."],
    "sources": "Cours_CdM_partie1, slides 1-17 (scan) ; Chap 2, slide 17.",
}
quiz = [
    Q("Laquelle est une technique d'analyse de **surface** ?", ["EPMA", "XRF", "XPS", "Analyse chimique globale"], 2, "XPS : résolution en profondeur ≈ 1 nm (slide 14)."),
    Q("Que vaut 1 ppm ?", ["10⁻³", "10⁻⁶", "10⁻⁹", "10⁻¹²"], 1, "ppm = 10⁻⁶ = 1 µg/g (slide 10)."),
    Q("Quelle technique a la plus faible limite de détection (10⁻⁸) ?", ["AES", "XPS", "EPMA", "SIMS"], 3, "SIMS : 10⁻⁸ (slide 14)."),
    Q("Résolution spectrale typique d'un détecteur EDS Si(Li) :", ["1 eV", "10 eV", "135 eV", "500 eV"], 2, "WDS 10 eV ; EDS 135 eV ; scintillateur 500 eV (slide 15)."),
    Q("Le flux F est :", ["un nombre de coups total", "une intensité par unité de surface", "une énergie par seconde", "un nombre de particules par volume"], 1, "F = I/S en cps/cm² (slide 9)."),
    Q("Un titre massique est :", ["une masse par volume (g/cm³)", "un rapport de masses sans dimension", "un nombre d'atomes par cm³", "une masse molaire"], 1, "Titre = rapport sans dimension (slide 10)."),
    Q("Volume typique analysé en microanalyse X (EPMA) :", ["1 nm³", "1 µm³", "1 mm³", "1 cm³"], 1, "Fluorescence X ≈ cm³ ; microanalyse X ≈ µm³ ; STEM ≈ nm³ (slide 12)."),
    Q("Pourquoi l'EDS ne sépare-t-il pas Mn Kα et Cr Kβ ?", ["Les raies n'existent pas", "Leur écart (≈ 50 eV) est plus petit que sa résolution (≈ 135 eV)", "Le Mn n'émet pas de rayons X", "Le WDS est moins résolu"], 1, "Slide 16 : seul le WDS (≈ 10 eV) les sépare."),
    Q("Résolution angulaire de l'œil :", ["1 degré", "1 minute d'arc", "1 seconde d'arc", "1 radian"], 1, "1' → ≈ 0,1 mm à 25 cm (slide 11)."),
    Q("Une monocouche correspond à environ :", ["10⁸ atomes/cm²", "10¹⁵ atomes/cm²", "10²³ atomes/cm²", "10¹⁵ atomes/cm³"], 1, "Slide 9 : 1 monocouche ≈ 10¹⁵ atomes/cm²."),
]
cartes = [("Classer XRF, EPMA, XPS, AES, SIMS en surface/volume", "Surface : XPS, AES, SIMS (≈ 1 nm). Volume : XRF (1 mm), EPMA (1 µm)."),
          ("Limites de détection XRF, EPMA, XPS, AES, EELS, SIMS", "10⁻⁶ ; 10⁻⁴ ; 10⁻³ ; 10⁻² ; 10⁻⁴ ; 10⁻⁸."),
          ("Résolution latérale de l'XPS ?", "1 µm à 1 mm (médiocre) ; en profondeur 1 nm (excellente)."),
          ("Intensité, flux, comptage ?", "I = N/t (cps) ; F = I/S (cps/cm²) ; N = I·t."),
          ("Concentration ou titre ?", "Concentration : par volume (atomes/cm³, g/cm³). Titre : rapport sans dimension."),
          ("ppm, ppb, ppt ?", "10⁻⁶ (µg/g), 10⁻⁹ (ng/g), 10⁻¹² (pg/g)."),
          ("Résolutions spectrales WDS, EDS, scintillateur ?", "≈ 10 eV ; ≈ 135 eV ; ≈ 500 eV."),
          ("Largeur naturelle d'une raie ?", "ΔE ≈ ℏ/τ ; τ ≈ 10⁻¹⁵ s → ΔE < 1 eV."),
          ("Volumes analysés : XRF, microanalyse X, STEM ?", "cm³ ; µm³ ; nm³."),
          ("Les 3 conditions d'une bonne utilisation des techniques ?", "Connaître la structure des milieux, les interactions rayonnement-matière, et les performances/limites de chaque technique.")]
write("ch02", slides, td, fiche, quiz, cartes, keys("cdm", range(1, 18)))

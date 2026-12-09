import math
from common import S, EX, Q, write, keys

# ---- calculs de contrôle ----
W = {"Cr": (5989, 574), "Ni": (8333, 855), "Cu": (8979, 932), "Fe": (7114, 710)}  # W_K, W_L3 (eV)
assert W["Cr"][0] - W["Cr"][1] == 5415 and W["Ni"][0] - W["Ni"][1] == 7478 and W["Cu"][0] - W["Cu"][1] == 8047
# Moseley Kα : E ≈ 10,2 (Z-1)² eV
mos = lambda Z: 10.2 * (Z - 1) ** 2
assert abs(mos(26) - 6375) < 1 and abs(mos(29) - 7997) < 1 and abs(mos(24) - 5396) < 1
# √E = A (Z - B) : A = √10,2 = 3,19 eV^1/2, B = 1
assert abs(math.sqrt(10.2) - 3.19) < 0.01
# Bragg WDX : LiF(200), 2d = 4,027 Å ; Fe Kα 6,404 keV
lam = 12.398 / 6.404; th = math.degrees(math.asin(lam / 4.027))
assert abs(lam - 1.936) < 0.001 and abs(th - 28.7) < 0.1
# résolution relative du détecteur
assert abs(0.150 / 0.85 - 0.176) < 0.001 and abs(0.150 / 8.26 - 0.018) < 0.001
# Ni/Cr ≈ 2 → fractions atomiques 2/3 et 1/3
assert abs(2 / 3 - 0.667) < 0.001
# paires électron-trou dans Si (3,8 eV) pour Fe Kα
assert round(6404 / 3.8) == 1685
# Écart Mn Kα / Cr Kβ
assert 5947 - 5899 == 48

L = lambda n: f"#/cours/ch05/{n}"
slides = {}
slides["edx:1"] = S("Page de titre : Microanalyse à la Sonde Électronique (EPMA)",
    "Cours de **microanalyse X par sonde électronique** (EPMA), M. Chérif, LSPM, Université Paris 13. On utilise les **rayons X** émis par l'échantillon sous le faisceau d'électrons (MEB ou microsonde) pour savoir **quels éléments** il contient et **en quelle quantité**.",
    definitions=[("EPMA", "Electron Probe Micro-Analysis : microanalyse par sonde électronique.")], liens=["Origine des rayons X : [chapitre 3, slide 24](#/cours/ch03/11)."])
slides["edx:2"] = S("EPMA : deux techniques, EDX et WDX",
    "L'EPMA est une **analyse chimique élémentaire** qui utilise les **rayons X caractéristiques** issus de la **désexcitation radiative** des atomes après l'interaction électrons-matériau. Deux façons de mesurer ces X :\n"
    "- **EDX** (*Energy Dispersive X-ray*) : microanalyse en **dispersion d'énergie** (un détecteur mesure directement l'énergie de chaque photon) ;\n- **WDX** (*Wavelength Dispersive X-ray*) : microanalyse en **dispersion de longueur d'onde** (un cristal trie les photons selon λ, loi de Bragg).\n"
    "L'image rappelle la poire d'interaction : les X caractéristiques viennent d'environ 1 µm.",
    definitions=[("Désexcitation radiative", "retour à l'état stable avec émission d'un photon X."), ("EDS / EDX", "les deux sigles désignent la même technique.")],
    exemple=EX("Pourquoi l'EPMA analyse-t-elle un volume d'environ 1 µm³ et non la seule surface ?", ["Les X caractéristiques sont produits dans presque toute la poire (≈ 1 µm).", "Les photons X traversent la matière et sortent de cette profondeur."], "Le signal vient de toute la poire : analyse de volume (≈ 1 µm³).", "ajout IA (lien chapitre 2)"),
    pieges=["Croire que l'EDX est une technique de surface."], liens=["Tableau des résolutions : [chapitre 2, slide 14](#/cours/ch02/14)."])
slides["edx:3"] = S("Les émissions caractéristiques : électrons Auger et rayons X",
    "Rappel : un électron incident ($E_0$) ionise la couche K (il cède ΔE > $E_K$). Le trou est comblé et l'atome se désexcite :\n- par **transition radiative** (probabilité **$\\omega_j$**) → **photon X** d'énergie $E_K - E_{L3}$ par exemple ;\n- par **transition Auger** (probabilité **$a_j$**) → **électron Auger** d'énergie $E_K - E_{L1} - E_{L2}$ par exemple.\n"
    "L'EPMA exploite la **première voie** (photons X) ; la spectrométrie Auger exploite la seconde.",
    formules=[("\\omega_j + a_j = 1", ["$\\omega_j$ : rendement de fluorescence du niveau j", "$a_j$ : rendement Auger"])],
    exemple=EX("Pour le carbone, $\\omega_K$ ≈ 0,003 ; pour le cuivre, $\\omega_K$ ≈ 0,44 (valeurs tabulées, ajout IA). Pourquoi l'EDX détecte-t-il mal le carbone ?", ["Carbone : sur 1000 ionisations K, seulement ≈ 3 donnent un photon X ; le reste donne des électrons Auger.", "Cuivre : ≈ 440 sur 1000 donnent un photon X.", "De plus, les X du carbone (0,28 keV) sont très absorbés (fenêtre du détecteur, échantillon)."],
        "Rendement de fluorescence très faible et forte absorption : le carbone est difficile à doser en EDX.", "ajout IA"),
    pieges=["Oublier que l'Auger domine pour les éléments légers."], td=["aes-ex1"], liens=["[Chapitre 3, slide 24](#/cours/ch03/11) ; Auger : [chapitre 6](#/cours/ch06)."])
slides["edx:4"] = S("Raies Kα1, Kα2, Kβ1 : énergies",
    "Un électron incident d'énergie **$E_0 > W_K$** crée une **lacune** en K. La lacune est **comblée par réarrangement** des électrons :\n- **Kα1** : $E_1 = W_K - W_{L3}$ (électron venant de L3) ;\n- **Kα2** : $E_2 = W_K - W_{L2}$ (venant de L2) ;\n- **Kβ1** : $E_3 = W_K - W_{M3}$ (venant de M3).\n"
    "On place dans le microscope un **détecteur de photons X** qui mesure **leur énergie et leur nombre pour chaque énergie** : c'est le spectre.",
    formules=[("E_{K\\alpha_1} = W_K - W_{L3} \\quad E_{K\\alpha_2} = W_K - W_{L2} \\quad E_{K\\beta_1} = W_K - W_{M3}", ["W : énergies de liaison des niveaux (eV)", "E : énergie du photon émis (eV)"])],
    exemple=EX("Calculer Cr Kα1 et Ni Kα1 avec les énergies de liaison (Cr : $W_K$ = 5989, $W_{L3}$ = 574 eV ; Ni : 8333 et 855 eV).", ["Cr : 5989 − 574 = 5415 eV.", "Ni : 8333 − 855 = 7478 eV."], "Cr Kα ≈ 5,41 keV ; Ni Kα ≈ 7,48 keV (pics E et B du TD).", "ajout IA (préparation du TD EDX ; vérifié avec Python)"),
    pieges=["Oublier la condition $E_0 > W_K$ : sans elle, pas de raie K."], td=["edx-ex1"], liens=["[Chapitre 1, slide 12 (table)](#/cours/ch01/9)."])
slides["edx:5"] = S("Spectre X : raies caractéristiques et fond continu",
    "Le spectre X contient deux composantes :\n- le **fond continu** (**rayonnement de freinage**), dû aux **interactions électron-noyau** ;\n- le **spectre caractéristique** (les pics), dû aux **interactions électron-électron** : **transfert d'un électron entre le niveau ionisé et un niveau supérieur donneur**.\n"
    "**Toutes les transitions ne sont pas autorisées** (diagramme des niveaux K, L, M, N avec les transitions α, β, γ…).",
    exemple=EX("Pourquoi le fond continu gêne-t-il la détection des éléments à faible teneur ?", ["Un élément peu abondant donne un petit pic.", "Ce pic se superpose au fond continu ; s'il est plus petit que les fluctuations du fond, on ne le voit pas."], "Le fond fixe la limite de détection (≈ 0,1 % en EDX).", "ajout IA"),
    pieges=["Attribuer un pic au fond continu : le fond n'a pas de pics."], liens=["[Chapitre 3, slide 23](#/cours/ch03/10)."])
slides["edx:6"] = S("Notation de Siegbahn des raies d'émission X",
    "Même tableau qu'au chapitre 3 : nom des raies K et L selon la transition (Kα1 = L3 → K, Kα2 = L2 → K, Kβ1 = M3 → K, Lα1 = M5 → L3, Lβ1 = M4 → L2…). Les transitions interdites sont en tirets.",
    td=["edx-ex1"], liens=["Explication détaillée : [chapitre 3, slide 25](#/cours/ch03/12)."])
slides["edx:7"] = S("Rayons X du fond continu : Bremsstrahlung",
    "Animation (« Contin~1.mov », non disponible ici) : un électron qui passe près d'un noyau est **freiné et dévié** ; l'énergie perdue part sous forme d'un **photon X d'énergie quelconque** (de 0 à $E_0$). C'est le **Bremsstrahlung** (« rayonnement de freinage » en allemand).",
    ajout_ia="L'intensité du fond continu augmente avec Z (loi de Kramers : I ∝ Z (E₀ − E)/E).",
    formules=[("I(E) \\propto Z\\,\\frac{E_0 - E}{E}", ["I : intensité du fond à l'énergie E", "Z : numéro atomique", "$E_0$ : énergie des électrons incidents", "loi de Kramers, ajout IA"])],
    pieges=["Croire que le fond continu dépasse $E_0$."], liens=[f"[Slide 12]({L(12)})."])
slides["edx:8"] = S("Rayons X caractéristiques : raies K", "Animation (« K.mov », non disponible ici) : un électron de la couche **K** est éjecté, puis un électron de L (ou M) vient combler le trou : émission d'un photon **K** (Kα ou Kβ).", td=["edx-ex1"], liens=[f"[Slide 4]({L(4)})."])
slides["edx:9"] = S("Rayons X caractéristiques : raies L", "Animation (« L.mov », non disponible ici) : le trou est créé en couche **L** et comblé par un électron de M ou N : émission d'un photon **L** (Lα, Lβ…), moins énergétique que les raies K du même élément.",
    exemple=EX("Pour le cuivre, comparer Kα et Lα.", ["Cu Kα ≈ 8,04 keV.", "Cu Lα ≈ 0,93 keV (slide 15)."], "Lα est environ 9 fois moins énergétique que Kα.", "Cours EDX slide 15"), liens=[f"[Slide 15]({L(15)})."])
slides["edx:10"] = S("Rayons X caractéristiques : raies M", "Animation (« M.mov », non disponible ici) : trou en couche **M** comblé par un électron de N : raies **M**, de faible énergie, utiles pour les éléments **lourds** (Au, Pb, W…).",
    ajout_ia="Exemple : au MEB à 20 kV, l'or (W_K = 80,7 keV) s'analyse par sa raie Mα (≈ 2,12 keV) ou Lα (≈ 9,71 keV).", liens=["Énergies des éléments lourds : [chapitre 1, slide 13](#/cours/ch01/10)."])
slides["edx:11"] = S("Énergie des rayons X : loi de Moseley",
    "**Loi de Moseley** : la racine de l'énergie d'une raie varie **linéairement avec Z** : $E^{1/2} = A\\,(Z - B)$, où A et B sont des constantes (une par série K, L, M).\n"
    "Le graphique (λ en fonction du numéro atomique) montre trois droites K, L, M : plus Z augmente, plus λ diminue (E augmente).\nRappel : $E = hc/\\lambda$.",
    ajout_ia="Pour les raies Kα : A ≈ 3,19 eV^1/2 et B ≈ 1, soit $E_{K\\alpha} \\approx 10{,}2\\,(Z-1)^2$ eV. La loi de Moseley a permis de classer les éléments par Z (1913).",
    formules=[("\\sqrt{E} = A\\,(Z - B) \\qquad E = \\frac{hc}{\\lambda}", ["E : énergie de la raie (eV)", "Z : numéro atomique", "A, B : constantes de la série", "λ : longueur d'onde"])],
    exemple=EX("Avec $E_{K\\alpha} \\approx 10{,}2\\,(Z-1)^2$ eV, estimer Fe Kα (Z = 26) et Cr Kα (Z = 24).", ["Fe : 10,2 × 25² = 10,2 × 625 = 6375 eV (tabulé : 6404 eV).", "Cr : 10,2 × 23² = 10,2 × 529 = 5396 eV (tabulé : 5415 eV)."], "≈ 6,38 keV et 5,40 keV : écart < 0,5 %.", "ajout IA (vérifié avec Python)"),
    pieges=["Écrire E proportionnel à Z (c'est √E qui est linéaire en Z)."], td=["edx-ex1"], liens=["Schéma de Moseley dans les fiches de révision."])
slides["edx:12"] = S("Spectre en énergie : lecture d'un spectre EDX",
    "Un **spectre RX typique en énergie** (spectre dispersif) montre :\n- un **pic zéro** (bruit électronique, sans signification) ;\n- des **raies L** à basse énergie ;\n- des **raies K** (Kα, Kβ) ;\n- le **Bremsstrahlung** (fond continu).\n"
    "**Résolution en énergie** = **largeur à mi-hauteur (FWHM)** d'une raie : **ΔE ≈ 100 à 150 eV**.",
    definitions=[("FWHM", "Full Width at Half Maximum : largeur d'un pic à la moitié de sa hauteur."), ("Pic zéro", "pic de bruit à 0 keV, à ignorer.")],
    exemple=EX("TD EDX, question 1 : comment évaluer ΔE sur le spectre ?", ["Choisir des pics fins non saturés (I, E, A).", "Mesurer la hauteur maximale, tracer la mi-hauteur, mesurer la largeur à cet endroit.", "On trouve ≈ 0,15 keV pour tous ces pics."], "ΔE ≈ 150 eV, presque indépendant de E.", "TD EDX, question 1 (correction proposée par IA, à vérifier)"),
    pieges=["Mesurer la largeur à la base du pic au lieu de la mi-hauteur.", "Utiliser le pic saturé B (sommet tronqué)."], td=["edx-ex1"], liens=["Résolutions EDS/WDS : [chapitre 2, slide 15](#/cours/ch02/15)."])
slides["edx:13"] = S("Le détecteur EDX",
    "Le détecteur comprend : un **collimateur**, une **fenêtre** (en **béryllium** ou **organique**), une **diode Si(Li) ou Ge**, et un **transistor FE** (à effet de champ).\n"
    "- **La diode** est une **jonction p-n** : chaque photon X y crée des **paires électron-trou** ; leur nombre est proportionnel à l'énergie du photon.\n- **Le transistor FE** **convertit cette charge en tension**.",
    alertes=["Le slide développe « FE Transistor » en « Field Emission Transistor ». Il s'agit d'un **FET (Field Effect Transistor)**, transistor à effet de champ."],
    ajout_ia="Dans le silicium, il faut ≈ 3,8 eV pour créer une paire. Un photon Fe Kα (6404 eV) crée donc ≈ 1700 paires. La diode est refroidie (azote liquide ou effet Peltier) pour réduire le bruit. Les détecteurs modernes sont souvent des SDD (Silicon Drift Detector).",
    exemple=EX("Combien de paires électron-trou crée un photon Fe Kα (6404 eV) dans le silicium (3,8 eV par paire) ?", ["N = 6404 / 3,8 = 1685 paires."], "≈ 1700 paires ; la fluctuation de ce nombre élargit le pic (d'où ΔE ≈ 130-150 eV).", "ajout IA (vérifié avec Python)"),
    pieges=["Oublier que la fenêtre de Be absorbe les X de faible énergie (éléments légers mal détectés)."], liens=[f"[Slide 14]({L(14)})."])
slides["edx:14"] = S("Processeur d'impulsions et temps de traitement",
    "Le **processeur d'impulsions** **mesure l'énergie** de chaque photon X, **enlève le bruit** et **discrimine les événements individuels**.\n"
    "Le **process time** est le temps de comptage d'un événement :\n- **temps long** : **bonne résolution**, **faible vitesse de comptage** → pour l'**analyse quantitative** ;\n- **temps court** : **faible résolution**, **grande vitesse de comptage** → pour la **cartographie (mapping)**.",
    definitions=[("Temps mort", "temps pendant lequel le détecteur traite un photon et ne peut pas en compter un autre (ajout IA).")],
    exemple=EX("On veut doser précisément 2 % de Mn dans un acier. Process time long ou court ?", ["Il faut séparer au mieux les pics et bien mesurer leur aire.", "Analyse quantitative → temps long."], "Process time long.", "ajout IA"),
    pieges=["Inverser : temps court = cartographie rapide, pas analyse précise."], liens=[f"Cartographie : [slide 17]({L(17)})."])
slides["edx:15"] = S("Application : identifier l'élément d'un spectre EDX",
    "Exercice du cours : identifier l'élément d'un spectre qui montre **Lα à 929 eV**, **Kα à 8041 eV** et **Kβ à 8905 eV**, plus le fond continu (et une coupure à basse énergie due à l'**absorption par la fenêtre**).",
    exemple=EX("Identifier l'élément.", ["Kα = 8041 eV : dans la table, le cuivre a $W_K$ = 8979 eV et $W_{L3}$ = 932 eV, donc Kα ≈ 8979 − 932 = 8047 eV.", "Kβ = 8905 eV ≈ $W_K - W_{M3}$ = 8979 − 75 = 8904 eV.", "Lα = 929 eV ≈ $W_{L3} - W_{M5}$ ≈ 932 − 2 = 930 eV.", "Moseley : 10,2 × (29 − 1)² = 7997 eV, cohérent."],
        "C'est le **cuivre** (Z = 29).", "Cours EDX slide 15 (réponse proposée par IA, à vérifier)"),
    pieges=["Ne regarder qu'un seul pic : la cohérence Kα/Kβ/Lα confirme l'identification."], td=["edx-app", "edx-ex1"], liens=["[Chapitre 1, slide 12 (table)](#/cours/ch01/9)."])
slides["edx:16"] = S("Exemple : alliage CoCr (Stellite) pour prothèse dentaire",
    "**Stellite** : famille d'alliages de **cobalt**, **amagnétiques** et **résistants à la corrosion** (ici une prothèse dentaire).\n"
    "Le spectre EDS identifie **Co, Cr, Mo, W, Ga, Fe**. Le tableau compare les **concentrations massiques** du fabricant et les **moyennes EDS** :\n"
    "Co 59,0 / 62,5 ; Cr 25,5 / 25,3 ; Mo 5,5 / 4,2 ; W 5,0 / 4,4 ; Ga 3,2 / 2,7 ; Nb, Fe, B, Si < 1.\nL'EDS retrouve bien la composition, à quelques % près.",
    exemple=EX("Calculer l'écart relatif sur le cobalt et sur le molybdène.", ["Co : (62,5 − 59,0)/59,0 = +5,9 %.", "Mo : (4,2 − 5,5)/5,5 = −24 %."], "Bon accord pour les éléments majeurs, plus d'écart pour les mineurs (Δc/c plus grand).", "ajout IA (d'après le tableau du slide)"),
    pieges=["Oublier que B (bore) est très difficile à doser en EDX (élément très léger)."], liens=[f"Cartographie du même alliage : [slide 18]({L(18)})."])
slides["edx:17"] = S("Imagerie par EDS : cartographie élémentaire d'une fonte",
    "(Slide numéroté 18 dans le PDF : la numérotation saute de 16 à 18.)\n"
    "Exemple : une **fonte** (alliage fer-carbone avec plus de 2 % de C ; fonte grise + un peu de Si). On balaie la zone et on compte, en chaque point, les X de chaque élément : **carte C**, **carte Si**, **carte Fe**, à côté de l'image MEB.\n"
    "Les **nodules de graphite** (taches noires en MEB) sont **riches en C** (rouge sur la carte C) et **pauvres en Fe** (noirs sur la carte Fe) ; Si est réparti dans la matrice.",
    definitions=[("Cartographie X", "image de la répartition d'un élément, obtenue en balayant le faisceau et en comptant ses photons X en chaque point.")],
    exemple=EX("Sur la carte Fe, les nodules sont noirs. Pourquoi ?", ["Les nodules sont du graphite (carbone presque pur).", "Ils ne contiennent pas de fer, donc aucun photon Fe Kα n'en sort."], "Absence de fer dans les nodules de graphite.", "ajout IA"),
    pieges=["Interpréter une carte X comme une mesure quantitative précise : c'est surtout qualitatif."], liens=[f"Process time court pour le mapping : [slide 14]({L(14)})."])
slides["edx:18"] = S("Cartographie de l'alliage CoCr",
    "(Slide numéroté 19 dans le PDF.) Cartes élémentaires de l'alliage CoCr : **Co, Cr, Mo, W, Ga, Fe**. D'après la légende (thèse d'A.-S. Vaillant-Corroy), les **espaces interdendritiques** sont **plus riches en W et Mo**, mais **plus pauvres en Co et Cr**.",
    exemple=EX("Pourquoi W et Mo se concentrent-ils entre les dendrites ?", ["Pendant la solidification, les dendrites se forment d'abord avec une composition proche de Co-Cr.", "Les éléments lourds rejetés par le solide s'accumulent dans le liquide restant, qui se solidifie en dernier entre les dendrites (ségrégation)."], "Ségrégation de solidification.", "ajout IA"),
    liens=["Contraste dendritique en électrons rétrodiffusés : [chapitre 3, slide 26](#/cours/ch03/13)."])
slides["edx:19"] = S("WDX : spectrométrie à dispersion de longueur d'onde",
    "(Slide numéroté 20 dans le PDF.) Les RX émis par l'échantillon **frappent un cristal monochromateur** orienté de façon qu'un plan choisi soit parallèle à sa surface. Pour une distance réticulaire **d** et une longueur d'onde **λ** données, il existe un **angle θ** où les RX sont fortement diffractés (**loi de Bragg**) : $n\\lambda = 2d\\sin\\theta$.\n"
    "On mesure l'**intensité des RX en fonction de l'angle** avec un **compteur**. Le cristal et le compteur tournent pour balayer les λ.",
    formules=[("n\\,\\lambda = 2\\,d\\,\\sin\\theta", ["λ : longueur d'onde du photon (Å)", "d : distance réticulaire du cristal (Å)", "θ : angle de Bragg", "n : ordre"])],
    exemple=EX("Cristal LiF (200), 2d = 4,027 Å. À quel angle θ détecte-t-on Fe Kα (6,404 keV) ?", ["λ = 12,398/6,404 = 1,936 Å.", "sin θ = λ/(2d) = 1,936/4,027 = 0,4808.", "θ = 28,7°."], "θ ≈ 28,7°.", "ajout IA (vérifié avec Python)"),
    pieges=["Oublier de convertir l'énergie en longueur d'onde avant d'appliquer Bragg."], liens=["Loi de Bragg : [chapitre 3, slide 34](#/cours/ch03/21) ; DRX : [chapitre 8](#/cours/ch08)."])
slides["edx:20"] = S("WDX : domaine de longueurs d'onde et plusieurs cristaux",
    "(Slide numéroté 21 dans le PDF.) **Pour une valeur de d donnée**, on ne mesure qu'un **intervalle limité de λ** (car sin θ ≤ 1 et les angles accessibles sont limités). **Pour élargir cet intervalle, on utilise plusieurs cristaux** de d différents.",
    ajout_ia="Cristaux courants : LiF (2d ≈ 4,03 Å, éléments lourds), PET (2d ≈ 8,74 Å), TAP (2d ≈ 25,8 Å, éléments légers), multicouches pour B, C, N, O.",
    exemple=EX("Peut-on mesurer O Kα (0,525 keV, λ = 23,6 Å) avec un cristal LiF (2d = 4,03 Å) ?", ["Il faudrait sin θ = λ/(2d) = 23,6/4,03 = 5,9 > 1.", "Impossible."], "Non : il faut un cristal de grand d (multicouche, TAP…).", "ajout IA"),
    pieges=["Croire qu'un seul cristal couvre tous les éléments."], liens=[f"[Slide 21]({L(21)})."])
slides["edx:21"] = S("Comparaison EDX-WDX (tableau à connaître)",
    "(Slide numéroté 22 dans le PDF.)\n"
    "- **Efficacité de collecte** : WDX **faible** (angle solide ≈ 0,001 sr) ; EDX **élevée** (0,005-0,1 sr, détecteur proche de l'échantillon).\n"
    "- **Courant de faisceau** : WDX **élevé** (≥ 10⁻⁸ A) ; EDX **faible** (jusqu'à 10⁻¹⁰ A).\n"
    "- **Résolution** : WDX **bonne** (≈ **5-10 eV**) ; EDX **dépend de l'énergie**, typiquement **< 133 eV** à Mn Kα (5,9 keV).\n"
    "- **Limite de détection** : WDX **< 0,01 %** (quelques ppm possibles) ; EDX **0,1-0,5 %**.\n"
    "- **Vitesse** : WDX **lent** (un élément à la fois par cristal : détection **série**) ; EDX **rapide** (tous les éléments en même temps : détection **parallèle**).\n"
    "- **Analyse quantitative** : WDX **facile** (pic moins le fond) ; EDX **complexe** (déconvolution des pics, soustraction du fond).",
    exemple=EX("Choisir EDX ou WDX : a) identifier rapidement les phases d'une inclusion inconnue ; b) doser 200 ppm de Nb dans un acier.", ["a) On ne sait pas quels éléments chercher : il faut tout le spectre vite → **EDX**.", "b) 200 ppm = 0,02 % < limite EDX (0,1 %) → **WDX** (limite < 0,01 %)."], "a) EDX ; b) WDX.", "ajout IA"),
    pieges=["Dire que le WDX est plus rapide.", "Oublier que le WDX demande un fort courant (dégâts possibles sur l'échantillon)."], td=["edx-ex1"], liens=["Exemple Mn Kα / Cr Kβ : [chapitre 2, slide 16](#/cours/ch02/16)."])

td = {"exercices": [
    {"id": "edx-app", "titre": "Cours EDX, application : identifier un élément", "doc": "edx", "pages": [15], "corrige_prof": False,
     "enonce_texte": "Identifier l'élément représenté par ce spectre de photons X émis par désexcitation radiative suite à une interaction avec un faisceau d'électrons (spectre EDX). Pics : Lα 929 eV ; Kα 8041 eV ; Kβ 8905 eV.",
     "slides_lies": [f"[EDX slide 15]({L(15)})", f"[EDX slide 4 : raies K]({L(4)})", "[Chap 2 slide 12 : table des énergies](#/cours/ch01/9)"],
     "questions": [{"num": "1", "texte": "Identifier l'élément.", "etapes": ["Chercher dans la table l'élément dont $W_K - W_{L3}$ ≈ 8041 eV : le cuivre (8979 − 932 = 8047 eV).", "Vérifier Kβ : $W_K - W_{M3}$ ≈ 8979 − 75 = 8904 eV ≈ 8905 ✓.", "Vérifier Lα : ≈ $W_{L3} - W_{M5}$ ≈ 930 eV ≈ 929 ✓.", "Moseley : 10,2 × (29 − 1)² ≈ 8000 eV ✓."], "resultat": "Cuivre (Z = 29).", "verif": "différences d'énergies refaites avec Python."}]},
    {"id": "edx-ex1", "titre": "TD EDX : analyse d'un matériau composite en EPMA par EDS", "doc": "td_edx", "pages": [2, 3], "corrige_prof": False,
     "enonce_texte": "La figure est le spectre en énergie des photons X émis entre 0,4 et 10 keV lors du bombardement d'un matériau composite à matrice métallique par des électrons de 25 keV. On y observe neuf pics caractéristiques notés de A à I. Le sommet du pic B est tronqué par saturation de la chaîne de mesure, et le pic à très basse énergie est dû au bruit électronique.\n1- Évaluer la résolution en énergie ΔE du détecteur et montrer qu'elle dépend peu de l'énergie E des photons.\n2- En admettant qu'il s'agit a priori des raies K, identifier les éléments correspondant aux pics principaux A, B, D et E.\n3- Évaluer approximativement le rapport des concentrations atomiques respectives de ces éléments dans la région analysée.",
     "alertes": ["Les positions des pics ont été **lues à l'œil** sur la figure (incertitude ≈ ±0,05 keV). Vérifiez sur votre exemplaire imprimé, en particulier le pic A : vers 8,26 keV (Ni Kβ, attribution retenue) ou vers 8,04 keV (Cu Kα) ?"],
     "slides_lies": [f"[EDX slide 12 : résolution]({L(12)})", f"[EDX slide 4 : raies K]({L(4)})", f"[EDX slide 11 : Moseley]({L(11)})", f"[EDX slide 21 : EDX/WDX]({L(21)})"],
     "questions": [
        {"num": "1", "texte": "Évaluer la résolution en énergie ΔE et montrer qu'elle dépend peu de E.",
         "etapes": ["Lecture des pics (≈ ±0,05 keV) : I ≈ 0,85 ; H ≈ 1,49 ; G ≈ 1,74 ; F ≈ 3,7 ; E ≈ 5,41 ; D ≈ 5,95 ; C ≈ 6,4 ; B ≈ 7,4 (saturé) ; A ≈ 8,2 keV.",
                    "Mesurer la **largeur à mi-hauteur** de pics fins non saturés : I (0,85 keV), E (5,4 keV), A (8,2 keV). On trouve ≈ 0,15 keV (entre 0,1 et 0,2 keV) pour chacun.",
                    "Donc **ΔE ≈ 150 eV**, conforme au cours (100-150 eV).",
                    "E est multiplié par ≈ 10 entre I et A, alors que ΔE reste presque le même : **ΔE dépend peu de E**. La résolution relative ΔE/E passe de ≈ 18 % (0,85 keV) à ≈ 2 % (8,2 keV).",
                    "Ajout IA : en réalité ΔE croît lentement, environ comme √E (statistique du nombre de paires électron-trou + bruit électronique)."],
         "resultat": "ΔE ≈ 150 eV, à peu près constant sur 0,8-8 keV.", "verif": "rapports ΔE/E calculés avec Python."},
        {"num": "2", "texte": "Identifier les éléments des pics A, B, D et E (raies K).",
         "etapes": ["E ≈ 5,41 keV = **Cr Kα** (Cr : 5989 − 574 = 5415 eV).", "D ≈ 5,95 keV = **Cr Kβ** ; le rapport de hauteurs D/E ≈ 0,13 est le rapport Kβ/Kα attendu : même élément.",
                    "B ≈ 7,47 keV = **Ni Kα** (Ni : 8333 − 855 = 7478 eV).", "A ≈ 8,26 keV = **Ni Kβ**.",
                    "Moseley confirme : Cr (Z = 24) ≈ 10,2 × 23² = 5,40 keV ; Ni (Z = 28) ≈ 10,2 × 27² = 7,44 keV.",
                    "Conclusion : matrice **alliage Ni-Cr**. Petits pics (hors question, proposition) : I = Ni Lα (0,85), H = Al Kα (1,49), G = Si Kα (1,74), C = Fe Kα (6,40), F ≈ Ca Kα (3,69, incertain). Al et Si viennent probablement du **renfort** du composite (hypothèse)."],
         "resultat": "A = Ni Kβ ; B = Ni Kα ; D = Cr Kβ ; E = Cr Kα.", "verif": "énergies calculées avec la table des énergies de liaison (Python)."},
        {"num": "3", "texte": "Évaluer le rapport des concentrations atomiques.",
         "etapes": ["B (Ni Kα) est saturé : on ne peut pas l'utiliser.", "On compare les **Kβ**, non saturés : A (Ni Kβ) est environ **2 fois** plus haut que D (Cr Kβ).",
                    "En première approximation (mêmes sections efficaces, rendements de fluorescence et absorption négligés) : $C_{Ni}/C_{Cr} \\approx I_A/I_D \\approx 2$.",
                    "Vérification : I(Ni Kα) estimée = $I_A/0{,}13$ ≈ 2,2 × $I_E$ : même ordre de grandeur.",
                    "Soit environ **Ni 2/3 (67 %), Cr 1/3 (33 %)** en atomes. C'est un ordre de grandeur : une vraie analyse quantitative demande des **témoins** et des **corrections ZAF** (numéro atomique, absorption, fluorescence ; ajout IA)."],
         "resultat": "Ni/Cr ≈ 2 (≈ 67 % Ni, 33 % Cr atomique), estimation grossière."},
     ]},
]}
fiche = {
    "essentiel": ["L'EPMA analyse les **éléments** grâce aux **photons X caractéristiques** émis sous le faisceau d'électrons (volume ≈ 1 µm³).",
                  "Raies : Kα1 = $W_K - W_{L3}$, Kα2 = $W_K - W_{L2}$, Kβ1 = $W_K - W_{M3}$ ; il faut $E_0 > W$ du niveau.",
                  "**Moseley** : $\\sqrt E = A(Z-B)$ ; Kα ≈ 10,2 (Z − 1)² eV.",
                  "**EDX** : diode Si(Li) (paires électron-trou), rapide, tous les éléments à la fois, ΔE ≈ 130-150 eV, limite 0,1-0,5 %.",
                  "**WDX** : cristal + loi de Bragg $n\\lambda = 2d\\sin\\theta$, ΔE ≈ 5-10 eV, limite < 0,01 %, lent (un élément à la fois)."],
    "definitions": [{"terme": "Fond continu (Bremsstrahlung)", "def": "rayonnement de freinage, de 0 à E₀."}, {"terme": "FWHM", "def": "largeur à mi-hauteur : mesure la résolution."},
                    {"terme": "Process time", "def": "long = résolution (quantitatif) ; court = vitesse (cartographie)."}, {"terme": "Cartographie X", "def": "carte de répartition d'un élément."}],
    "formules": [{"tex": "E_{K\\alpha_1} = W_K - W_{L3}", "symboles": ["énergies de liaison (eV)"]}, {"tex": "\\sqrt{E} = A(Z-B)", "symboles": ["loi de Moseley"]},
                 {"tex": "n\\lambda = 2d\\sin\\theta \\qquad \\lambda(\\text{Å}) = 12{,}398/E(\\text{keV})", "symboles": ["WDX"]}, {"tex": "\\frac{C_A}{C_B} \\approx \\frac{I_A}{I_B}", "symboles": ["estimation grossière (sans corrections ZAF)"]}],
    "methode": ["Identifier un spectre : 1) ignorer le pic zéro ; 2) partir du plus grand pic, chercher l'élément (table ou Moseley) ; 3) confirmer par son Kβ (≈ +10 %, ≈ 10 fois plus petit) ou ses raies L ; 4) passer aux pics restants.",
                "Mesurer ΔE : largeur à mi-hauteur de pics non saturés.", "Quantifier grossièrement : rapport d'intensités de raies comparables (Kα/Kα ou Kβ/Kβ), en évitant les pics saturés."],
    "pieges": ["Croire que l'EDX est une technique de surface.", "Utiliser un pic saturé pour quantifier.", "Confondre Kα et Kβ (Kβ est plus énergétique).", "Oublier que l'EDX sépare mal les raies à < 130 eV l'une de l'autre (Mn Kα / Cr Kβ).", "Utiliser Bragg avec E au lieu de λ."],
    "a_apprendre": ["Schéma ionisation → photon X / Auger.", "Formules Kα1, Kα2, Kβ1.", "Loi de Moseley.", "Fond continu et raies caractéristiques.", "Détecteur EDX (fenêtre, Si(Li), FET) et process time.", "Principe du WDX (Bragg) et le tableau EDX/WDX.", "La correction du TD EDX et l'application du cuivre."],
    "sources": "EDX-MC 2020-2021, slides 1-21 (numérotation du PDF décalée d'un cran à partir de la page 17) ; TD EPMA par EDS.",
}
quiz = [
    Q("Énergie de la raie Kα1 :", ["$W_K - W_{L2}$", "$W_K - W_{L3}$", "$W_K - W_{M3}$", "$W_{L3} - W_{M5}$"], 1, "Slide 4."),
    Q("Selon Moseley, quelle grandeur varie linéairement avec Z ?", ["E", "√E", "E²", "1/E"], 1, "Slide 11 : $E^{1/2} = A(Z-B)$."),
    Q("Résolution typique d'un détecteur EDX :", ["≈ 1 eV", "≈ 10 eV", "≈ 100-150 eV", "≈ 1 keV"], 2, "Slide 12."),
    Q("Pour une cartographie rapide, on choisit un process time :", ["long", "court", "nul", "indifférent"], 1, "Slide 14."),
    Q("Un spectre montre Kα = 8,04 keV, Kβ = 8,90 keV, Lα = 0,93 keV. Élément ?", ["Fe", "Ni", "Cu", "Zn"], 2, "Slide 15 : cuivre."),
    Q("Le WDX trie les photons grâce à :", ["une diode Si(Li)", "un cristal et la loi de Bragg", "un champ magnétique", "un scintillateur"], 1, "Slide 19."),
    Q("Limite de détection typique du WDX :", ["< 0,01 %", "0,1-0,5 %", "1 %", "10 %"], 0, "Slide 21."),
    Q("Quel avantage a l'EDX sur le WDX ?", ["meilleure résolution", "détection parallèle de tous les éléments", "meilleure limite de détection", "quantification plus simple"], 1, "Slide 21."),
    Q("Dans le TD EDX, D/E ≈ 0,13 suggère que :", ["D et E sont deux éléments différents", "D est le Kβ du même élément que E (Kα)", "D est un pic de bruit", "E est saturé"], 1, "Rapport Kβ/Kα typique."),
    Q("Le fond continu d'un spectre X s'étend :", ["de 0 à E₀", "uniquement autour des pics", "au-delà de E₀", "de E₀ à 2E₀"], 0, "Bremsstrahlung, slides 5 et 7."),
]
cartes = [("EDX et WDX : significations ?", "Energy / Wavelength Dispersive X-ray (dispersion d'énergie / de longueur d'onde)."),
          ("Kα1, Kα2, Kβ1 ?", "$W_K - W_{L3}$ ; $W_K - W_{L2}$ ; $W_K - W_{M3}$."),
          ("Loi de Moseley ?", "$\\sqrt{E} = A(Z-B)$ ; Kα ≈ 10,2 (Z − 1)² eV."),
          ("Composants du détecteur EDX ?", "Collimateur, fenêtre (Be ou organique), diode Si(Li) ou Ge (paires e-trou), transistor à effet de champ."),
          ("Process time long / court ?", "Long : bonne résolution, quantitatif. Court : comptage rapide, mapping."),
          ("Résolution EDX / WDX ?", "≈ 130-150 eV / ≈ 5-10 eV."),
          ("Limite de détection EDX / WDX ?", "0,1-0,5 % / < 0,01 %."),
          ("Principe du WDX ?", "Cristal monochromateur, loi de Bragg nλ = 2d sin θ, compteur ; plusieurs cristaux pour couvrir les λ."),
          ("TD EDX : A, B, D, E ?", "A Ni Kβ ; B Ni Kα ; D Cr Kβ ; E Cr Kα ; Ni/Cr ≈ 2."),
          ("Élément avec Kα 8041, Kβ 8905, Lα 929 eV ?", "Cuivre.")]
write("ch05", slides, td, fiche, quiz, cartes, keys("edx", range(1, 22)))

import math
from common import S, EX, Q, write, keys

# ---- calculs de contrôle ----
AL, MG = 1486.6, 1253.6
assert round(AL - MG, 1) == 233.0
CU = {"2s": 1096, "2p1/2": 951, "2p3/2": 931, "3s": 120, "3p": 74}
ec = {k: round(AL - v, 1) for k, v in CU.items()}
assert ec == {"2s": 390.6, "2p1/2": 535.6, "2p3/2": 555.6, "3s": 1366.6, "3p": 1412.6}
lu = {"2s": 382, "2p1/2": 530, "2p3/2": 545, "3s": 1353, "3p": 1398}
el = {k: round(AL - v) for k, v in lu.items()}
assert el == {"2s": 1105, "2p1/2": 957, "2p3/2": 942, "3s": 134, "3p": 89}
# Auger LMM Cu apparents sur l'échelle de liaison avec Al Kα
assert round(AL - 927) == 560 and round(AL - 847) == 640
# XPS résolu en angle : d = 3λ = 6 nm
assert abs(6 * math.sin(math.radians(15)) - 1.553) < 0.001
# Ti : déplacement chimique métal -> TiO2
assert round(458.8 - 454.1, 1) == 4.7
# Rapports d'aires = (2j+1) : p 2:4 = 1:2 ; d 4:6 = 2:3 ; f 6:8 = 3:4
assert (2 * 0.5 + 1) / (2 * 1.5 + 1) == 0.5 and (2 * 1.5 + 1) / (2 * 2.5 + 1) == 4 / 6 and (2 * 2.5 + 1) / (2 * 3.5 + 1) == 6 / 8
# C 1s : énergie cinétique avec Al Kα (φ = 4,5 eV)
assert round(AL - 285.0 - 4.5, 1) == 1197.1
# fraction atomique avec facteurs de sensibilité (exemple)
fx = (1000 / 0.25) / (1000 / 0.25 + 1500 / 0.66)
assert abs(fx - 0.638) < 0.001
# résolution relative CHA 1e-4 à E0 = 1000 eV → 0,1 eV
assert abs(1e-4 * 1000 - 0.1) < 1e-12

L = lambda n: f"#/cours/ch07/{n}"
slides = {}
slides["xps:1"] = S("Page de titre : Spectrométrie de photoélectrons X (XPS)",
    "Cours sur la **spectrométrie de photoélectrons X** (*X-ray Photoelectron Spectrometry*, XPS), M. Chérif. On éclaire l'échantillon avec des **rayons X** et on mesure l'**énergie des électrons éjectés**.",
    definitions=[("XPS", "X-ray Photoelectron Spectroscopy : spectroscopie de photoélectrons induits par rayons X.")], liens=["Effet photoélectrique et niveaux de cœur : [chapitre 1, slide 12](#/cours/ch01/9)."])
slides["xps:2"] = S("C'est quoi la technique XPS ?",
    "L'**XPS**, aussi appelée **ESCA** (*Electron Spectroscopy for Chemical Analysis*), est une technique très utilisée pour étudier la **composition chimique des surfaces**.\nElle a été **développée au milieu des années 1960 par Kai Siegbahn** (Université d'Uppsala, Suède).",
    ajout_ia="K. Siegbahn a reçu le prix Nobel de physique 1981 pour ce travail. C'est le fils de Manne Siegbahn, celui de la « notation de Siegbahn » des raies X.",
    definitions=[("ESCA", "autre nom de l'XPS, qui insiste sur l'analyse de l'état chimique.")], liens=["Notation de Siegbahn : [chapitre 3, slide 25](#/cours/ch03/12)."])
slides["xps:3"] = S("Volume analysé en XPS : petite zone de détection",
    "- Les **rayons X pénètrent ≈ 1 µm** : des électrons sont excités dans tout ce volume.\n- La **zone éclairée** par les X fait **≈ 1 × 1 cm²** : des électrons sont émis de toute cette zone.\n"
    "- Mais l'analyseur ne collecte les électrons que dans un **angle solide étroit**, sur une zone d'environ **1 mm²**, et seuls les électrons des **≈ 10 premiers nm** sortent sans perdre d'énergie.\n"
    "Donc : **résolution latérale médiocre (≈ mm)** mais **excellente sensibilité de surface (≈ 10 nm)**.",
    exemple=EX("Pourquoi l'XPS ne peut-elle pas analyser une inclusion de 2 µm ?", ["La zone analysée fait ≈ 1 mm² (1000 µm × 1000 µm).", "L'inclusion représente (2/1000)² = 4·10⁻⁶ de la surface analysée."], "Son signal serait noyé : il faut une sonde fine (Auger ou EDX).", "ajout IA"),
    pieges=["Confondre profondeur de pénétration des X (≈ 1 µm) et profondeur d'analyse (≈ 10 nm, limitée par la sortie des électrons)."], liens=["Tableau des résolutions : [chapitre 2, slide 14](#/cours/ch02/14)."])
slides["xps:4"] = S("Le processus photoélectrique",
    "Un **photon X d'énergie hν** est absorbé par un électron de cœur (ici 1s, niveau K), qui est **éjecté** : c'est le **photoélectron**.\n"
    "- Les raies XPS se nomment d'après le **niveau** d'où vient l'électron : **1s, 2s, 2p**, etc.\n- Énergie cinétique : $E_c = h\\nu - E_i$, où $E_i$ est l'énergie de liaison du niveau.\n- Ensuite, l'atome se désexcite, souvent par **émission d'un électron Auger**.",
    formules=[("E_c = h\\nu - E_i", ["$E_c$ : énergie cinétique du photoélectron (eV)", "hν : énergie du photon X (eV) ; Al Kα = 1486,6 eV ; Mg Kα = 1253,6 eV", "$E_i$ : énergie de liaison du niveau (eV)"])],
    exemple=EX("Avec Al Kα (1486,6 eV), quelle est l'énergie cinétique d'un photoélectron Cu 2p3/2 ($E_i$ = 931 eV) ?", ["$E_c$ = 1486,6 − 931 = 555,6 eV (travail de sortie négligé)."], "≈ 556 eV.", "ajout IA (préparation du TD XPS)"),
    pieges=["Oublier que $E_c$ dépend de la source X (hν)."], td=["xps-ex1"], liens=["[Chapitre 3, slide 24](#/cours/ch03/11)."])
slides["xps:5"] = S("Processus de désexcitation Auger après photoémission",
    "Après la photoémission, la lacune en K est comblée par un **électron L** (étape 1). L'énergie libérée éjecte un **électron Auger KLL**.\nÉnergie cinétique de l'électron Auger : $E_{KL_2L_3} = E(K) - E(L_2) - E(L_3)$.",
    formules=[("E_{KL_2L_3} = E(K) - E(L_2) - E(L_3)", ["énergies de liaison (eV)"])],
    exemple=EX("TD XPS, question 2 : pourquoi observe-t-on aussi des électrons Auger ?", ["Chaque photoémission laisse une **lacune de cœur**.", "L'atome se désexcite, très souvent par effet Auger (dominant pour les éléments légers et moyens, et pour les couches L du Cu).", "L'analyseur mesure **tous** les électrons, quelle que soit leur origine."],
        "Photoélectrons et électrons Auger apparaissent dans le même spectre.", "TD XPS, question 2 (correction proposée par IA, à vérifier)"),
    pieges=["Croire que l'XPS ne produit que des photoélectrons."], td=["xps-ex1"], liens=["Effet Auger : [chapitre 6](#/cours/ch06)."])
slides["xps:6"] = S("Échelle des énergies en XPS : photoélectrons et Auger",
    "L'instrument mesure l'**énergie cinétique de tous les électrons collectés** : photoélectrons **et** électrons Auger.\n"
    "- Photoélectron : $E_c = h\\nu - E_i - \\Phi$ (Φ : travail de sortie du spectromètre). **La position des raies de photoélectrons dépend de l'énergie des photons X (hν).**\n"
    "- Électron Auger (ex. KL2L3) : $E = E(K) - E(L_2) - E(L_3)$. **La position des raies Auger ne dépend pas de hν.**\n"
    "Note du slide : si les spectres sont présentés en énergie cinétique, il faut connaître hν pour comparer des données obtenues avec une autre source. C'est pourquoi on trace souvent les spectres en **énergie de liaison** $E_i = h\\nu - E_c - \\Phi$.",
    formules=[("E_c = h\\nu - E_i - \\Phi", ["Φ : travail de sortie du spectromètre (≈ 4-5 eV)"]), ("E_{Auger} = E_X - E_Y - E_Z \\quad (\\text{indépendant de } h\\nu)", ["énergies de liaison (eV)"])],
    exemple=EX("TD XPS, question 3 : comment distinguer photoélectrons et Auger sans connaître l'élément ?", ["Changer de source : Al Kα (1486,6 eV) puis Mg Kα (1253,6 eV).", "Les photoélectrons se déplacent de Δhν = 233,0 eV en énergie cinétique.", "Les pics Auger restent à la même énergie cinétique."],
        "Les pics qui bougent de 233 eV sont des photoélectrons ; ceux qui ne bougent pas sont des Auger.", "TD XPS, question 3 (correction proposée par IA, à vérifier ; calcul Python)"),
    pieges=["Oublier Φ dans les calculs précis (décalage de quelques eV)."], td=["xps-ex1"], liens=[f"[Slide 22]({L(22)})."])
slides["xps:7"] = S("Exemple d'un spectre XPS (alliage Cu-Ni) : vérifier les transitions",
    "Spectre en **énergie de liaison** d'un échantillon contenant **Cu et Ni** : grands pics **Cu 2p** (≈ 931-951 eV) et **Ni 2p** (≈ 855-872 eV), groupes de pics **Cu LMM** et **Ni LMM** (Auger), et petits pics **Cu 3p** et **Ni 3p** (≈ 70 eV). Question du cours : **vérifier ces transitions**.",
    exemple=EX("Vérifier les positions.", ["Table : Cu 2p3/2 = 931 eV ; Ni 2p3/2 = 855 eV → deux grands pics ✓.", "Cu 3p = 74 eV ; Ni 3p = 68 eV → petits pics près de 70 eV ✓.",
        "Les Auger sont placés sur l'échelle par $E_L$ apparente = hν − $E_c$(Auger) : avec Al Kα, Cu L3M45M45 (927 eV) apparaît vers 1486,6 − 927 ≈ 560 eV, Ni L3M45M45 (847 eV) vers ≈ 640 eV ; les autres LMM entre 600 et 800 eV."],
        "Positions cohérentes avec la figure (en supposant une source Al Kα, non précisée).", "Cours XPS slide 7 (réponse proposée par IA, à vérifier)"),
    pieges=["Lire un pic Auger comme une énergie de liaison réelle : sa position « en liaison » change si on change de source."], td=["xps-app"], liens=[f"[Slide 6]({L(6)})."])
slides["xps:8"] = S("Détermination de l'énergie de liaison : état initial et état final",
    "L'énergie de liaison mesurée dépend de la **configuration de l'état final** : après l'éjection du photoélectron (ici 1s), l'atome a une **lacune** et ses autres électrons se **réarrangent** (relaxation). L'énergie mesurée n'est donc pas exactement l'énergie de l'orbitale dans l'atome neutre.",
    definitions=[("État initial", "atome avant la photoémission."), ("État final", "ion avec une lacune de cœur, électrons relaxés."), ("Relaxation", "réarrangement des électrons qui écrantent la lacune ; elle diminue l'énergie de liaison mesurée.")],
    pieges=["Croire que l'énergie de liaison mesurée est l'énergie de l'orbitale « figée » (théorème de Koopmans, ajout IA)."], liens=[f"Déplacements chimiques : [slide 9]({L(9)})."])
slides["xps:9"] = S("Déplacements chimiques : effet de l'électronégativité",
    "L'énergie de liaison du C 1s **augmente** quand le carbone est lié à des atomes **plus électronégatifs** (ils lui retirent des électrons, les électrons de cœur sont plus liés) :\n"
    "- hydrocarbure C-H, C-C : **285,0 eV** ;\n- amine C-N : **286,0** ;\n- alcool, éther C-O-H, C-O-C : **286,5** ;\n- C-Cl : **286,5** ;\n- C-F : **287,8** ;\n- carbonyle C=O : **288,0 eV**.\n"
    "Ce **déplacement chimique** permet d'identifier les **liaisons**, pas seulement les éléments.",
    definitions=[("Déplacement chimique", "variation de l'énergie de liaison d'un niveau de cœur selon l'environnement chimique (quelques eV)."), ("Électronégativité", "tendance d'un atome à attirer les électrons d'une liaison.")],
    exemple=EX("Un spectre C 1s montre deux pics à 285,0 et 288,0 eV. Quels groupes ?", ["285,0 eV : C-C / C-H.", "288,0 eV : C=O (3 eV de plus : carbone lié à un O par double liaison)."], "Hydrocarbure et carbonyle.", "Cours XPS slide 9"),
    pieges=["Croire que le déplacement dépend de l'élément voisin seulement : il dépend aussi du nombre de liaisons (C=O > C-O)."], liens=[f"Composite fibre de carbone : [slide 19]({L(19)})."])
slides["xps:10"] = S("Effets électroniques : doublets spin-orbite",
    "Les niveaux avec **l ≥ 1** se dédoublent (couplage spin-orbite, j = l ± 1/2) :\n- **s** (l = 0, j = 1/2) : **un seul pic** (ex. C 1s) ;\n- **p** (l = 1, j = 1/2 et 3/2) : doublet, **rapport d'aires 1 : 2** (ex. Cu 2p1/2 et 2p3/2, écart **19,8 eV**) ;\n"
    "- **d** (l = 2, j = 3/2 et 5/2) : rapport **2 : 3** (ex. Ag 3d3/2 et 3d5/2, écart **6,0 eV**) ;\n- **f** (l = 3, j = 5/2 et 7/2) : rapport **3 : 4** (ex. Au 4f5/2 et 4f7/2, écart **3,65 eV**).",
    formules=[("\\frac{A(j = l - 1/2)}{A(j = l + 1/2)} = \\frac{2(l-\\frac12)+1}{2(l+\\frac12)+1}", ["A : aire du pic", "rapport des dégénérescences 2j + 1"])],
    exemple=EX("Vérifier le rapport 3 : 4 pour Au 4f.", ["4f5/2 : 2j + 1 = 6 électrons ; 4f7/2 : 2j + 1 = 8.", "6/8 = 3/4."], "3 : 4 ✓.", "ajout IA (lien chapitre 1, slide 10)"),
    pieges=["Inverser les composantes : le pic de **plus grand j** (2p3/2) est le **plus intense** et à **plus basse énergie de liaison**."], td=["xps-ex2"], liens=["Niveaux j : [chapitre 1, slide 10](#/cours/ch01/7)."])
slides["xps:11"] = S("Effets électroniques : Ti métal et oxyde de titane",
    "Spectres Ti 2p : **Ti métal** : 2p3/2 = **454,1 eV** (écart Δ = 6,17 eV) ; **TiO₂** : 2p3/2 = **458,8 eV** (Δ = 5,54 eV). L'oxydation **déplace le pic de ≈ 4,7 eV** vers les plus grandes énergies de liaison.",
    exemple=EX("Une surface de titane montre deux pics Ti 2p3/2 à 454,1 et 458,8 eV. Interprétation ?", ["454,1 eV : Ti métallique.", "458,8 eV : Ti⁴⁺ (TiO₂), déplacé de 4,7 eV.", "On voit à la fois le métal et sa couche d'oxyde (assez fine pour laisser passer le signal du métal)."], "Couche d'oxyde TiO₂ de quelques nm sur Ti métal.", "ajout IA (valeurs du slide)"),
    pieges=["Confondre déplacement chimique (métal → oxyde) et doublet spin-orbite (2p1/2 / 2p3/2)."], liens=[f"[Slide 21 : XPS résolue en angle]({L(21)})."])
slides["xps:12"] = S("Sensibilités relatives des éléments",
    "Courbe des **facteurs de sensibilité relative** de chaque élément (Li à Bi) : ils varient beaucoup (de ≈ 0,1 à ≈ 10) selon l'élément et le niveau utilisé. Pour quantifier, on divise l'aire de chaque pic par son facteur.",
    formules=[("C_x = \\frac{I_x/S_x}{\\sum_i I_i/S_i}", ["$C_x$ : fraction atomique", "$I_x$ : aire du pic (après soustraction du fond)", "$S_x$ : facteur de sensibilité relative", "ajout IA (méthode usuelle)"])],
    exemple=EX("Aires : C 1s = 1000 (S = 0,25) ; O 1s = 1500 (S = 0,66). Composition ?", ["C : 1000/0,25 = 4000 ; O : 1500/0,66 = 2273.", "Total : 6273.", "C = 63,8 % ; O = 36,2 %."], "≈ 64 % C, 36 % O (atomique).", "ajout IA (valeurs inventées ; calcul Python)"),
    pieges=["Comparer les aires brutes de deux éléments différents."], liens=["Quantification Auger : [chapitre 6, slide 16](#/cours/ch06/16)."])
slides["xps:13"] = S("Instrumentation en spectrométrie de photoélectrons", "Slide de transition : partie **instrumentation**.", liens=[f"[Slide 14]({L(14)})."])
slides["xps:14"] = S("Instrumentation XPS : principe",
    "L'analyse XPS demande d'irradier le solide **dans une chambre à ultravide poussé (UHV)** avec des **rayons X mous monoénergétiques**, puis d'**analyser l'énergie des électrons émis**.",
    definitions=[("Rayons X mous", "X de faible énergie (≈ 1-2 keV) : Al Kα 1486,6 eV, Mg Kα 1253,6 eV."), ("Monoénergétique", "une seule énergie (raie fine, souvent monochromatée).")], liens=[f"[Slide 15]({L(15)})."])
slides["xps:15"] = S("Pourquoi l'ultravide pour les analyses de surface ?",
    "Degrés de vide (pression en Torr) : **primaire** (10² à 10⁻¹), **intermédiaire** (10⁻¹ à 10⁻⁴), **secondaire** (10⁻⁴ à 10⁻⁸), **UHV poussé** (10⁻⁸ à 10⁻¹¹).\n"
    "L'ultravide sert à :\n- **retirer les gaz adsorbés** par l'échantillon ;\n- **éviter l'adsorption de contaminants** ;\n- **empêcher les arcs** et les pannes de haute tension ;\n- **augmenter le libre parcours moyen** des électrons, des ions et des photons.",
    exemple=EX("À 10⁻⁶ Torr, une monocouche de gaz se forme en ≈ 1 s (ajout IA). Combien de temps à 10⁻¹⁰ Torr ?", ["Le temps de formation est inversement proportionnel à la pression.", "10⁻⁶/10⁻¹⁰ = 10⁴, donc ≈ 10⁴ s ≈ 3 h."], "≈ 3 heures : le temps de faire l'analyse sur une surface propre.", "ajout IA"),
    pieges=["Croire qu'un vide secondaire suffit pour l'XPS."], liens=["Vide au MEB : [chapitre 4, slide 12](#/cours/ch04/12)."])
slides["xps:16"] = S("Spectromètre de photoélectrons X : l'analyseur hémisphérique (CHA)",
    "Chaîne de mesure : **source RX** → échantillon → **optique électronique** (lentilles d'analyse et d'ajustement de l'énergie) → **analyseur hémisphérique concentrique (CHA)** (sphère interne et externe, bouclier magnétique) → **détecteur sensible en position** (multiplicateur d'électrons à plaques multicanaux, encodeur à anode résistive) → ordinateur.\n"
    "Seuls les électrons d'une énergie donnée suivent la trajectoire entre les deux hémisphères. **Résolution relative en énergie** : $\\Delta E/E_0 \\approx 10^{-4}$.",
    definitions=[("CHA", "Concentric Hemispherical Analyser : deux hémisphères à des potentiels différents."), ("Galettes de microcanaux", "plaques qui multiplient chaque électron en une gerbe d'électrons détectable.")],
    exemple=EX("Avec ΔE/E₀ = 10⁻⁴ et une énergie de passage $E_0$ = 1000 eV, quelle résolution ?", ["ΔE = 10⁻⁴ × 1000 = 0,1 eV."], "0,1 eV : assez pour voir des déplacements chimiques de quelques dixièmes d'eV.", "ajout IA"),
    pieges=["Confondre l'analyseur hémisphérique (XPS) et le CMA (souvent utilisé en Auger)."], liens=["CMA en Auger : [chapitre 6, slide 11](#/cours/ch06/11)."])
slides["xps:17"] = S("Applications : exemples", "Slide de transition : exemples d'applications de l'XPS.", liens=[f"[Slide 18]({L(18)})."])
slides["xps:18"] = S("Application : pigment d'une momie égyptienne",
    "Momie égyptienne (IIᵉ siècle après J.-C., musée de l'Université de l'Illinois). Le spectre large montre **O, C, N, Ca, Na, Cl** et **Pb**. Le spectre détaillé de **Pb 4f** (130-150 eV) se décompose en **Pb₃O₄** et **PbO₂**.\n"
    "**Conclusion** : le pigment du bandage est du **Pb₃O₄** (minium, rouge) **plutôt que du Fe₂O₃** (ocre rouge).",
    exemple=EX("Pourquoi une simple analyse élémentaire (EDX) ne suffirait-elle pas à distinguer Pb₃O₄ et PbO₂ ?", ["Les deux contiennent Pb et O.", "Seul l'état d'oxydation diffère (Pb²⁺/Pb⁴⁺ dans Pb₃O₄, Pb⁴⁺ dans PbO₂).", "L'XPS voit cette différence par le déplacement chimique du Pb 4f."], "Il faut l'information chimique de l'XPS.", "ajout IA"),
    pieges=["Oublier que l'XPS est non destructive (intéressant pour les objets du patrimoine)."], liens=[f"[Slide 9]({L(9)})."])
slides["xps:19"] = S("Application : composite fibre de carbone-polymère",
    "L'XPS identifie les **groupes fonctionnels** à la surface d'un composite à fibres de carbone tissées. Le pic **C 1s** est décomposé en **-C-C-** (≈ 285 eV), **-C-O** et **-C=O** (énergies plus élevées). La chimie de l'**interface fibre-polymère** influence les propriétés du composite (adhésion).",
    exemple=EX("Dans quel ordre apparaissent C-C, C-O et C=O sur l'échelle d'énergie de liaison ?", ["Table du slide 9 : C-C 285,0 ; C-O 286,5 ; C=O 288,0 eV.", "Plus il y a de liaisons à l'oxygène, plus l'énergie est grande."], "C-C < C-O < C=O.", "Cours XPS slides 9 et 19"),
    liens=[f"[Slide 9]({L(9)})."])
slides["xps:20"] = S("Application : profil en profondeur d'un collecteur solaire (a-SiC / SnO₂)",
    "Un collecteur photovoltaïque est un empilement : oxyde conducteur **SnO₂** / **a-SiC de type p** / **a-Si**. On fait un **profil en profondeur** (décapage ionique + XPS) dans la région Sn 3d (480-500 eV).\n"
    "Le profil montre une **réduction de SnO₂ en Sn métallique à l'interface** pendant le dépôt (apparition du pic Sn à plus basse énergie de liaison). Cette réduction **diminue l'efficacité** du collecteur.",
    exemple=EX("Pourquoi le pic de Sn métallique est-il à plus basse énergie de liaison que celui de SnO₂ ?", ["Dans SnO₂, l'oxygène retire des électrons à l'étain (Sn⁴⁺).", "Les électrons de cœur de Sn⁴⁺ sont plus liés.", "Sn métallique (Sn⁰) : énergie de liaison plus faible."], "Sn⁰ < Sn⁴⁺ en énergie de liaison (même logique que Ti, slide 11).", "ajout IA"),
    pieges=["Oublier que le décapage ionique peut lui-même réduire certains oxydes (artefact, ajout IA)."], liens=[f"[Slide 11]({L(11)})."])
slides["xps:21"] = S("XPS résolue en angle",
    "On change l'**angle d'émission θ** (mesuré par rapport à la **surface**) :\n- **θ = 15°** (rasant) : **plus sensible à la surface** ;\n- **θ = 90°** (normal) : **moins sensible à la surface**.\n"
    "**Profondeur d'information** = $d\\sin\\theta$, avec $d$ = profondeur d'échappement ≈ **3λ** (λ : libre parcours moyen inélastique).",
    formules=[("z_{info} = d\\,\\sin\\theta \\qquad d \\approx 3\\lambda", ["$z_{info}$ : profondeur d'information (nm)", "θ : angle d'émission par rapport à la surface", "λ : libre parcours moyen inélastique (nm)"])],
    exemple=EX("λ = 2 nm. Profondeur d'information à θ = 90° et θ = 15° ?", ["d = 3λ = 6 nm.", "90° : 6 × sin 90° = 6 nm.", "15° : 6 × sin 15° = 1,6 nm."], "6 nm et 1,6 nm : en inclinant, on sonde l'extrême surface.", "ajout IA (calcul Python)"),
    pieges=["Mesurer θ par rapport à la normale (ici c'est par rapport à la surface)."], liens=["Règle des 3λ : [chapitre 6, slide 9](#/cours/ch06/9)."])
slides["xps:22"] = S("De quel élément s'agit-il ? (source Al Kα)",
    "Spectre en **énergie cinétique** (300-1500 eV) obtenu avec une source **Al Kα**. Question du cours, reprise dans le **TD XPS** : identifier l'élément.",
    exemple=EX("Identifier l'élément.", ["Pics lus (±5 eV) : 382, 530, 545 (le plus intense), 759, 832, 911, 1353, 1398, 1469 eV.", "$E_L$ ≈ 1486,6 − $E_c$ : 382 → 1105 (Cu 2s, 1096) ; 530 → 957 (Cu 2p1/2, 951) ; 545 → 942 (Cu 2p3/2, 931) ; 1353 → 134 (Cu 3s, 120) ; 1398 → 89 (Cu 3p, 74) ; 1469 → 18 (Cu 3d, valence).",
        "759, 832, 911 eV : les trois **Auger Cu LMM** (calculés 783, 855, 927 eV).", "Tous les pics sont ≈ 10-20 eV sous le calcul simple : décalage systématique (travail de sortie, étalonnage)."],
        "C'est le **cuivre**.", "TD XPS (correction proposée par IA, à vérifier ; calculs Python)"),
    pieges=["Oublier que l'axe est en énergie **cinétique** : les grandes énergies de liaison sont à **gauche**."], td=["xps-ex2"], liens=["[TD XPS](#/td/xps-ex2)."])

td = {"exercices": [
    {"id": "xps-app", "titre": "Cours XPS, slide 7 : vérifier les transitions d'un spectre Cu-Ni", "doc": "xps", "pages": [7], "corrige_prof": False,
     "enonce_texte": "Exemple d'un spectre XPS (en énergie de liaison) montrant Cu 2p, Ni 2p, Cu LMM, Ni LMM, Cu 3p et Ni 3p. Q : vérifier ces transitions.",
     "alertes": ["La source X n'est pas indiquée sur le slide : la correction suppose Al Kα."],
     "slides_lies": [f"[XPS slide 7]({L(7)})", f"[XPS slide 6 : échelle des énergies]({L(6)})"],
     "questions": [{"num": "1", "texte": "Vérifier les transitions.", "etapes": ["Photoélectrons (énergie de liaison tabulée) : Cu 2p3/2 = 931 eV, Ni 2p3/2 = 855 eV (grands pics) ; Cu 3p = 74 eV, Ni 3p = 68 eV (petits pics vers 70 eV).",
        "Auger : position apparente $E_L$ = hν − $E_c$(Auger). Avec Al Kα : Cu L3M45M45 (927 eV) → ≈ 560 eV ; Ni L3M45M45 (847 eV) → ≈ 640 eV ; les autres LMM entre 600 et 800 eV.", "Ces positions correspondent à celles de la figure."],
        "resultat": "Transitions cohérentes avec la figure.", "verif": "soustractions faites avec Python."}]},
    {"id": "xps-ex1", "titre": "TD XPS, questions 1 à 3 : principe, Auger et photoélectrons", "doc": "td_xps", "pages": [2], "corrige_prof": False,
     "enonce_texte": "Le spectre de photoélectrons ci-dessous est celui du cuivre pris en utilisant comme source d'excitation la raie Kα d'une cible d'Al. On y observe de nombreux pics associés soit à des photoélectrons soit à des électrons Auger.\n1- Rappeler le principe des techniques de spectrométrie de photoélectrons (XPS) et Auger (AES). Comment s'expriment les énergies ?\n2- Pourquoi observons-nous aussi bien des photoélectrons que des électrons Auger ?\n3- Comment pouvons-nous a priori les distinguer si on ignore la nature de l'élément ?",
     "slides_lies": [f"[XPS slide 4 : photoélectrique]({L(4)})", f"[XPS slide 5 : Auger]({L(5)})", f"[XPS slide 6 : échelle des énergies]({L(6)})", "[AES slide 3](#/cours/ch06/3)"],
     "questions": [
        {"num": "1", "texte": "Principe de l'XPS et de l'AES ; expression des énergies.", "etapes": ["**XPS** : sonde = photons X d'énergie hν (Al Kα 1486,6 eV) ; un électron de cœur est éjecté (photoélectron) ; $E_c = h\\nu - E_L - \\Phi$.", "**AES** : sonde = électrons (ou X) ; après ionisation, un électron Auger est émis ; $E_{XYY'} = E_X - E_Y - E^*_{Y'}$.", "Dans les deux cas : analyse en énergie des électrons émis, technique de surface (quelques nm), ultravide."],
         "resultat": "$E_c(\\text{XPS}) = h\\nu - E_L - \\Phi$ ; $E(\\text{Auger}) = E_X - E_Y - E^*_{Y'}$."},
        {"num": "2", "texte": "Pourquoi voit-on photoélectrons et électrons Auger ?", "etapes": ["Chaque photoémission laisse une lacune de cœur.", "L'atome se désexcite, très souvent par effet Auger (dominant pour Z faible/moyen et pour les couches L du cuivre).", "L'analyseur compte tous les électrons, quelle que soit leur origine."], "resultat": "Les deux familles sont émises et détectées."},
        {"num": "3", "texte": "Comment les distinguer sans connaître l'élément ?", "etapes": ["Changer de source X : Al Kα (1486,6 eV) puis Mg Kα (1253,6 eV).", "Les photoélectrons se déplacent de Δhν = 233,0 eV en énergie cinétique ; les Auger restent fixes.", "Indice supplémentaire (ajout IA) : les pics Auger sont plus larges et groupés (multiplets LMM) ; les photoélectrons sont fins et forment des doublets de rapport connu (2p : 1 : 2)."],
         "resultat": "Les pics qui bougent avec hν sont des photoélectrons.", "verif": "1486,6 − 1253,6 = 233,0 eV (Python)."},
     ]},
    {"id": "xps-ex2", "titre": "TD XPS : de quel élément s'agit-il ?", "doc": "td_xps", "pages": [3], "corrige_prof": False,
     "enonce_texte": "Spectre en énergie cinétique obtenu avec une source Al Kα. De quel élément s'agit-il ?",
     "alertes": ["Positions lues à l'œil sur la figure (± 5 eV)."],
     "slides_lies": [f"[XPS slide 22]({L(22)})", f"[XPS slide 10 : doublets]({L(10)})", f"[XPS slide 6]({L(6)})"],
     "questions": [{"num": "1", "texte": "Identifier l'élément.",
        "etapes": ["Pics lus : 382, 530, 545, 759, 832, 911, 1353, 1398, 1469 eV (énergie cinétique).",
                   "Énergies de liaison $E_L$ ≈ 1486,6 − $E_c$ : 1105 ; 957 ; 942 ; — ; — ; — ; 134 ; 89 ; 18 eV.",
                   "Comparaison avec le cuivre (table) : 2s 1096 ; 2p1/2 951 ; 2p3/2 931 ; 3s 120 ; 3p 74 ; 3d (valence) : les écarts sont tous de ≈ 10-15 eV dans le même sens (décalage systématique : Φ, étalonnage).",
                   "Le doublet 530/545 eV a un rapport d'intensité ≈ 1 : 2 et un écart ≈ 15-20 eV (Cu 2p : 19,8 eV) : doublet 2p.",
                   "Les pics 759, 832 et 911 eV sont plus larges : ce sont les **Auger Cu LMM** (calculés 783, 855, 927 eV), qui ne bougeraient pas avec une source Mg."],
        "resultat": "Cuivre.", "verif": "énergies recalculées avec Python."}]},
]}
fiche = {
    "essentiel": ["XPS (ESCA) : des **rayons X mous** (Al Kα 1486,6 eV ; Mg Kα 1253,6 eV) éjectent des **photoélectrons** ; $E_c = h\\nu - E_L - \\Phi$.",
                  "**Surface** : profondeur ≈ 3λ (quelques nm) ; résolution latérale médiocre (≈ mm) ; ultravide.",
                  "Les photoélectrons se déplacent avec hν, les **Auger** non (distinction en changeant de source : Δ = 233 eV).",
                  "**Déplacement chimique** : l'énergie de liaison augmente avec l'oxydation / l'électronégativité des voisins (C-C 285 → C=O 288 eV ; Ti 454 → TiO₂ 459 eV).",
                  "Doublets spin-orbite : p 1 : 2, d 2 : 3, f 3 : 4 ; XPS résolue en angle : profondeur = 3λ sin θ."],
    "definitions": [{"terme": "Énergie de liaison", "def": "énergie d'un niveau de cœur, déterminée par l'état final."}, {"terme": "Déplacement chimique", "def": "variation de l'énergie de liaison selon l'environnement."},
                    {"terme": "CHA", "def": "analyseur hémisphérique, ΔE/E₀ ≈ 10⁻⁴."}, {"terme": "UHV", "def": "ultravide 10⁻⁸-10⁻¹¹ Torr."}],
    "formules": [{"tex": "E_c = h\\nu - E_L - \\Phi", "symboles": ["photoélectron"]}, {"tex": "E_{KL_2L_3} = E_K - E_{L2} - E_{L3}", "symboles": ["Auger, indépendant de hν"]},
                 {"tex": "z = 3\\lambda\\sin\\theta", "symboles": ["XPS résolue en angle (θ depuis la surface)"]}, {"tex": "C_x = \\frac{I_x/S_x}{\\sum I_i/S_i}", "symboles": ["quantification (ajout IA)"]}],
    "methode": ["Identifier un spectre XPS : 1) convertir $E_c$ en $E_L$ = hν − $E_c$ ; 2) chercher le pic le plus intense dans la table ; 3) confirmer par les autres niveaux (2s, 3s, 3p) et le doublet (rapport, écart) ; 4) repérer les Auger (larges, fixes en $E_c$).",
                "Étudier l'état chimique : comparer la position du pic à celle de l'élément pur ; un déplacement vers les grandes $E_L$ indique une oxydation."],
    "pieges": ["Axe en énergie cinétique ou de liaison : vérifier !", "Croire que les Auger se déplacent avec la source.", "Confondre doublet spin-orbite et déplacement chimique.", "Croire que l'XPS a une bonne résolution latérale.", "θ mesuré depuis la surface en XPS résolue en angle."],
    "a_apprendre": ["Définition XPS/ESCA, Siegbahn.", "$E_c = h\\nu - E_L - \\Phi$ et la formule Auger.", "Distinguer photoélectrons et Auger.", "Table des déplacements du C 1s.", "Doublets et rapports d'aires.", "Ultravide : 4 raisons.", "XPS résolue en angle.", "Correction du TD (cuivre)."],
    "sources": "Spectrométrie de photoélectrons X, slides 1-22 ; TD de spectrométrie de photoélectrons.",
}
quiz = [
    Q("Énergie cinétique d'un photoélectron :", ["$E_c = h\\nu + E_L$", "$E_c = h\\nu - E_L - \\Phi$", "$E_c = E_K - E_{L1} - E_{L2}$", "$E_c = E_0 - E_L$"], 1, "Slide 6."),
    Q("Si on passe d'une source Al Kα à Mg Kα, les pics Auger :", ["se déplacent de 233 eV", "restent à la même énergie cinétique", "disparaissent", "doublent"], 1, "Slide 6."),
    Q("Énergie de liaison du C 1s dans C=O :", ["285,0 eV", "286,0 eV", "288,0 eV", "290,5 eV"], 2, "Slide 9."),
    Q("Rapport d'aires du doublet 2p1/2 : 2p3/2 :", ["1 : 1", "1 : 2", "2 : 3", "3 : 4"], 1, "Slide 10."),
    Q("Le pic Ti 2p3/2 passe de 454,1 à 458,8 eV. Cause ?", ["doublet spin-orbite", "oxydation en TiO₂", "changement de source", "charge de l'échantillon"], 1, "Slide 11."),
    Q("Profondeur d'information à θ = 30° si d = 3λ = 6 nm :", ["6 nm", "3 nm", "5,2 nm", "1,5 nm"], 1, "6 × sin 30° = 3 nm (slide 21)."),
    Q("Pourquoi l'ultravide en XPS ?", ["pour refroidir l'échantillon", "pour éviter la contamination de surface et allonger le libre parcours moyen", "pour accélérer les X", "pour ioniser l'échantillon"], 1, "Slide 15."),
    Q("Résolution latérale typique de l'XPS classique :", ["1 nm", "1 µm à 1 mm", "1 cm", "0,1 nm"], 1, "Chapitre 2 et slide 3."),
    Q("Énergie d'un photon Al Kα :", ["1253,6 eV", "1486,6 eV", "8048 eV", "17 479 eV"], 1, "Valeur à connaître."),
    Q("Dans le TD XPS, les pics à 759, 832 et 911 eV sont :", ["des photoélectrons Cu 2p", "des électrons Auger Cu LMM", "des pics de Ni", "des pics satellites de la source"], 1, "TD XPS."),
]
cartes = [("XPS : principe ?", "Photons X → photoélectrons ; $E_c = h\\nu - E_L - \\Phi$."), ("Al Kα et Mg Kα ?", "1486,6 eV et 1253,6 eV (Δ = 233 eV)."),
          ("Photoélectron ou Auger ?", "Changer de source : le photoélectron bouge, l'Auger reste fixe."), ("Déplacements C 1s ?", "C-C 285,0 ; C-N 286,0 ; C-O 286,5 ; C-F 287,8 ; C=O 288,0 eV."),
          ("Doublets spin-orbite ?", "p 1 : 2 ; d 2 : 3 ; f 3 : 4 (rapport 2j + 1)."), ("Ti métal / TiO₂ ?", "454,1 / 458,8 eV (Δ ≈ 4,7 eV)."),
          ("4 raisons de l'ultravide ?", "Retirer les gaz adsorbés, éviter la contamination, éviter les arcs, allonger le libre parcours moyen."),
          ("XPS résolue en angle ?", "Profondeur = 3λ sin θ ; θ rasant = plus sensible à la surface."), ("Analyseur XPS ?", "Hémisphérique concentrique (CHA), ΔE/E₀ ≈ 10⁻⁴."),
          ("TD XPS : élément ?", "Cuivre (2s, 2p1/2, 2p3/2, 3s, 3p, 3d + Auger LMM).")]
write("ch07", slides, td, fiche, quiz, cartes, keys("xps", range(1, 23)))

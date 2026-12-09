import math
from common import S, EX, Q, write, keys

# ---- calculs de contrôle ----
# KLL : E = W_K - 2 W_L23 (valeurs de la table du Chap 2, slide 12)
KL = {"B": (188, 5), "C": (284, 7), "N": (399, 9), "O": (532, 7), "F": (686, 9), "Na": (1072, 31)}
kll = {k: a - 2 * b for k, (a, b) in KL.items()}
assert kll == {"B": 178, "C": 270, "N": 381, "O": 518, "F": 668, "Na": 1010}
mes = {"B": 179, "C": 272, "N": 379, "O": 503, "F": 647, "Na": 990}
# LMM : E = W_L3 - W_M - W_M (X-ray Data Booklet, ajout IA)
LMM = {"Cr": (574.1, 42.2, 2.3), "Fe": (706.8, 52.7, 3.6), "Ni": (852.7, 66.2, 3.7)}
def lmm(L3, M23, M45): return (L3 - 2 * M23, L3 - M23 - M45, L3 - 2 * M45)
ref = {"Cr": (489, 530, 571), "Fe": (598, 648, 698), "Ni": (719, 783, 847)}
for k, v in LMM.items():
    for a, b in zip(lmm(*v), ref[k]): assert abs(a - b) <= 4, (k, a, b)
# Si KL1L2 (table du cours : K 1839, L1 149, L2 100)
assert 1839 - 149 == 1690 and 1839 - 149 - 100 == 1590 and 149 - 100 == 49
# 95 % dans 3λ
assert abs((1 - math.exp(-3)) - 0.950) < 0.001
assert abs(3 * 1.5 - 4.5) < 1e-9
# Profondeur : fraction du signal venant de la 1re couche de 0,25 nm si λ = 1 nm
assert abs((1 - math.exp(-0.25)) - 0.221) < 0.001

L = lambda n: f"#/cours/ch06/{n}"
slides = {}
slides["aes:1"] = S("Page de titre : Spectrométrie des électrons Auger (AES)",
    "Cours sur la **spectrométrie des électrons Auger** (*Auger Electron Spectroscopy*, AES), M. Chérif, Master 1 SGM & INST2. C'est une technique d'**analyse élémentaire de surface** (quelques nm).",
    definitions=[("AES", "Auger Electron Spectroscopy : analyse de la surface par l'énergie des électrons Auger.")], liens=["Origine des électrons Auger : [chapitre 3, slide 24](#/cours/ch03/11)."])
slides["aes:2"] = S("L'effet Auger dans les atomes libres",
    "Les 4 étapes :\n1. **Création d'une lacune** dans un niveau (K, L) par des électrons, des photons X ou des ions incidents.\n2. La lacune est **comblée** par un **second électron** venant d'un niveau d'énergie **supérieur**.\n"
    "3. L'énergie libérée sert soit à **émettre un photon X** (cas dominant pour **Z > 30**), soit à **éjecter un 3ᵉ électron** : l'**électron Auger**, par un processus **non radiatif**.\n4. Résultat final : un atome **doublement ionisé** et **2 électrons émis** (celui du niveau K et l'électron Auger).\n"
    "Le spectre N(E) en haut à gauche montre les petits pics Auger (agrandis ×10) entre les secondaires et le pic élastique ; la courbe dérivée dN(E)/dE les fait mieux ressortir.",
    definitions=[("Processus non radiatif", "désexcitation sans émission de photon."), ("Atome doublement ionisé", "atome qui a perdu deux électrons (le premier éjecté et l'électron Auger).")],
    exemple=EX("Pourquoi l'AES convient-elle mieux aux éléments légers que l'EDX ?", ["Pour Z faible, le rendement Auger a est proche de 1 et le rendement de fluorescence ω très petit.", "Presque toutes les ionisations donnent un électron Auger."], "Beaucoup plus de signal Auger que de signal X pour les éléments légers.", "ajout IA"),
    pieges=["Croire que l'énergie de l'électron Auger dépend de l'énergie du faisceau : non, elle ne dépend que des niveaux de l'atome.", "Oublier que l'AES ne détecte ni H ni He (il faut au moins 3 électrons, ajout IA)."], td=["aes-ex1"], liens=["[Chapitre 3, slide 24](#/cours/ch03/11)."])
slides["aes:3"] = S("Nomenclature des transitions Auger",
    "Une transition Auger se nomme avec **3 lettres** qui désignent les **3 niveaux impliqués** : par exemple **KL1L2** :\n- **K** : niveau où se trouve la lacune initiale ;\n- **L1** : niveau d'où vient l'électron qui comble la lacune ;\n- **L2** : niveau d'où est éjecté l'électron Auger.\n"
    "Énergie cinétique : $E_c = E_K - E_{L1} - E^*_{L2}$. Les niveaux impliqués sont **généralement différents de ceux de l'atome neutre**, à cause des lacunes (d'où l'étoile).",
    formules=[("E_c(XYZ) = E_X - E_Y - E^*_Z", ["$E_c$ : énergie cinétique de l'électron Auger (eV)", "$E_X$ : énergie de liaison du niveau de la lacune initiale", "$E_Y$ : niveau de l'électron qui comble la lacune", "$E^*_Z$ : niveau de l'électron éjecté, dans l'atome déjà ionisé (un peu plus lié)"])],
    exemple=EX("TD AES, question 1 : écrire l'énergie d'une transition XYY'.", ["La lacune est en X, comblée par un électron de Y, l'électron Auger part de Y'.", "$E_{XYY'} = E_X - E_Y - E^*_{Y'}$.", "En pratique, on retranche aussi le travail de sortie φ du spectromètre (quelques eV) : les valeurs mesurées sont un peu plus basses."],
        "$E_{XYY'} = E_X - E_Y - E^*_{Y'}$ (− φ).", "TD AES, question 1 (correction proposée par IA, à vérifier)"),
    pieges=["Confondre l'ordre des lettres.", "Croire que l'énergie Auger est la même que celle d'un photon X : la formule a un terme de plus."], td=["aes-ex1"], liens=["Notation des niveaux : [chapitre 1, slide 10](#/cours/ch01/7)."])
slides["aes:4"] = S("Facteurs influençant les pics Auger : 1. la section efficace d'ionisation",
    "Les courbes donnent la **sensibilité relative** de chaque élément (Z = 3 à 92) pour un faisceau de **3 keV** et de **10 keV**. On voit trois familles de transitions selon Z :\n- **KLL** pour les éléments légers (Z faible) ;\n- **LMM** pour les éléments moyens ;\n- **MNN** pour les éléments lourds.\n"
    "La sensibilité dépend de la probabilité d'ioniser le niveau initial, qui dépend de l'énergie du faisceau.",
    ajout_ia="Règle pratique : l'ionisation est la plus efficace quand l'énergie incidente vaut environ 3 à 5 fois l'énergie de liaison du niveau. C'est pourquoi on utilise des faisceaux de 3 à 10 keV en AES.",
    definitions=[("Section efficace d'ionisation", "probabilité qu'un électron incident ionise un niveau donné.")],
    exemple=EX("Quelle famille de transitions utiliser pour Fe (Z = 26) et pour Au (Z = 79) ?", ["Fe : métal de transition, Z moyen → **LMM** (≈ 600-700 eV).", "Au : lourd → **MNN** (≈ 2 keV)."], "Fe : LMM ; Au : MNN.", "ajout IA (lecture des courbes)"),
    pieges=["Chercher un pic KLL pour le fer : il serait vers 5,6 keV, avec une sensibilité très faible."], td=["aes-ex2"], liens=[f"[Slide 13 : abaque des énergies]({L(13)})."])
slides["aes:5"] = S("Facteurs influençant les pics Auger : 2. le rendement Auger ; 3. la rétrodiffusion",
    "**2. Rendement Auger** : il y a **compétition entre le processus Auger et la fluorescence X**. La courbe montre que le rendement Auger KLL est proche de 1 pour Z faible et chute quand Z augmente, tandis que la fluorescence monte. La **probabilité d'avoir des électrons Auger augmente quand les différences d'énergie entre les niveaux impliqués diminuent** (d'où LMM puis MNN pour les éléments lourds).\n"
    "**3. Rétrodiffusion** : les électrons rétrodiffusés ont encore assez d'énergie pour ioniser des atomes près de la surface : ils **augmentent** le signal Auger (facteur $1 + R_B$, voir slide 17).",
    formules=[("a + \\omega = 1", ["a : rendement Auger", "ω : rendement de fluorescence"])],
    exemple=EX("Pour le niveau K, les courbes se croisent vers Z ≈ 32. Que se passe-t-il pour Z = 13 (Al) et Z = 50 (Sn) ?", ["Al (Z = 13) : a_K ≈ 0,96 : surtout des électrons Auger.", "Sn (Z = 50) : ω_K ≈ 0,85 : surtout des photons X (valeurs ajout IA)."], "Al : Auger dominant ; Sn : X dominant pour la couche K.", "ajout IA (lecture de la courbe)"),
    pieges=["Oublier que pour les éléments lourds on utilise des transitions LMM ou MNN, où le rendement Auger reste élevé."], liens=[f"Formule quantitative : [slide 17]({L(17)})."])
slides["aes:6"] = S("Spectre d'électrons Auger : 1. spectre direct N(E)",
    "Dans le **spectre direct** N(E), les **petits pics Auger** sont posés sur un **fond important** (électrons secondaires et diffusés) : ils sont **difficiles à traiter** et ne deviennent visibles qu'après un **grossissement ×10**.\n"
    "**Exemple du cours** : la transition **KL1L2 du silicium** est vers **1600 eV**. La différence entre les niveaux L1 et K vaut 1690 eV ; on retire ensuite environ 90 eV, d'où ≈ 1690 − 90 = 1600 eV. Après la désexcitation L1 → K, on peut émettre un photon X ou un électron Auger.",
    alertes=["Deux points du slide sont à vérifier. 1) Le terme à retirer est l'**énergie de liaison du niveau L2** (≈ 100 eV), pas « la différence entre L1 et L2 » (≈ 49 eV). Avec la table du cours (Si : K = 1839, L1 = 149, L2 = 100 eV) : 1839 − 149 − 100 = **1590 eV** ≈ 1600 eV. 2) La transition **L1 → K** est **interdite** pour l'émission X (Δl = 0) : le photon Kα vient de L2,3 → K. À confirmer avec le professeur."],
    exemple=EX("Calculer l'énergie KL1L2 du silicium avec la table du cours.", ["$E_c = E_K - E_{L1} - E_{L2}$.", "= 1839 − 149 − 100 = 1590 eV."], "≈ 1590 eV ≈ 1600 eV (valeur du slide).", "Cours AES slide 6 (vérification ajout IA, Python)"),
    pieges=["Lire un pic Auger sans agrandir : il se confond avec le fond."], td=["aes-ex1"], liens=[f"Spectre dérivé : [slide 7]({L(7)})."])
slides["aes:7"] = S("Spectre d'électrons Auger : 2. spectre dérivé",
    "On trace la **dérivée** $dN(E)/dE$ ou $d[E\\cdot N(E)]/dE$ en fonction de $E_c$. La dérivée **supprime le fond qui varie lentement** et **fait ressortir les pics** (chaque pic devient une oscillation positif/négatif).\n"
    "C'est **la forme la plus utilisée** pour les spectres Auger. On repère un élément par la position du **minimum (saut négatif)**.",
    ajout_ia="Pourquoi ça marche : le fond change doucement (petite dérivée) ; un pic change vite (grande dérivée). La dérivée « aplatit » le fond et amplifie les pics.",
    formules=[("\\frac{d\\,N(E)}{dE} \\quad\\text{ou}\\quad \\frac{d\\,[E\\,N(E)]}{dE}", ["N(E) : nombre d'électrons d'énergie E", "E : énergie cinétique (eV)"])],
    exemple=EX("Sur un spectre dérivé, un élément donne un maximum à 495 eV et un minimum à 503 eV. Quelle énergie lire ?", ["Convention : on lit le **minimum** (saut négatif).", "Énergie = 503 eV : c'est le pic KLL de l'oxygène (figure 1 du TD)."], "503 eV : oxygène.", "TD AES, figure 1"),
    pieges=["Lire le maximum au lieu du minimum."], td=["aes-ex1", "aes-ex2"], liens=[f"[Slide 12 : identification]({L(12)})."])
slides["aes:8"] = S("Spectres Auger d'éléments légers (Be à Na)",
    "Spectres dérivés des éléments **Be, B, C, N, O, F, Na** (l'échelle verticale diffère selon l'élément). Positions principales : Be 104 ; B 179 ; C 272 ; N 379 (et 348, 360) ; O 503 (et 468, 483) ; F 647 (et 600, 621) ; Na 990 (et 923, 951, 962) eV.\n"
    "C'est **la figure 1 du TD AES**.",
    exemple=EX("TD AES, question 2 : à quelle transition correspond le grand pic de l'oxygène (503 eV) ?", ["O n'a que les couches K et L : transitions **KLL**.", "Table : O $E_K$ = 532 eV, $E_{L2,3}$ ≈ 7 eV.", "KL2,3L2,3 = 532 − 7 − 7 = 518 eV ; mesuré 503 eV (≈ 15 eV plus bas : relaxation, travail de sortie)."],
        "Pic principal = KL2,3L2,3 ; les petits pics plus bas = KL1L2,3 et KL1L1.", "TD AES, question 2 (correction proposée par IA, à vérifier)"),
    pieges=["Chercher des transitions LMM pour ces éléments : ils n'ont pas de couche M remplie (sauf Na, 3s¹)."], td=["aes-ex1"], liens=["[TD AES](#/td/aes-ex1)."])
slides["aes:9"] = S("Sensibilité de surface de la spectrométrie Auger",
    "- Les électrons émis dans le solide **s'échappent dans le vide seulement s'ils ne subissent pas de diffusion inélastique**.\n- Les électrons **diffusés** perdent de l'énergie : ils tombent dans la « **queue** » du spectre, vers les basses énergies, avec les secondaires.\n"
    "- Beaucoup d'électrons perdent **toute** leur énergie dans le solide.\n- Donc **seuls les électrons Auger venant de la région de surface** (sans diffusion inélastique) sont collectés.\n"
    "Loi d'atténuation : $I_{out} = I_0\\,e^{-d/\\lambda}$. **95 % des électrons** qui quittent la surface viennent d'une couche d'épaisseur **3λ** (λ = **libre parcours moyen** des électrons).\n"
    "Le spectre du palladium (pic MNN sur un fond) illustre la petite taille des pics Auger.",
    definitions=[("Libre parcours moyen inélastique λ", "distance moyenne parcourue par un électron sans perdre d'énergie (≈ 0,5 à 2 nm pour 50-2000 eV)."), ("Profondeur d'échappement", "≈ 3λ : épaisseur d'où viennent 95 % des électrons détectés.")],
    formules=[("I_{out} = I_0\\,e^{-d/\\lambda} \\qquad \\frac{\\int_0^{3\\lambda} e^{-x/\\lambda}dx}{\\int_0^{\\infty} e^{-x/\\lambda}dx} = 1 - e^{-3} = 0{,}95", ["$I_0$ : intensité émise à la profondeur d", "d : profondeur (nm)", "λ : libre parcours moyen (nm)"])],
    exemple=EX("λ = 1,5 nm pour des électrons de 500 eV. D'où viennent 95 % du signal ? Une couche d'oxyde de 10 nm cache-t-elle le métal ?", ["3λ = 3 × 1,5 = 4,5 nm.", "10 nm > 4,5 nm : le signal du métal est atténué de $e^{-10/1,5}$ ≈ 0,1 %."], "95 % du signal vient des 4,5 premiers nm (≈ 15-20 couches atomiques) ; le métal est invisible sous 10 nm d'oxyde : il faut décaper aux ions.", "ajout IA (vérifié avec Python)"),
    pieges=["Confondre la profondeur d'analyse (≈ 3λ, quelques nm) et la profondeur de pénétration du faisceau (≈ µm)."], td=["aes-ex1"], liens=["Résolutions : [chapitre 3, slide 30](#/cours/ch03/17)."])
slides["aes:10"] = S("Arrangement expérimental",
    "Schéma d'un appareil Auger : la **sonde électronique** (colonne avec lentille objectif) frappe l'échantillon (porte-échantillon mobile x, y, z, inclinaison, rotation). Autour : l'**analyseur hémisphérique (HSA)** avec sa lentille d'entrée, un **canon à ions** (pour décaper la surface), un **détecteur d'électrons secondaires** (image) et un **détecteur EDS**.",
    ajout_ia="Le canon à ions (argon) permet de faire un **profil en profondeur** : on décape couche par couche et on analyse à chaque étape.",
    definitions=[("HSA", "Hemispherical Sector Analyser : analyseur en énergie à deux hémisphères."), ("Profil en profondeur", "alternance décapage ionique + analyse, pour suivre la composition avec la profondeur.")],
    liens=[f"[Slide 11]({L(11)})."])
slides["aes:11"] = S("Instrumentation",
    "Un spectromètre Auger comprend : une **chambre à ultravide**, une **unité d'introduction des échantillons**, l'**électronique**, un **ordinateur et un logiciel**.\n"
    "Le schéma montre le **canon à électrons**, l'**analyseur à miroirs cylindriques (CMA)** qui trie les électrons selon leur énergie, le **détecteur d'électrons**, et un **faisceau d'ions** pour le décapage.",
    ajout_ia="Pourquoi l'ultravide (≈ 10⁻¹⁰ mbar) : la technique analyse quelques nm ; à 10⁻⁶ mbar, une monocouche de gaz se dépose en ≈ 1 s et masquerait la surface.",
    definitions=[("CMA", "Cylindrical Mirror Analyser : deux cylindres coaxiaux ; seuls les électrons d'une énergie donnée passent jusqu'au détecteur.")],
    pieges=["Oublier l'ultravide : une surface contaminée (C, O) donne un spectre faux."], liens=[f"[Slide 10]({L(10)})."])
slides["aes:12"] = S("Analyse qualitative : procédure d'identification",
    "1. Repérer les **positions des principaux pics** Auger.\n2. Les **comparer** aux valeurs du **recueil de spectres Auger** ou aux **tableaux de témoins** : on identifie les principaux éléments.\n"
    "3. **Étiqueter** l'élément et la transition sur le spectre (près du **saut négatif** du spectre dérivé).\n4. **Recommencer** pour les pics non identifiés.",
    exemple=EX("Un spectre dérivé montre des minima à 272 et 503 eV. Éléments ?", ["272 eV = C KLL (figure 1 du TD).", "503 eV = O KLL.", "Contamination de surface typique (carbone + oxygène)."], "Carbone et oxygène.", "ajout IA (valeurs de la figure 1 du TD)"),
    pieges=["S'arrêter au premier pic : un élément a souvent plusieurs pics (3 pour les LMM)."], td=["aes-ex2"], liens=[f"[Slide 13]({L(13)})."])
slides["aes:13"] = S("Analyse qualitative : exemple et abaque des énergies Auger",
    "À gauche, un spectre dérivé avec trois pics marqués : **529 eV**, **703 eV** et **848 eV** (et d'autres plus petits). Consigne : **identifier les éléments sachant que les pics sont des transitions LMM** (fait en TD).\n"
    "À droite, l'**abaque** : énergie des électrons Auger (keV, en abscisse) en fonction du **numéro atomique** (en ordonnée), pour les familles **KLL**, **LMM** et **MNN**. Les gros points marquent les transitions les plus intenses.",
    exemple=EX("Identifier les pics 529, 703 et 848 eV (LMM).", ["Calcul $E_{L3} - E_M - E_M$ (énergies de liaison tabulées) : Cr : 489 / 530 / 571 ; Fe : 598 / 648 / 698 ; Ni : 719 / 783 / 847 eV.", "529 eV → **Cr** ; 703 eV → **Fe** ; 848 eV → **Ni**.", "Sur l'abaque, la ligne LMM coupe ces énergies vers Z = 24, 26 et 28."],
        "Cr, Fe, Ni : un acier inoxydable.", "TD AES, question 3 (correction proposée par IA, à vérifier ; calculs Python)"),
    pieges=["Confondre les axes de l'abaque (ici Z en ordonnée)."], td=["aes-ex2"], liens=["[TD AES, question 3](#/td/aes-ex2)."])
slides["aes:14"] = S("Information sur la composition chimique (environnement)",
    "- La **forme du pic** et les **énergies des maxima** contiennent des informations sur la **nature de l'environnement** (liaisons chimiques), à cause des **effets de relaxation** pendant le processus Auger.\n- Un **modèle théorique complet est difficile**.\n- En pratique, on **compare** avec des spectres de **témoins**.\n"
    "Exemples : Al métallique et Al oxydé (LMM et KLL) ; C graphite et carbure de W (KLL) ; Si et SiO₂ (LMM et KLL) : les pics se déplacent et changent de forme.",
    exemple=EX("Le pic Si LMM passe de ≈ 92 eV (Si pur) à ≈ 76 eV (SiO₂) (valeurs ajout IA). Que conclure ?", ["L'environnement chimique modifie les niveaux impliqués.", "Un décalage de ≈ 16 eV et un changement de forme signalent l'oxydation."], "Le silicium de surface est oxydé (SiO₂).", "ajout IA"),
    pieges=["Croire que l'AES ne donne que la liste des éléments : la forme des pics renseigne aussi sur l'état chimique (mais l'XPS le fait plus facilement)."], liens=["Déplacement chimique en XPS : [chapitre 7](#/cours/ch07)."])
slides["aes:15"] = S("Imagerie par électrons Auger (SAM)",
    "La **microscopie Auger à balayage (SAM)** : on balaie le faisceau et on enregistre en chaque point l'intensité d'un pic Auger → **carte chimique de surface**.\n"
    "Exemple : surface d'**oxyde d'aluminium**, **sans et avec contamination au fluor**. Image MEB ; cartes SAM : rouge = Al, bleu = F, magenta = Al + F, vert = O. On voit où le fluor s'est fixé.",
    exemple=EX("Pourquoi utiliser la SAM plutôt que la cartographie EDX pour une contamination de quelques nm ?", ["L'EDX analyse ≈ 1 µm de profondeur : une couche de 2 nm de fluor donnerait un signal noyé.", "La SAM ne voit que les ≈ 3 premiers nm : le fluor de surface ressort fortement."], "La SAM est sensible à la surface.", "ajout IA"),
    pieges=["Confondre SAM (Auger, surface) et cartographie X (EDX, volume)."], liens=["Cartographie EDX : [chapitre 5, slide 17](#/cours/ch05/17)."])
slides["aes:16"] = S("Analyse quantitative : hauteur pic à pic ou aire",
    "Deux façons de mesurer l'intensité d'un élément :\n1. **Hauteur pic à pic** sur le spectre **dérivé** $d[E\\,N(E)]/dE$.\n2. **Aire sous le pic** sur le spectre **direct** N(E), **après soustraction du fond**.",
    ajout_ia="Méthode simple des facteurs de sensibilité (ajout IA) : $C_x = \\dfrac{I_x/S_x}{\\sum_i I_i/S_i}$, où $S_i$ est le facteur de sensibilité tabulé de l'élément i.",
    formules=[("C_x = \\frac{I_x/S_x}{\\sum_i I_i/S_i}", ["$C_x$ : fraction atomique de l'élément x", "$I_x$ : intensité (pic à pic ou aire)", "$S_x$ : facteur de sensibilité relative (tabulé)", "ajout IA"])],
    exemple=EX("Pics Fe (I = 30, S = 0,20) et Cr (I = 12, S = 0,30). Composition ?", ["Fe : 30/0,20 = 150 ; Cr : 12/0,30 = 40.", "Somme : 190.", "C_Fe = 150/190 = 79 % ; C_Cr = 40/190 = 21 %."], "≈ 79 % Fe, 21 % Cr (atomique).", "ajout IA (valeurs inventées pour l'exemple)"),
    pieges=["Comparer directement des intensités d'éléments différents sans facteurs de sensibilité."], liens=[f"[Slide 17]({L(17)})."])
slides["aes:17"] = S("Analyse quantitative avec des échantillons « témoins »",
    "On compare l'intensité de l'élément x dans l'échantillon inconnu (u) et dans un **témoin** (s) de composition connue :\n"
    "$\\dfrac{N_x^u}{N_x^s} = \\dfrac{I_x^u\\,\\lambda^s\\,(1+R_B^s)}{I_x^s\\,\\lambda^u\\,(1+R_B^u)}$.\n"
    "**Avantages** : inutile de connaître des grandeurs « obscures » : section efficace d'ionisation $\\sigma_i$, rendement Auger, rétrodiffusion, profondeur d'échappement.\n"
    "**Désavantages** : il faut **préparer des témoins** ; valable seulement pour des échantillons **homogènes** ; **précision assez faible**.",
    formules=[("\\frac{N_x^u}{N_x^s} = \\frac{I_x^u\\,\\lambda^s\\,(1+R_B^s)}{I_x^s\\,\\lambda^u\\,(1+R_B^u)}", ["N : concentration de x (u = inconnu, s = témoin)", "I : intensité Auger mesurée", "λ : libre parcours moyen dans chaque matrice", "$R_B$ : facteur de rétrodiffusion"])],
    exemple=EX("Le pic Ni mesuré sur l'inconnu vaut 0,40 fois celui d'un témoin de Ni pur ; on suppose λ et $R_B$ identiques. Concentration ?", ["Avec λ et R_B égaux, $N^u/N^s = I^u/I^s$ = 0,40.", "Le témoin est du Ni pur (100 %)."], "≈ 40 % de Ni (précision faible).", "ajout IA"),
    pieges=["Oublier que les corrections λ et $R_B$ dépendent de la matrice."], liens=["Précision Δc/c de l'AES : 10-30 % ([chapitre 2, slide 14](#/cours/ch02/14))."])

td = {"exercices": [
    {"id": "aes-ex1", "titre": "TD AES, questions 1 et 2 : principe et raies Auger des éléments légers", "doc": "td_aes", "pages": [2, 3], "corrige_prof": False,
     "enonce_texte": "La figure 1 représente les raies Auger des éléments légers de Be au Na. On y observe de multiples pics associés aux multiples transitions Auger impliquées.\n1- Rappeler le principe de la technique de spectrométrie d'électrons Auger (AES). Écrire l'énergie correspondant à une transition XYY'.\n2- À quelles transitions correspondent les pics pour les différents éléments ?",
     "alertes": ["Positions des pics lues sur la figure 1 (spectres dérivés) : la précision est de quelques eV."],
     "slides_lies": [f"[AES slide 2 : effet Auger]({L(2)})", f"[AES slide 3 : nomenclature]({L(3)})", f"[AES slide 8 : éléments légers]({L(8)})", f"[AES slide 9 : sensibilité de surface]({L(9)})"],
     "questions": [
        {"num": "1", "texte": "Principe de l'AES ; énergie d'une transition XYY'.",
         "etapes": ["Un faisceau d'électrons (3-10 keV) crée une **lacune** dans un niveau de cœur X d'un atome de la surface.", "Un électron d'un niveau Y comble la lacune ; l'énergie libérée éjecte un électron d'un niveau Y' : c'est l'**électron Auger** (processus non radiatif, en compétition avec l'émission X : a + ω = 1).",
                    "Son énergie ne dépend que des niveaux de l'atome : elle **identifie l'élément**.", "On mesure l'énergie des électrons émis avec un analyseur (CMA ou hémisphérique) sous ultravide ; on trace N(E) ou sa dérivée.",
                    "Seuls les électrons des ≈ 3λ premiers nm sortent sans perte : c'est une **analyse de surface** (≈ 1-3 nm).", "Énergie : $E_{XYY'} = E_X - E_Y - E^*_{Y'}$ (− travail de sortie φ du spectromètre)."],
         "resultat": "$E_{XYY'} = E_X - E_Y - E^*_{Y'}$."},
        {"num": "2", "texte": "Transitions correspondant aux pics des éléments Be à Na.",
         "etapes": ["Ces éléments n'ont que les couches K et L (plus 3s pour Na) : transitions **KLL**.",
                    "Calcul KL2,3L2,3 = $E_K - 2E_{L2,3}$ (table du Chap 2, slide 12) : B 188 − 10 = 178 ; C 284 − 14 = 270 ; N 399 − 18 = 381 ; O 532 − 14 = 518 ; F 686 − 18 = 668 ; Na 1072 − 62 = 1010 eV.",
                    "Pics principaux mesurés : Be 104 ; B 179 ; C 272 ; N 379 ; O 503 ; F 647 ; Na 990 eV : ce sont les **KL2,3L2,3** (le plus énergétique de chaque élément).",
                    "Les petits pics à plus basse énergie (N 360, 348 ; O 483, 468 ; F 621, 600 ; Na 962, 951, 923) sont **KL1L2,3** puis **KL1L1** (un niveau L1 plus profond est retranché).",
                    "Les valeurs mesurées sont 0 à 20 eV plus basses que le calcul simple : relaxation (niveaux E* d'un atome déjà ionisé), travail de sortie, état chimique.",
                    "Ajout IA : pour Be, B et C, les niveaux L forment la bande de valence : on note aussi ces transitions **KVV**. Pour Na, un électron 3s (couche M) peut participer (KL2,3M), d'où un pic supplémentaire (hypothèse)."],
         "resultat": "Pic principal de chaque élément = KL2,3L2,3 ; petits pics = KL1L2,3 et KL1L1.", "verif": "valeurs KL2,3L2,3 recalculées avec Python."},
     ]},
    {"id": "aes-ex2", "titre": "TD AES, question 3 : identifier des éléments par leurs transitions LMM", "doc": "td_aes", "pages": [2, 4], "corrige_prof": False,
     "enonce_texte": "3- Identifier les éléments correspondant à la figure 2 sachant que les pics observés correspondent à des transitions Auger du type LMM.",
     "alertes": ["Positions lues sur la figure 2 (± 5 eV). Les énergies de liaison utilisées pour le calcul viennent de tables (X-ray Data Booklet, ajout IA) ; la table du cours donne des résultats voisins."],
     "slides_lies": [f"[AES slide 13 : exemple et abaque]({L(13)})", f"[AES slide 12 : procédure]({L(12)})", f"[AES slide 4 : familles KLL, LMM, MNN]({L(4)})"],
     "questions": [{"num": "3", "texte": "Identifier les éléments (transitions LMM).",
        "etapes": ["Lecture des minima : ≈ 488, 529, 598, 651, 703 et 848 eV (+ un pic vers 45 eV).",
                   "Calcul des trois transitions $L_3M_{2,3}M_{2,3}$, $L_3M_{2,3}M_{4,5}$, $L_3M_{4,5}M_{4,5}$ : **Cr** 489 / 530 / 571 ; **Fe** 598 / 648 / 698 ; **Ni** 719 / 783 / 847 eV (autres métaux : Ti 387-449 ; V 437-509 ; Mn 543-633 ; Co 659-773 ; Cu 783-927).",
                   "529 eV (et 488) → **chrome** ; 703 eV (et 598, 651) → **fer**, ses trois pics sont présents ; 848 eV → **nickel** (ses pics 719 et 783 sont faibles et masqués par ceux du fer).",
                   "Le pic vers 45 eV : transitions M2,3VV de ces métaux (ajout IA).",
                   "Le fer donne les pics les plus intenses : élément majoritaire.", "Contrôle avec l'abaque du cours (slide 13) : la branche LMM passe par ces énergies pour Z = 24, 26, 28."],
        "resultat": "Fe, Cr, Ni : surface d'un acier inoxydable.", "verif": "énergies LMM calculées avec Python (écart ≤ 4 eV avec le tableau)."}]},
]}
fiche = {
    "essentiel": ["L'**électron Auger** est éjecté quand l'énergie d'une transition (lacune X comblée par Y) est donnée à un électron Y' : $E = E_X - E_Y - E^*_{Y'}$.",
                  "L'énergie Auger ne dépend **pas** du faisceau : elle identifie l'élément ; l'Auger domine pour les **éléments légers** (a + ω = 1).",
                  "Familles : **KLL** (légers), **LMM** (Z moyens, ex. Fe, Cr, Ni), **MNN** (lourds).",
                  "Technique de **surface** : 95 % du signal vient de **3λ** (quelques nm) ; ultravide obligatoire.",
                  "Spectre **dérivé** dN(E)/dE : on lit le **minimum** ; quantification par hauteur pic à pic ou aire, avec témoins ou facteurs de sensibilité."],
    "definitions": [{"terme": "KL1L2", "def": "lacune en K, comblée par L1, électron Auger éjecté de L2."}, {"terme": "Libre parcours moyen λ", "def": "distance moyenne sans perte d'énergie (≈ 0,5-2 nm)."},
                    {"terme": "CMA / HSA", "def": "analyseurs en énergie (miroirs cylindriques / hémisphérique)."}, {"terme": "SAM", "def": "microscopie Auger à balayage : cartes chimiques de surface."}],
    "formules": [{"tex": "E_{XYY'} = E_X - E_Y - E^*_{Y'}", "symboles": ["énergies de liaison (eV) ; * : atome déjà ionisé"]},
                 {"tex": "I_{out} = I_0 e^{-d/\\lambda} \\qquad 1 - e^{-3} = 95\\,\\%", "symboles": ["profondeur d'analyse ≈ 3λ"]},
                 {"tex": "\\frac{N_x^u}{N_x^s} = \\frac{I_x^u\\,\\lambda^s(1+R_B^s)}{I_x^s\\,\\lambda^u(1+R_B^u)}", "symboles": ["quantification par témoin"]}],
    "methode": ["Identifier : lire les minima du spectre dérivé ; choisir la famille (KLL, LMM, MNN) selon la zone d'énergie ; calculer $E_X - E_Y - E_{Y'}$ avec la table ou utiliser l'abaque ; confirmer avec tous les pics de l'élément.",
                "Les valeurs mesurées sont 0-20 eV plus basses que le calcul simple (relaxation, travail de sortie)."],
    "pieges": ["Croire que l'énergie Auger dépend de E₀.", "Lire le maximum au lieu du minimum du spectre dérivé.", "Oublier que l'analyse ne concerne que quelques nm (contamination C, O).",
               "Slide 6 : le terme retranché pour Si KL1L2 est $E_{L2}$ (≈ 100 eV), et L1 → K est interdit pour l'émission X (à vérifier)."],
    "a_apprendre": ["Les 4 étapes de l'effet Auger et la formule $E_X - E_Y - E^*_{Y'}$.", "Nomenclature KL1L2.", "Facteurs : section d'ionisation, rendement Auger, rétrodiffusion.", "Spectre direct et dérivé.", "La règle des 3λ (95 %).", "Procédure d'identification et l'exemple Cr/Fe/Ni.", "Avantages et inconvénients des témoins."],
    "sources": "Spectromètrie Auger (AES), slides 1-17 ; TD de spectrométrie d'électrons Auger.",
}
quiz = [
    Q("Énergie de l'électron Auger KL1L2 :", ["$E_K - E_{L1}$", "$E_K - E_{L1} - E^*_{L2}$", "$E_0 - E_K$", "$h\\nu - E_K$"], 1, "Slide 3."),
    Q("L'énergie d'un électron Auger dépend :", ["de l'énergie du faisceau", "des niveaux de l'atome émetteur", "de l'angle de détection", "du courant de sonde"], 1, "Elle est caractéristique de l'élément."),
    Q("Pour le fer, on utilise surtout les transitions :", ["KLL", "LMM", "MNN", "KVV"], 1, "Slides 4 et 13."),
    Q("95 % des électrons détectés viennent d'une épaisseur de :", ["λ", "2λ", "3λ", "1 µm"], 2, "Slide 9 : 1 − e⁻³ = 0,95."),
    Q("Pourquoi utilise-t-on le spectre dérivé ?", ["pour augmenter la résolution latérale", "pour supprimer le fond et faire ressortir les pics", "pour mesurer la profondeur", "pour éviter l'ultravide"], 1, "Slide 7."),
    Q("Pics LMM à 529, 703 et 848 eV :", ["Ti, V, Mn", "Cr, Fe, Ni", "Cu, Zn, Ga", "C, N, O"], 1, "Slide 13 et TD AES."),
    Q("Le principal pic de l'oxygène (≈ 503 eV) est la transition :", ["KL1L1", "KL2,3L2,3", "LMM", "MNN"], 1, "TD AES, question 2."),
    Q("Quel élément l'AES ne peut-il pas détecter ?", ["Li", "C", "He", "O"], 2, "Il faut au moins 3 électrons (H et He exclus) ; ajout IA."),
    Q("L'analyseur à miroirs cylindriques (CMA) sert à :", ["accélérer les électrons", "trier les électrons selon leur énergie", "décaper la surface", "détecter les X"], 1, "Slide 11."),
    Q("Un inconvénient de la quantification par témoins :", ["il faut connaître la section d'ionisation", "valable seulement pour des échantillons homogènes", "elle est très précise", "elle ne demande aucun étalon"], 1, "Slide 17."),
]
cartes = [("Les 4 étapes de l'effet Auger ?", "Lacune ; comblée par un électron supérieur ; énergie donnée à un 3ᵉ électron (Auger) ; atome doublement ionisé + 2 électrons émis."),
          ("Énergie XYY' ?", "$E_X - E_Y - E^*_{Y'}$ (− φ)."),
          ("Familles de transitions selon Z ?", "KLL (légers), LMM (moyens), MNN (lourds)."),
          ("Facteurs influençant les pics Auger ?", "Section efficace d'ionisation, rendement Auger, rétrodiffusion."),
          ("Profondeur d'analyse AES ?", "≈ 3λ (95 % du signal), quelques nm."),
          ("Spectre direct vs dérivé ?", "N(E) : petits pics sur un gros fond ; dN/dE : fond supprimé, on lit le minimum."),
          ("Instrumentation AES ?", "Ultravide, canon à électrons, analyseur CMA ou HSA, détecteur, canon à ions (décapage)."),
          ("TD AES, figure 2 (LMM) ?", "529 eV Cr ; 703 eV Fe ; 848 eV Ni : acier inox."),
          ("Si KL1L2 ?", "1839 − 149 − 100 = 1590 eV ≈ 1600 eV."),
          ("Témoins : avantages / inconvénients ?", "Pas besoin de σ, a, R_B, λ / préparer des témoins, échantillons homogènes, précision faible.")]
write("ch06", slides, td, fiche, quiz, cartes, keys("aes", range(1, 18)))

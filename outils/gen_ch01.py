# Contenu du chapitre 1 : slides, TD1, fiche, quiz et cartes. Calculs vérifiés ici même.
import json, os, sys, math

SITE = sys.argv[1]
D = os.path.join(SITE, "data")
for sub in ("chapitres", "td", "fiches", "entrainement"):
    os.makedirs(os.path.join(D, sub), exist_ok=True)

# ---------- calculs de contrôle (constantes de l'énoncé du TD1) ----------
e, m, h, c = 1.6e-19, 9.1e-31, 6.62e-34, 3e8
coef = h / math.sqrt(2 * m * e) * 1e10            # Å·√eV
assert abs(coef - 12.27) < 0.01
def calc(EeV):
    v = math.sqrt(2 * EeV * e / m)
    lam = h / math.sqrt(2 * m * EeV * e) * 1e10
    corr = 1 / math.sqrt(1 + EeV * e / (2 * m * c * c))
    g = 1 + EeV * e / (m * c * c)
    vr = c * math.sqrt(1 - 1 / g ** 2)
    return v, lam, corr, lam * corr, vr
T = {E: calc(E) for E in (1e4, 1e5, 1e6)}
assert abs(T[1e4][1] - 0.1227) < 1e-3 and abs(T[1e5][3] - 0.0370) < 1e-3 and abs(T[1e6][3] - 0.0087) < 1e-3
mAr = 40e-3 / 6.02e23
vAr = math.sqrt(2 * 1e4 * e / mAr)
lAr = h / (mAr * vAr) * 1e10
assert abs(vAr - 2.195e5) < 1e3 and abs(lAr - 4.54e-4) < 1e-6
# k_B : 1 eV en kelvins
assert round(1.602176634e-19 / 1.380649e-23) == 11605
# Fer : W_K - W_L3 (table slide 12)
assert 7114 - 710 == 6404

CH2 = "Chap 2"
def src(p): return f"{CH2}, slide {p}"

slides = {}

slides["chap2:4"] = {
    "titre": "Les échelles de la matière (exemple du fer)",
    "explication": "Le slide montre qu'un même matériau, le **fer**, se décrit à plusieurs échelles :\n"
                   "- **macroscopique** : la pièce de métal ;\n- **microscopique** (environ 100 µm) : le fer est **polycristallin**, c'est-à-dire fait de nombreux grains (cristaux) collés ;\n"
                   "- chaque grain est un **monocristal** à **maille cubique centrée** (environ 1 nm pour quelques mailles) ;\n- **nanoscopique** : l'**atome** de fer (environ 0,1 nm), avec son noyau et ses 26 électrons.\n"
                   "Chaque technique de caractérisation « regarde » une de ces échelles.",
    "ajout_ia": "Retenez l'ordre de grandeur : grain environ 100 µm = 10⁻⁴ m ; maille environ 0,3 nm ; atome environ 0,1 nm = 1 Å. Il y a un facteur 1 million entre un grain et un atome.",
    "definitions": [
        {"terme": "Polycristallin", "def": "formé de nombreux petits cristaux (grains) d'orientations différentes."},
        {"terme": "Monocristal", "def": "un seul cristal, dont l'arrangement des atomes est parfaitement périodique."},
        {"terme": "Maille cubique centrée (CC)", "def": "cube avec un atome à chaque sommet et un au centre ; c'est la structure du fer α à température ambiante."},
        {"terme": "Ångström (Å)", "def": "1 Å = 0,1 nm = 10⁻¹⁰ m ; c'est la taille typique d'un atome."},
    ],
    "formules": [],
    "exemple": {"enonce": "Combien d'atomes de fer (environ 0,25 nm de diamètre) peut-on aligner sur un grain de 100 µm ?",
                "etapes": ["Convertir : 100 µm = 100 × 10⁻⁶ m = 10⁻⁴ m ; 0,25 nm = 2,5 × 10⁻¹⁰ m.",
                           "Diviser : 10⁻⁴ / 2,5 × 10⁻¹⁰ = 4 × 10⁵."],
                "resultat": "environ 400 000 atomes sur la largeur d'un grain.", "source": "ajout IA (diamètre du fer : valeur approchée)"},
    "pieges": ["Confondre µm (10⁻⁶ m) et nm (10⁻⁹ m).", "Croire qu'un métal est un seul cristal : il est presque toujours polycristallin."],
    "td": ["td1-ex1"],
    "liens": ["Les échelles et les outils pour les observer : [chapitre 2](#/cours/ch02).",
              "La taille des grains se voit au MEB ([chapitre 4](#/cours/ch04)) ; la maille se mesure par DRX ([chapitre 8](#/cours/ch08))."],
}

slides["chap2:5"] = {
    "titre": "Structure atomique : noyau et nuage électronique",
    "explication": "Un atome est formé :\n- d'un **noyau** de **A nucléons** : **Z protons** et **A − Z neutrons** ;\n- d'un **nuage électronique** de **Z électrons** (atome neutre).\n"
                   "On note l'élément ${}^{A}_{Z}X$, par exemple ${}^{235}_{92}\\mathrm{U}$ : 92 protons, 235 − 92 = 143 neutrons.\n"
                   "La **structure électronique** (comment les électrons sont rangés) est ce qu'étudient la plupart des techniques du cours. La **structure du noyau** concerne surtout les techniques nucléaires.\n"
                   "Le slide rappelle aussi les préfixes : µm = 10⁻⁶ m, nm = 10⁻⁹, pm = 10⁻¹², fm = 10⁻¹⁵ (1 fermi), am = 10⁻¹⁸ m.",
    "definitions": [
        {"terme": "Z (numéro atomique)", "def": "nombre de protons, qui est aussi le nombre d'électrons de l'atome neutre ; il définit l'élément chimique."},
        {"terme": "A (nombre de masse)", "def": "nombre de nucléons (protons + neutrons)."},
        {"terme": "Fermi (F)", "def": "1 F = 1 fm = 10⁻¹⁵ m, l'unité de taille des noyaux."},
    ],
    "formules": [{"tex": "N = A - Z", "symboles": ["N : nombre de neutrons (sans unité)", "A : nombre de nucléons", "Z : nombre de protons"]}],
    "exemple": {"enonce": "Combien de protons, neutrons et électrons dans ${}^{56}_{26}\\mathrm{Fe}$ ?",
                "etapes": ["Z = 26, donc 26 protons et, si l'atome est neutre, 26 électrons.", "N = A − Z = 56 − 26 = 30 neutrons."],
                "resultat": "26 protons, 30 neutrons, 26 électrons.", "source": "Chap 2, slide 6 (valeurs du fer)"},
    "pieges": ["Confondre A et Z dans la notation ${}^{A}_{Z}X$ : A (le plus grand) est en haut.", "Oublier qu'un ion n'a pas Z électrons."],
    "td": ["td1-ex1"], "liens": ["Les techniques d'analyse « lisent » Z grâce aux électrons : EDX ([chapitre 5](#/cours/ch05)), Auger ([chapitre 6](#/cours/ch06)), XPS ([chapitre 7](#/cours/ch07))."],
}

slides["chap2:6"] = {
    "titre": "Structure du noyau (exemple du fer)",
    "explication": "Le noyau du fer contient **56 nucléons** : 26 protons et 30 neutrons. Sa taille est d'environ **10 fm** (10⁻¹⁴ m), alors que l'atome mesure environ **1 Å** (10⁻¹⁰ m) : le noyau est **10 000 fois plus petit** que l'atome.\n"
                   "Chaque nucléon est fait de **3 quarks** : proton = uud (charge +2/3 + 2/3 − 1/3 = **+1 e**), neutron = udd (charge **0**).\n"
                   "Masses : électron 9,108·10⁻³¹ kg (0,511 MeV) ; proton 1,672·10⁻²⁷ kg (938,21 MeV) ; neutron 1,675·10⁻²⁷ kg (939,51 MeV).",
    "ajout_ia": "Le proton est environ **1836 fois** plus lourd que l'électron. C'est pourquoi, à même énergie, un ion est beaucoup plus lent qu'un électron (TD1, question 4).",
    "definitions": [{"terme": "Quark u (up)", "def": "charge +2/3 e."}, {"terme": "Quark d (down)", "def": "charge −1/3 e."},
                    {"terme": "Énergie de masse", "def": "$E = mc^2$ ; pour l'électron, $m_e c^2$ = 0,511 MeV = 511 keV."}],
    "formules": [{"tex": "E = m c^2", "symboles": ["E : énergie de masse (J ou eV)", "m : masse (kg)", "c = 3·10⁸ m/s : vitesse de la lumière"]}],
    "exemple": {"enonce": "Vérifier que $m_e c^2$ = 0,511 MeV.",
                "etapes": ["$m_e c^2$ = 9,108·10⁻³¹ × (2,998·10⁸)² = 8,19·10⁻¹⁴ J.", "En eV : 8,19·10⁻¹⁴ / 1,602·10⁻¹⁹ = 5,11·10⁵ eV."],
                "resultat": "0,511 MeV : c'est la valeur du slide.", "source": "ajout IA (vérification des données du slide 6)"},
    "pieges": ["Confondre la taille du noyau (fm) et celle de l'atome (Å) : un facteur 10⁴."],
    "td": ["td1-ex2"], "liens": ["$m_e c^2$ = 511 keV sert dans la correction relativiste du slide 19."],
}

slides["chap2:7"] = {
    "titre": "Nombres quantiques n et l",
    "explication": "Chaque électron d'un atome est décrit par **4 nombres quantiques**. Ce slide présente les deux premiers.\n"
                   "- **n (principal)** : le niveau d'énergie principal, la « couche ». n = 1, 2, 3… correspond aux couches K, L, M… Plus n est grand, moins l'électron est lié.\n"
                   "- **l (secondaire)** : la sous-couche (forme de l'orbitale), de 0 à n − 1, notée par les lettres s (l = 0), p (l = 1), d (l = 2), f (l = 3).",
    "alertes": ["Le slide écrit « Plus grand est n, plus faible est l'énergie ». Il faut comprendre : plus faible est l'**énergie de liaison** (l'électron est moins lié). L'énergie de l'électron, elle, augmente (elle est moins négative) quand n augmente. Formulation à confirmer avec le professeur."],
    "definitions": [{"terme": "Couche", "def": "ensemble des électrons de même n : K (n = 1), L (2), M (3), N (4)."},
                    {"terme": "Sous-couche", "def": "ensemble des électrons de mêmes n et l : 1s, 2s, 2p, 3s, 3p, 3d…"}],
    "formules": [{"tex": "0 \\le l \\le n-1", "symboles": ["n : nombre quantique principal (entier ≥ 1)", "l : nombre quantique secondaire (entier)"]}],
    "exemple": {"enonce": "Quelles sous-couches existe-t-il pour n = 3 ?",
                "etapes": ["l va de 0 à n − 1 = 2.", "l = 0 donne 3s ; l = 1 donne 3p ; l = 2 donne 3d."],
                "resultat": "3s, 3p, 3d (couche M).", "source": "TD1, exercice 1 (tableau, ligne M)"},
    "pieges": ["Croire que l peut valoir n : il s'arrête à n − 1 (pas de « 2d »).", "Confondre la lettre de la couche (K, L, M) et celle de la sous-couche (s, p, d)."],
    "td": ["td1-ex1"], "liens": ["Ces notations reviennent dans les raies X (Kα…) au [chapitre 5](#/cours/ch05) et dans les pics XPS (Cu 2p) au [chapitre 7](#/cours/ch07)."],
}

slides["chap2:8"] = {
    "titre": "Nombres quantiques m_l et m_s",
    "explication": "Les deux derniers nombres quantiques :\n"
                   "- **$m_l$ (magnétique)** : l'**orientation** de l'orbitale dans l'espace. Il prend les valeurs entières de −l à +l, soit **2l + 1 valeurs**. Par exemple, pour l = 1 (p) : $m_l$ = −1, 0, +1, donc 3 orbitales p.\n"
                   "- **$m_s$ (spin)** : +1/2 ou −1/2. Deux électrons d'une même orbitale ont des spins opposés : c'est le **principe de Pauli**, qui limite chaque orbitale à **2 électrons**.\n"
                   "Le slide précise que ces deux nombres n'ont pas d'effet sur l'énergie (dans ce modèle simple).",
    "definitions": [{"terme": "Orbitale", "def": "état défini par (n, l, $m_l$) ; elle contient au plus 2 électrons."},
                    {"terme": "Principe de Pauli", "def": "deux électrons d'un atome ne peuvent pas avoir les 4 mêmes nombres quantiques (ajout IA : nom du principe)."}],
    "formules": [{"tex": "-l \\le m_l \\le +l \\quad (2l+1 \\text{ valeurs}) \\qquad m_s = \\pm\\tfrac{1}{2}", "symboles": ["$m_l$ : nombre quantique magnétique (entier)", "$m_s$ : nombre quantique de spin"]}],
    "exemple": {"enonce": "Combien d'électrons peut contenir une sous-couche d ?",
                "etapes": ["d correspond à l = 2.", "$m_l$ prend 2l + 1 = 5 valeurs, donc 5 orbitales.", "2 électrons par orbitale : 5 × 2 = 10."],
                "resultat": "10 électrons (c'est le « 3d¹⁰ » maximal).", "source": "TD1, exercice 1"},
    "pieges": ["Confondre nombre d'orbitales (2l + 1) et nombre d'électrons (2(2l + 1))."],
    "td": ["td1-ex1"], "liens": [],
}

slides["chap2:9"] = {
    "titre": "Structure électronique d'un atome à plusieurs électrons ; configuration du fer",
    "explication": "Trois règles :\n- une couche n contient au plus **2n²** électrons ;\n- plus on ajoute de couches, plus l'atome est gros ;\n"
                   "- la **configuration électronique** liste les sous-couches occupées avec leur nombre d'électrons en exposant, par exemple 1s² 2s² 2p⁶ 3s².\n"
                   "Pour le **fer (Z = 26)** : **1s² 2s² 2p⁶ 3s² 3p⁶ 3d⁶ 4s²**.",
    "ajout_ia": "L'ordre de remplissage suit la règle de Klechkowski : 1s, 2s, 2p, 3s, 3p, **4s puis 3d**. On remplit donc 4s² avant 3d⁶, même si on écrit souvent 3d avant 4s dans la configuration finale.",
    "definitions": [{"terme": "Configuration électronique", "def": "répartition des électrons dans les sous-couches, du plus lié au moins lié."}],
    "formules": [{"tex": "N_{max}(n) = 2n^2", "symboles": ["$N_{max}$ : nombre maximal d'électrons dans la couche", "n : numéro de la couche (K = 1, L = 2, M = 3)"]}],
    "exemple": {"enonce": "Vérifier que la configuration du fer contient bien 26 électrons, et donner le nombre d'électrons par couche.",
                "etapes": ["Couche K : 1s² → 2.", "Couche L : 2s² 2p⁶ → 8 (= 2 × 2²).", "Couche M : 3s² 3p⁶ 3d⁶ → 14 (le maximum serait 18).", "Couche N : 4s² → 2.", "Total : 2 + 8 + 14 + 2 = 26 ✓."],
                "resultat": "K² L⁸ M¹⁴ N².", "source": "TD1, exercice 1, question 2"},
    "pieges": ["Écrire 3d⁸ et oublier 4s².", "Compter 2n² pour la couche M du fer : elle n'est pas pleine (14 sur 18)."],
    "td": ["td1-ex1"], "liens": ["Les électrons des couches K et L du fer donnent ses raies X (Fe Kα = 6,40 keV) : [chapitre 5](#/cours/ch05)."],
}

slides["chap2:10"] = {
    "titre": "Nombres quantiques et structure électronique (niveaux K, L1-L3, M1-M5)",
    "explication": "Ce tableau est **très important pour la suite** : il montre comment les sous-couches se découpent en **niveaux** à cause du couplage entre le mouvement de l'électron et son spin (**couplage spin-orbite**, nombre $j = l \\pm 1/2$).\n"
                   "- n = 1 : **K** (s, j = 1/2).\n- n = 2 : **L1** (2s, j = 1/2), **L2** (2p, j = 1/2), **L3** (2p, j = 3/2).\n- n = 3 : **M1** (3s), **M2** (3p, 1/2), **M3** (3p, 3/2), **M4** (3d, 3/2), **M5** (3d, 5/2).\n"
                   "Chaque niveau j contient **2j + 1** électrons au maximum (une valeur par $m_j$, de −j à +j). Exemple : L3 (j = 3/2) contient 4 électrons, L2 (j = 1/2) en contient 2.",
    "alertes": ["La dernière colonne est titrée « $m_s$ », mais elle contient les valeurs −j … +j (jusqu'à ±5/2). Ce sont en fait les valeurs de **$m_j$**. Probable erreur de notation du slide, à confirmer."],
    "definitions": [{"terme": "j", "def": "nombre quantique de moment cinétique total, $j = l \\pm \\tfrac12$ (pour l = 0, seulement j = 1/2)."},
                    {"terme": "Niveaux L1, L2, L3", "def": "2s1/2, 2p1/2, 2p3/2 : c'est la notation utilisée pour les raies X et les transitions Auger."}],
    "formules": [{"tex": "j = l \\pm \\tfrac{1}{2} \\qquad N_{max}(j) = 2j + 1", "symboles": ["l : nombre quantique secondaire", "j : moment cinétique total", "$N_{max}(j)$ : nombre maximal d'électrons du niveau"]}],
    "exemple": {"enonce": "Vérifier que les niveaux L1, L2 et L3 contiennent ensemble les 8 électrons de la couche L.",
                "etapes": ["L1 (j = 1/2) : 2 × 1/2 + 1 = 2 électrons.", "L2 (j = 1/2) : 2 électrons.", "L3 (j = 3/2) : 2 × 3/2 + 1 = 4 électrons.", "Total : 2 + 2 + 4 = 8 = 2n² pour n = 2 ✓."],
                "resultat": "8 électrons ; le rapport L3/L2 = 4/2 = 2 explique le rapport d'aires 2 : 1 des pics 2p3/2 et 2p1/2 en XPS.", "source": "ajout IA (lien avec XPS slide 10)"},
    "pieges": ["Croire que L2 et L3 sont deux sous-couches différentes : ce sont deux niveaux de la **même** sous-couche 2p.", "Oublier que s (l = 0) ne se dédouble pas."],
    "td": ["td1-ex1"],
    "liens": ["Raies Kα1 = K − L3 et Kα2 = K − L2 : [chapitre 5](#/cours/ch05).", "Transitions Auger KL1L2, LMM : [chapitre 6](#/cours/ch06).", "Doublets 2p3/2 et 2p1/2 en XPS : [chapitre 7](#/cours/ch07)."],
}

slides["chap2:11"] = {
    "titre": "Exercice : représenter la structure électronique du fer",
    "explication": "Ce slide est une **question posée en cours**, identique au TD1 (exercice 1, question 2). On représente chaque orbitale par une case et chaque électron par une flèche (↑ ou ↓).\n"
                   "Pour le fer : 1s² 2s² 2p⁶ 3s² 3p⁶ sont pleins. Les **6 électrons 3d** se répartissent dans **5 cases** : d'abord un électron ↑ par case (5 électrons), puis le 6ᵉ (↓) dans la première case. Enfin 4s².",
    "ajout_ia": "La règle « une flèche par case avant de les apparier » s'appelle la **règle de Hund**. Elle laisse **4 électrons célibataires** dans la sous-couche 3d du fer, ce qui explique son magnétisme.",
    "definitions": [{"terme": "Électron célibataire", "def": "seul dans son orbitale (non apparié)."}],
    "formules": [],
    "exemple": {"enonce": "Représenter la sous-couche 3d⁶ du fer en cases quantiques.",
                "etapes": ["5 cases pour l = 2 ($m_l$ = −2 … +2).", "Placer 5 électrons ↑, un par case.", "Placer le 6ᵉ électron ↓ dans la première case."],
                "resultat": "[↑↓] [↑] [↑] [↑] [↑] : 4 électrons célibataires.", "source": "TD1, exercice 1, question 2 (correction proposée par IA, à vérifier)"},
    "pieges": ["Mettre deux électrons dans la même case avant d'avoir rempli toutes les cases (contraire à la règle de Hund).", "Oublier la sous-couche 4s²."],
    "td": ["td1-ex1"], "liens": [],
}

slides["chap2:12"] = {
    "titre": "Tables des énergies de liaison W (éléments légers et première série de transition)",
    "explication": "Ce slide est un **outil de travail** : il donne, en **eV**, l'énergie qu'il faut fournir pour arracher un électron de chaque niveau (K, L1, L2, L3, M…) pour Z = 1 (H) à 30 (Zn).\n"
                   "Exemples : carbone K = 284 eV ; oxygène K = 532 eV ; fer K = 7114 eV, L3 = 710 eV ; cuivre K = 8979 eV, L3 = 931 eV.\n"
                   "Les valeurs entre parenthèses sont des niveaux de valence (peu précis). Plus Z augmente, plus les électrons de cœur sont liés.",
    "ajout_ia": "Avec cette table, on calcule les énergies mesurées par les trois grandes techniques d'analyse : raie X ($W_K - W_{L3}$), électron Auger ($W_K - W_{L} - W_{L}$), photoélectron XPS ($h\\nu - W$). Gardez-la sous la main pour les TD EDX, AES et XPS.",
    "definitions": [{"terme": "Énergie de liaison W", "def": "énergie minimale pour arracher un électron d'un niveau donné et l'envoyer hors de l'atome (eV)."}],
    "formules": [{"tex": "E_{K\\alpha_1} \\approx W_K - W_{L3}", "symboles": ["$E_{K\\alpha_1}$ : énergie du photon X Kα1 (eV)", "$W_K$, $W_{L3}$ : énergies de liaison des niveaux K et L3 (eV)"]}],
    "exemple": {"enonce": "Calculer l'énergie de la raie Kα1 du fer avec cette table.",
                "etapes": ["Lire : Fe, $W_K$ = 7114 eV ; $W_{L3}$ = 710 eV.", "$E = W_K - W_{L3}$ = 7114 − 710 = 6404 eV."],
                "resultat": "6,40 keV : c'est la valeur tabulée de Fe Kα (calcul vérifié avec Python).", "source": "ajout IA (préparation du TD EDX)"},
    "pieges": ["Les énergies sont en **eV**, pas en keV.", "Ne pas confondre l'énergie de liaison (dans l'atome) et l'énergie du photon émis (différence de deux niveaux)."],
    "td": ["td1-ex1"],
    "liens": ["Utilisée pour corriger les TD EDX ([chapitre 5](#/cours/ch05)), AES ([chapitre 6](#/cours/ch06)) et XPS ([chapitre 7](#/cours/ch07))."],
}

slides["chap2:13"] = {
    "titre": "Énergies de liaison W de quelques éléments lourds",
    "explication": "Même tableau pour des éléments lourds : Zr (40), Nb (41), Mo (42), Ag (47), W (74), Au (79), Pb (82), U (92), avec les niveaux 1s à 3d5/2. Exemple : or, K = 80 725 eV ; plomb, K = 88 005 eV.\n"
                   "Les énergies K deviennent très grandes (plusieurs dizaines de keV) : un faisceau d'électrons de 20 keV ne peut pas ioniser la couche K de ces éléments. On utilise alors leurs raies **L** ou **M**.",
    "ajout_ia": "Pour ioniser un niveau, l'énergie incidente doit dépasser son énergie de liaison (en pratique, de 2 à 3 fois plus pour un bon rendement). Au MEB à 20 kV, on analyse l'or par ses raies M (environ 2,1 keV) ou L (environ 9,7 keV), pas K.",
    "definitions": [{"terme": "Notation des niveaux", "def": "1s = K ; 2s = L1 ; 2p1/2 = L2 ; 2p3/2 = L3 ; 3s = M1 ; 3p1/2 = M2 ; 3p3/2 = M3 ; 3d3/2 = M4 ; 3d5/2 = M5."}],
    "formules": [{"tex": "E_0 > W_{\\text{niveau}}", "symboles": ["$E_0$ : énergie des électrons incidents (eV)", "$W$ : énergie de liaison du niveau à ioniser (eV)"]}],
    "exemple": {"enonce": "Un MEB fonctionne à 20 kV. Peut-on exciter la raie K du molybdène ?",
                "etapes": ["Lire : Mo, $W_K$ = 20 000 eV.", "Les électrons ont $E_0$ = 20 keV = 20 000 eV : juste égal, aucune marge.", "L'ionisation K est (presque) impossible ; on utilise la raie Mo L (vers 2,3 keV)."],
                "resultat": "Non, il faut plutôt analyser Mo par sa raie L.", "source": "ajout IA"},
    "pieges": ["Oublier de vérifier que $E_0$ dépasse l'énergie de liaison avant de chercher une raie K."],
    "td": [], "liens": ["Choix des raies en EDX : [chapitre 5](#/cours/ch05)."],
}

v10, l10, c10, lr10, vr10 = T[1e4]
slides["chap2:17"] = {
    "titre": "Caractéristiques des particules incidentes",
    "explication": "Pour décrire un faisceau (d'électrons, de photons…), on utilise :\n"
                   "- l'**intensité I** : nombre de particules par seconde (s⁻¹) ;\n- le **flux F** : intensité par unité de surface, F = I/S (cm⁻²·s⁻¹) ;\n"
                   "- l'**énergie E** (J ou eV) ;\n- le **vecteur d'onde $\\vec k$** : il donne la direction et le sens du faisceau, et son module dépend de l'énergie.\n"
                   "Le schéma montre un faisceau de flux F qui traverse une cible de surface S, de largeur Δl et de concentration atomique C : plus il y a d'atomes sur le trajet, plus il y a d'interactions.",
    "alertes": ["Le slide dit « module proportionnel à l'énergie ». Pour un électron, $k = \\sqrt{2mE}/\\hbar$ est proportionnel à $\\sqrt{E}$ ; pour un photon, $k = E/(\\hbar c)$ est bien proportionnel à E. À garder en tête."],
    "definitions": [{"terme": "Intensité I", "def": "I = N/t, en s⁻¹ (ou coups par seconde, cps)."},
                    {"terme": "Flux F", "def": "F = I/S, en cm⁻²·s⁻¹."}],
    "formules": [{"tex": "I = \\frac{N}{t} \\qquad F = \\frac{I}{S}", "symboles": ["N : nombre de particules (sans unité)", "t : durée (s)", "S : surface (cm²)", "I en s⁻¹ ; F en cm⁻²·s⁻¹"]}],
    "exemple": {"enonce": "Un faisceau d'électrons transporte un courant de 1 nA sur une tache de 1 µm². Calculer I et F.",
                "etapes": ["Un courant de 1 nA = 10⁻⁹ C/s. Chaque électron porte 1,6·10⁻¹⁹ C.", "I = 10⁻⁹ / 1,6·10⁻¹⁹ = 6,25·10⁹ électrons/s.", "S = 1 µm² = 10⁻⁸ cm².", "F = I/S = 6,25·10⁹ / 10⁻⁸ = 6,25·10¹⁷ cm⁻²·s⁻¹."],
                "resultat": "I ≈ 6·10⁹ s⁻¹ ; F ≈ 6·10¹⁷ cm⁻²·s⁻¹.", "source": "ajout IA (courant de sonde typique du MEB, slide MEB 28)"},
    "pieges": ["Oublier de convertir µm² en cm² (1 µm² = 10⁻⁸ cm²).", "Confondre intensité (par seconde) et flux (par seconde et par surface)."],
    "td": [], "liens": ["Les mêmes grandeurs (cps, flux, comptage) sont définies dans [CdM slide 9](#/cours/ch02)."],
}

slides["chap2:18"] = {
    "titre": "Formules des particules (électrons, ions…) et des photons",
    "explication": "Le slide compare deux colonnes.\n"
                   "**Particules de masse m** (électrons, protons, ions, neutrons) : quantité de mouvement $p = mv$, énergie cinétique $E_c = \\tfrac12 mv^2 = p^2/2m$, longueur d'onde associée $\\lambda = h/(mv) = h/\\sqrt{2mE}$, vecteur d'onde $k = 2\\pi/\\lambda$, avec $\\vec p = \\hbar \\vec k$.\n"
                   "**Photons** (masse nulle) : fréquence ν, $\\lambda = c/\\nu$, énergie $E = h\\nu = hc/\\lambda$, nombre d'onde $\\tilde\\nu = 1/\\lambda$ (cm⁻¹), avec $\\tilde\\nu$(cm⁻¹) = 8065 E(eV).\n"
                   "Constantes : c = 2,997929·10¹⁰ cm/s ; h = 4,134·10⁻¹⁵ eV·s ; ℏ = 1,054·10⁻³⁴ J·s.",
    "alertes": ["Le slide écrit $E_{eV} = 12400/\\lambda_{nm}$. Avec λ en **nm**, la bonne valeur est **1240** (car hc = 1240 eV·nm). 12400 est correct si λ est en **Å**. Vérification : un photon de λ = 0,154 nm (Cu Kα) a E = 1240/0,154 = 8050 eV ≈ 8,04 keV ✓ ; avec 12400 on trouverait 80 keV ✗."],
    "definitions": [{"terme": "ℏ (h barre)", "def": "$\\hbar = h/2\\pi$ = 1,054·10⁻³⁴ J·s."}, {"terme": "Nombre d'onde $\\tilde\\nu$", "def": "1/λ, en cm⁻¹ (« Kayser »), utilisé en infrarouge."}],
    "formules": [
        {"tex": "\\lambda = \\frac{h}{mv} = \\frac{h}{\\sqrt{2mE}}", "symboles": ["λ : longueur d'onde (m)", "h = 6,62·10⁻³⁴ J·s", "m : masse (kg)", "v : vitesse (m/s)", "E : énergie cinétique (J)"]},
        {"tex": "E = h\\nu = \\frac{hc}{\\lambda} \\quad\\Rightarrow\\quad E(\\text{eV}) = \\frac{1240}{\\lambda(\\text{nm})} = \\frac{12400}{\\lambda(\\text{Å})}", "symboles": ["E : énergie du photon", "ν : fréquence (Hz)", "c : vitesse de la lumière"]},
    ],
    "exemple": {"enonce": "Quelle est l'énergie d'un photon X de longueur d'onde 1,5405 Å (raie Cu Kα utilisée en DRX) ?",
                "etapes": ["Formule : E(eV) = 12400 / λ(Å).", "E = 12400 / 1,5405 = 8049 eV."],
                "resultat": "E ≈ 8,05 keV (valeur tabulée 8,04 keV).", "source": "ajout IA (λ du cours RX, slide 17)"},
    "pieges": ["Utiliser 12400 avec λ en nm (erreur d'un facteur 10).", "Appliquer $\\lambda = h/\\sqrt{2mE}$ à un photon : un photon n'a pas de masse, on utilise $\\lambda = hc/E$."],
    "td": ["td1-ex2"], "liens": ["La relation E = hc/λ sert en EDX/WDX ([chapitre 5](#/cours/ch05)) et en DRX ([chapitre 8](#/cours/ch08))."],
}

slides["chap2:19"] = {
    "titre": "Électron et longueur d'onde : cas non relativiste et relativiste",
    "explication": "Pour un électron accéléré sous une tension V : $E = eV = \\tfrac12 mv^2$, donc $\\lambda = h/\\sqrt{2mE}$.\n"
                   "**Non relativiste** : $\\lambda(\\text{nm}) = 1{,}23/\\sqrt{V}$ et $v(\\text{cm/s}) = 0{,}593\\cdot10^8\\sqrt{V}$.\n"
                   "**Relativiste** : quand v se rapproche de c, la masse augmente, $m = m_0/\\sqrt{1 - v^2/c^2}$, et $\\lambda(\\text{nm}) = 1{,}23/\\sqrt{V + 10^{-6}V^2}$.\n"
                   "La colonne Δv/v montre l'écart entre les deux calculs : 1 % à 10 keV, 6 % à 50 keV, 12 % à 100 keV, 52 % à 1000 keV. Au-delà d'environ 50 keV (microscopes en transmission), il faut la formule relativiste.",
    "alertes": ["Les cases λ et v du tableau sont **vides** à l'affichage du slide (valeurs probablement révélées en animation). Les valeurs ci-dessous sont **recalculées** (ajout IA). Le texte caché du PDF indique 0,0112 nm pour λ relativiste à 10 keV, alors que le calcul donne **0,0122 nm** : probable coquille."],
    "ajout_ia": "Valeurs recalculées avec Python (constantes CODATA) :\n"
                "10 keV : λ = 0,0123 nm (0,0122 nm relativiste) ; v = 59 300 km/s (58 500 km/s relativiste).\n"
                "50 keV : 0,0055 nm (0,0054 nm) ; 132 600 km/s (123 700 km/s).\n"
                "100 keV : 0,0039 nm (0,0037 nm) ; 187 600 km/s (164 400 km/s).\n"
                "1000 keV : 0,0012 nm (0,0009 nm) ; 593 100 km/s (282 100 km/s) : le calcul classique donne v > c, ce qui est impossible.",
    "definitions": [{"terme": "Masse au repos $m_0$", "def": "9,11·10⁻³¹ kg pour l'électron ($m_0c^2$ = 511 keV)."},
                    {"terme": "Correction relativiste", "def": "facteur $\\left(1 + \\frac{eV}{2m_0c^2}\\right)^{-1/2}$ qui multiplie λ non relativiste."}],
    "formules": [
        {"tex": "\\lambda(\\text{nm}) = \\frac{1{,}23}{\\sqrt{V(\\text{volts})}}", "symboles": ["V : tension d'accélération (V)", "valable si V ≲ 50 kV"]},
        {"tex": "m = \\frac{m_0}{\\sqrt{1 - v^2/c^2}} \\qquad \\lambda(\\text{nm}) = \\frac{1{,}23}{\\sqrt{V + 10^{-6}V^2}}", "symboles": ["$m_0$ : masse au repos (kg)", "v : vitesse (m/s)", "c = 3·10⁸ m/s", "le terme 10⁻⁶V² vient de $eV/(2m_0c^2)$ = V/(1,022·10⁶ V)"]},
    ],
    "exemple": {"enonce": "TD1, exercice 2 : calculer λ pour des électrons de 100 keV, sans puis avec la correction relativiste.",
                "etapes": ["Non relativiste : λ(nm) = 1,23/√100 000 = 1,23/316,2 = 0,00389 nm = 0,0389 Å.",
                           "Facteur relativiste : $(1 + 10^5/1{,}022\\cdot10^6)^{-1/2} = (1{,}0978)^{-1/2}$ = 0,954.",
                           "λ relativiste = 0,0389 × 0,954 = 0,0371 Å ≈ 0,0037 nm.",
                           "Vérification avec la formule du slide : 1,23/√(10⁵ + 10⁻⁶ × 10¹⁰) = 1,23/√110 000 = 0,00371 nm ✓."],
                "resultat": "λ = 0,0388 Å (classique) → 0,0370 Å (relativiste), soit 5 % de moins (calcul Python avec les constantes du TD : 0,0388 et 0,0370 Å).",
                "source": "TD1, exercice 2 (correction proposée par IA, à vérifier)"},
    "pieges": ["Utiliser la formule non relativiste à 100 keV ou plus.", "Mélanger nm et Å : 1,23/√V donne des **nm** ; 12,26/√V donne des **Å**.", "Oublier de mettre V en volts (100 kV = 100 000 V)."],
    "td": ["td1-ex2"],
    "liens": ["Résolution du MEB (10-30 kV) et du MET (100 kV et plus) : [chapitre 4](#/cours/ch04), MEB slides 4-6."],
}

cours = {"chapitre": "ch01", "slides": slides}

# ---------- TD1 ----------
td = {"exercices": [
    {"id": "td1-ex1", "titre": "TD1, exercice 1 : orbitales électroniques et structure du fer", "doc": "td1", "pages": [1], "corrige_prof": False,
     "enonce_texte": "1) Compléter le tableau représentant les orbitales possibles pour les trois premières couches électroniques (colonnes : couche, n, sous-couche, l, $m_l$, nombre d'orbitales, notation des orbitales, nombre d'états ; lignes K, L, M).\n2) Représenter la structure électronique du fer sachant que le noyau est entouré de 26 électrons.",
     "slides_lies": ["[Chap 2, slide 7 : n et l](#/cours/ch01/4)", "[Chap 2, slide 8 : $m_l$ et $m_s$](#/cours/ch01/5)", "[Chap 2, slide 9 : configuration du fer](#/cours/ch01/6)", "[Chap 2, slide 11 : exercice du fer](#/cours/ch01/8)"],
     "questions": [
        {"num": "1", "texte": "Compléter le tableau des orbitales des couches K, L, M.",
         "etapes": ["Pour chaque couche, l va de 0 à n − 1 ; pour chaque l, $m_l$ va de −l à +l (2l + 1 orbitales) ; chaque orbitale contient 2 états (spins ±1/2).",
                    "**K** : n = 1 ; sous-couche 1s ; l = 0 ; $m_l$ = 0 ; **1 orbitale** ; notation 1s ; **2 états**.",
                    "**L** : n = 2 ; sous-couches 2s et 2p ; l = 0 et 1 ; $m_l$ = 0 et −1, 0, +1 ; **1 + 3 = 4 orbitales** ; notation 2s, 2p ; **2 + 6 = 8 états**.",
                    "**M** : n = 3 ; sous-couches 3s, 3p, 3d ; l = 0, 1, 2 ; $m_l$ = 0 ; −1 à +1 ; −2 à +2 ; **1 + 3 + 5 = 9 orbitales** ; notation 3s, 3p, 3d ; **2 + 6 + 10 = 18 états**.",
                    "Vérification : n² orbitales (1, 4, 9) et 2n² états (2, 8, 18) ✓."],
         "resultat": "K : 1 orbitale, 2 états ; L : 4 orbitales, 8 états ; M : 9 orbitales, 18 états."},
        {"num": "2", "texte": "Représenter la structure électronique du fer (26 électrons).",
         "etapes": ["Remplir dans l'ordre 1s, 2s, 2p, 3s, 3p, 4s, 3d : 2 + 2 + 6 + 2 + 6 + 2 = 20 électrons, il en reste 6 pour 3d.",
                    "Configuration : **1s² 2s² 2p⁶ 3s² 3p⁶ 3d⁶ 4s²**, soit par couche K² L⁸ M¹⁴ N².",
                    "Cases quantiques de 3d⁶ (règle de Hund, ajout IA) : [↑↓] [↑] [↑] [↑] [↑], donc 4 électrons célibataires."],
         "resultat": "1s² 2s² 2p⁶ 3s² 3p⁶ 3d⁶ 4s² (K² L⁸ M¹⁴ N²).", "verif": "2 + 8 + 14 + 2 = 26 électrons."},
     ]},
    {"id": "td1-ex2", "titre": "TD1, exercice 2 : dualité onde-corpuscule", "doc": "td1", "pages": [1], "corrige_prof": False,
     "alertes": ["Dans la question 3, l'énoncé écrit $m_r = m / (1-(v/c)^2)$. La formule habituelle (et celle du slide 19 du Chap 2) a une **racine** : $m_r = m/\\sqrt{1-(v/c)^2}$. La correction utilise la formule avec racine. À confirmer avec le professeur."],
     "enonce_texte": "Faisceau d'électrons accélérés par une ddp V, de masse m et de vitesse v.\n1) Relation entre $E_c$ et v.\n2) Établir la formule de de Broglie reliant λ (en Å) à $E_c$ (en eV). Données : e = 1,6·10⁻¹⁹ C ; m = 9,1·10⁻³¹ kg ; h = 6,62·10⁻³⁴ J·s. A.N. : v et λ pour $E_c$ = 10 keV, 100 keV, 1 MeV.\n3) Correction relativiste de la masse : nouvelle relation entre λ et $E_c$ ; identifier le terme de correction ; commentaire.\n4) v et λ pour des ions Ar⁺ de 10 keV (M = 40 g/mol ; $N_A$ = 6,02·10²³ mol⁻¹).",
     "slides_lies": ["[Chap 2, slide 18 : formules des particules](#/cours/ch01/12)", "[Chap 2, slide 19 : électron et longueur d'onde](#/cours/ch01/13)", "[Chap 2, slide 6 : masses](#/cours/ch01/3)"],
     "questions": [
        {"num": "1", "texte": "Relation entre l'énergie cinétique $E_c$ et la vitesse v.",
         "etapes": ["Mécanique classique : $E_c = \\tfrac12 m v^2$.", "L'électron accéléré sous V gagne $E_c = eV$.", "Donc $v = \\sqrt{2E_c/m}$."],
         "resultat": "$E_c = \\tfrac12 mv^2 = eV$, d'où $v = \\sqrt{2E_c/m}$."},
        {"num": "2", "texte": "Formule de de Broglie λ(Å) en fonction de $E_c$(eV), puis application numérique.",
         "etapes": ["$\\lambda = \\dfrac{h}{mv}$ et $mv = \\sqrt{2mE_c}$, donc $\\lambda = \\dfrac{h}{\\sqrt{2mE_c}}$.",
                    "Avec $E_c$ en eV : $E_c$(J) = 1,6·10⁻¹⁹ × $E_c$(eV).",
                    f"$\\lambda(\\text{{Å}}) = \\dfrac{{6{{,}}62\\cdot10^{{-34}}}}{{\\sqrt{{2\\times9{{,}}1\\cdot10^{{-31}}\\times1{{,}}6\\cdot10^{{-19}}}}}}\\times\\dfrac{{10^{{10}}}}{{\\sqrt{{E_c}}}} = \\dfrac{{{coef:.2f}}}{{\\sqrt{{E_c(\\text{{eV}})}}}}$".replace(".", "{,}"),
                    f"10 keV : v = {T[1e4][0]:.3e} m/s ; λ = {T[1e4][1]:.4f} Å.".replace("e+07", "·10⁷").replace(".", ","),
                    f"100 keV : v = {T[1e5][0]:.3e} m/s ; λ = {T[1e5][1]:.4f} Å.".replace("e+08", "·10⁸").replace(".", ","),
                    f"1 MeV : v = {T[1e6][0]:.3e} m/s ; λ = {T[1e6][1]:.4f} Å. **Attention** : v ≈ 1,98 c > c, ce qui est impossible ; le calcul classique n'est plus valable.".replace("e+08", "·10⁸").replace(".", ",")],
         "resultat": "$\\lambda(\\text{Å}) \\approx 12{,}27/\\sqrt{E_c(\\text{eV})}$ ; 0,123 Å, 0,0388 Å, 0,0123 Å.",
         "verif": "calculs refaits avec Python avec les constantes de l'énoncé."},
        {"num": "3", "texte": "Relation relativiste entre λ et $E_c$ ; terme de correction ; commentaire.",
         "etapes": ["En relativité : $E_{tot} = E_c + m_0c^2$ et $E_{tot}^2 = p^2c^2 + m_0^2c^4$.",
                    "D'où $p^2 = 2m_0E_c + E_c^2/c^2 = 2m_0E_c\\left(1 + \\dfrac{E_c}{2m_0c^2}\\right)$.",
                    "$\\lambda = \\dfrac{h}{p} = \\dfrac{h}{\\sqrt{2m_0E_c}}\\cdot\\left(1 + \\dfrac{E_c}{2m_0c^2}\\right)^{-1/2}$.",
                    "**Terme de correction** : $\\left(1 + \\dfrac{E_c}{2m_0c^2}\\right)^{-1/2}$, avec $2m_0c^2$ = 1,022 MeV.",
                    f"Valeurs : 10 keV : facteur {T[1e4][2]:.3f}, λ = {T[1e4][3]:.4f} Å ; 100 keV : facteur {T[1e5][2]:.3f}, λ = {T[1e5][3]:.4f} Å ; 1 MeV : facteur {T[1e6][2]:.3f}, λ = {T[1e6][3]:.4f} Å.".replace(".", ","),
                    f"Vitesses relativistes : {T[1e4][4]:.2e} ; {T[1e5][4]:.2e} ; {T[1e6][4]:.2e} m/s (toujours < c).".replace("e+07", "·10⁷").replace("e+08", "·10⁸").replace(".", ","),
                    "**Commentaire** : la correction est négligeable à 10 keV (0,5 %), notable à 100 keV (5 %) et indispensable à 1 MeV (29 %). Elle compte pour les microscopes en transmission (MET, environ 100 keV et plus)."],
         "resultat": "$\\lambda = \\dfrac{h}{\\sqrt{2m_0E_c(1+E_c/2m_0c^2)}}$ ; équivalent du slide 19 : $\\lambda(\\text{nm}) = 1{,}23/\\sqrt{V + 10^{-6}V^2}$.",
         "verif": "calculs refaits avec Python ; unités : $E_c/(2m_0c^2)$ est sans dimension ✓."},
        {"num": "4", "texte": "Vitesse et longueur d'onde d'ions Ar⁺ de 10 keV.",
         "etapes": [f"Masse d'un ion : m = M/$N_A$ = 0,040 / 6,02·10²³ = {mAr:.3e} kg.".replace("e-26", "·10⁻²⁶").replace(".", ","),
                    f"v = √(2E/m) = √(2 × 1,6·10⁻¹⁵ / 6,64·10⁻²⁶) = {vAr:.2e} m/s.".replace("e+05", "·10⁵").replace(".", ","),
                    f"λ = h/(mv) = 6,62·10⁻³⁴ / (6,64·10⁻²⁶ × 2,2·10⁵) = {lAr:.2e} Å.".replace("e-04", "·10⁻⁴").replace(".", ","),
                    "Commentaire : l'ion est environ 73 000 fois plus lourd que l'électron. À même énergie, il est 270 fois plus lent (√73 000 ≈ 270) et sa longueur d'onde est 270 fois plus petite. Aucune correction relativiste (v/c ≈ 7·10⁻⁴)."],
         "resultat": "v ≈ 2,2·10⁵ m/s ; λ ≈ 4,5·10⁻⁴ Å.", "verif": "calcul Python ; unités : E en J (10 keV = 1,6·10⁻¹⁵ J), m en kg."},
     ]},
]}

# ---------- fiche ----------
fiche = {
    "essentiel": [
        "Atome = noyau (Z protons + A − Z neutrons, environ 10 fm) + Z électrons (environ 1 Å).",
        "Électrons rangés en couches K (n = 1), L (2), M (3)… ; au plus **2n²** électrons par couche.",
        "4 nombres quantiques : n ; l (0 à n − 1 : s, p, d, f) ; $m_l$ (−l à +l) ; $m_s$ (±1/2). Avec le spin-orbite, les niveaux se notent K, L1, L2, L3, M1…M5.",
        "Toute particule de quantité de mouvement p a une onde associée : $\\lambda = h/p = h/\\sqrt{2mE}$ (de Broglie).",
        "Électron accéléré sous V : $\\lambda(\\text{nm}) \\approx 1{,}23/\\sqrt V$ ; au-delà d'environ 50 kV, il faut la correction relativiste.",
    ],
    "definitions": [
        {"terme": "Z, A", "def": "nombre de protons ; nombre de nucléons."},
        {"terme": "n, l, $m_l$, $m_s$", "def": "nombres quantiques principal, secondaire, magnétique, de spin."},
        {"terme": "K, L1, L2, L3, M1…M5", "def": "1s ; 2s ; 2p1/2 ; 2p3/2 ; 3s ; 3p1/2 ; 3p3/2 ; 3d3/2 ; 3d5/2."},
        {"terme": "Énergie de liaison W", "def": "énergie pour arracher un électron d'un niveau (table du Chap 2, slides 12-13)."},
        {"terme": "Configuration du fer", "def": "1s² 2s² 2p⁶ 3s² 3p⁶ 3d⁶ 4s²."},
    ],
    "formules": [
        {"tex": "N_{max} = 2n^2 \\qquad j = l \\pm \\tfrac12 \\qquad N_{max}(j) = 2j+1", "symboles": ["n : couche ; l : sous-couche ; j : moment cinétique total"]},
        {"tex": "\\lambda = \\frac{h}{mv} = \\frac{h}{\\sqrt{2mE}} \\qquad E = eV = \\tfrac12 mv^2", "symboles": ["λ (m) ; h = 6,62·10⁻³⁴ J·s ; m (kg) ; v (m/s) ; E (J) ; V (V)"]},
        {"tex": "\\lambda(\\text{nm}) = \\frac{1{,}23}{\\sqrt V} \\quad;\\quad \\lambda(\\text{Å}) = \\frac{12{,}27}{\\sqrt{E(\\text{eV})}}", "symboles": ["électron non relativiste"]},
        {"tex": "\\lambda = \\frac{h}{\\sqrt{2m_0E\\,(1+E/2m_0c^2)}} \\quad;\\quad \\lambda(\\text{nm}) = \\frac{1{,}23}{\\sqrt{V+10^{-6}V^2}}", "symboles": ["$m_0c^2$ = 511 keV ; correction relativiste"]},
        {"tex": "E(\\text{eV}) = \\frac{12400}{\\lambda(\\text{Å})} = \\frac{1240}{\\lambda(\\text{nm})}", "symboles": ["photon uniquement"]},
    ],
    "methode": [
        "Identifier la particule (électron, ion ou photon) et l'énergie (régime relativiste ou non : v/c > 0,1, soit E ≳ 50 keV pour un électron).",
        "Écrire E = eV, puis $v = \\sqrt{2E/m}$, puis $\\lambda = h/(mv)$.",
        "Faire l'application numérique en unités SI, puis convertir (Å ou nm).",
        "Si E ≳ 50 keV : multiplier λ par $(1 + E/2m_0c^2)^{-1/2}$ et commenter.",
        "Pour une configuration : remplir 1s, 2s, 2p, 3s, 3p, 4s, 3d… et vérifier la somme = Z.",
    ],
    "pieges": [
        "Oublier de convertir l'énergie en joules (1 eV = 1,6·10⁻¹⁹ J).",
        "Confondre nm et Å (facteur 10) ; utiliser 12400/λ(nm) au lieu de 1240/λ(nm).",
        "Appliquer la formule classique à 1 MeV (on trouve v > c).",
        "Écrire le fer en 3d⁸ (oubli de 4s²).",
        "Confondre nombre d'orbitales (n²) et nombre d'états (2n²).",
    ],
    "a_apprendre": [
        "Le tableau K, L, M du TD1 (orbitales et états).",
        "La configuration du fer.",
        "La correspondance des niveaux K = 1s, L1 = 2s, L2,3 = 2p, M1…M5.",
        "λ = h/(mv) ; λ(nm) = 1,23/√V ; ordres de grandeur : 10 keV → 0,012 nm ; 100 keV → 0,0037 nm.",
        "Le terme relativiste et quand l'utiliser.",
        "Les constantes h, e, $m_e$, $m_ec^2$ = 511 keV.",
    ],
    "sources": "Chap 2, slides 4-13 et 17-19 ; MEB, slides 4-5 ; TD1.",
}

# ---------- entraînement ----------
quiz = [
    {"q": "Combien d'électrons au maximum dans la couche M (n = 3) ?", "choix": ["8", "9", "18", "32"], "bonne": 2, "explication": "2n² = 2 × 9 = 18 (Chap 2, slide 9). 9 est le nombre d'orbitales."},
    {"q": "Pour l = 2, quelles sont les valeurs de $m_l$ ?", "choix": ["0, 1, 2", "−2, −1, 0, +1, +2", "−1/2, +1/2", "1, 2, 3"], "bonne": 1, "explication": "$m_l$ va de −l à +l : 2l + 1 = 5 valeurs (slide 8)."},
    {"q": "Configuration électronique du fer (Z = 26) :", "choix": ["1s² 2s² 2p⁶ 3s² 3p⁶ 3d⁸", "1s² 2s² 2p⁶ 3s² 3p⁶ 3d⁶ 4s²", "1s² 2s² 2p⁶ 3s² 3p⁶ 4s² 4p⁶", "1s² 2s² 2p⁸ 3s² 3p⁶ 3d⁶"], "bonne": 1, "explication": "Slide 9 : 1s² 2s² 2p⁶ 3s² 3p⁶ 3d⁶ 4s² (2 + 8 + 14 + 2 = 26)."},
    {"q": "Le niveau L3 correspond à :", "choix": ["2s1/2", "2p1/2", "2p3/2", "3p3/2"], "bonne": 2, "explication": "L1 = 2s, L2 = 2p1/2, L3 = 2p3/2 (slide 10)."},
    {"q": "Longueur d'onde d'un électron accéléré sous 10 kV (non relativiste) :", "choix": ["0,123 nm", "0,0123 nm", "1,23 nm", "0,00123 nm"], "bonne": 1, "explication": "λ(nm) = 1,23/√10 000 = 1,23/100 = 0,0123 nm (slide 19)."},
    {"q": "Quand doit-on utiliser la correction relativiste pour un électron ?", "choix": ["Toujours", "Jamais en microscopie", "Au-delà d'environ 50 keV (écart > quelques %)", "Seulement pour les ions"], "bonne": 2, "explication": "Écart Δv/v : 1 % à 10 keV, 6 % à 50 keV, 12 % à 100 keV (slide 19)."},
    {"q": "Le terme de correction relativiste de λ vaut :", "choix": ["$(1 + E/2m_0c^2)^{-1/2}$", "$(1 - v/c)$", "$1 + E/m_0c^2$", "$\\sqrt{1 + v^2/c^2}$"], "bonne": 0, "explication": "λ = h/√(2m₀E) × (1 + E/2m₀c²)^(−1/2) (TD1, question 3)."},
    {"q": "Énergie d'un photon de longueur d'onde 1 nm :", "choix": ["12 400 eV", "1240 eV", "124 eV", "12,4 eV"], "bonne": 1, "explication": "E(eV) = 1240/λ(nm) = 1240 eV. Attention, le slide 18 écrit 12400/λ(nm), ce qui est valable pour λ en Å."},
    {"q": "Taille d'un noyau comparée à celle d'un atome :", "choix": ["environ 10 fois plus petit", "environ 100 fois plus petit", "environ 10 000 fois plus petit", "même taille"], "bonne": 2, "explication": "Noyau environ 10 fm = 10⁻¹⁴ m, atome environ 10⁻¹⁰ m : facteur 10⁴ (slide 6)."},
    {"q": "À même énergie (10 keV), comparé à un électron, un ion Ar⁺ a une longueur d'onde :", "choix": ["plus grande", "identique", "environ 270 fois plus petite", "environ 73 000 fois plus petite"], "bonne": 2, "explication": "λ = h/√(2mE) varie en 1/√m : √(73 000) ≈ 270 (TD1, question 4)."},
]
cartes = [
    {"recto": "Nombre maximal d'électrons dans la couche n ?", "verso": "$2n^2$ (K : 2 ; L : 8 ; M : 18)."},
    {"recto": "Valeurs possibles de l pour n donné ?", "verso": "0 à n − 1 (s, p, d, f)."},
    {"recto": "Configuration du fer (Z = 26) ?", "verso": "1s² 2s² 2p⁶ 3s² 3p⁶ 3d⁶ 4s²."},
    {"recto": "Que désignent L1, L2, L3 ?", "verso": "2s1/2, 2p1/2, 2p3/2."},
    {"recto": "Relation de de Broglie ?", "verso": "$\\lambda = h/(mv) = h/\\sqrt{2mE}$."},
    {"recto": "λ d'un électron sous V volts (non relativiste) ?", "verso": "$\\lambda(\\text{nm}) = 1{,}23/\\sqrt V$."},
    {"recto": "λ relativiste (formule du slide 19) ?", "verso": "$\\lambda(\\text{nm}) = 1{,}23/\\sqrt{V + 10^{-6}V^2}$."},
    {"recto": "Énergie de masse de l'électron ?", "verso": "$m_ec^2$ = 511 keV."},
    {"recto": "Énergie d'un photon en fonction de λ ?", "verso": "E(eV) = 12400/λ(Å) = 1240/λ(nm)."},
    {"recto": "Raie Kα1 du fer à partir de la table du cours ?", "verso": "$W_K - W_{L3}$ = 7114 − 710 = 6404 eV ≈ 6,40 keV."},
]

def dump(path, obj):
    json.dump(obj, open(os.path.join(D, path), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

dump("chapitres/ch01.json", cours)
dump("td/ch01.json", td)
dump("fiches/ch01.json", fiche)
dump("entrainement/ch01.json", {"quiz": quiz, "cartes": cartes})
print("ch01 OK :", len(slides), "slides,", sum(len(x["questions"]) for x in td["exercices"]), "questions de TD,", len(quiz), "questions de quiz,", len(cartes), "cartes")

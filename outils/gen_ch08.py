import math
from common import S, EX, Q, write, keys

# ---- calculs de contrôle ----
lam = 1.5405
pics = [(38.47, 100, (1, 1, 1)), (44.74, 47, (2, 0, 0)), (82.43, 7, (2, 2, 2))]
res = []
for tt, I, hkl in pics:
    d = lam / (2 * math.sin(math.radians(tt / 2)))
    a = d * math.sqrt(sum(x * x for x in hkl))
    res.append((round(d, 3), round(a, 3)))
assert res == [(2.338, 4.05), (2.024, 4.048), (1.169, 4.05)], res
amoy = sum(r[1] for r in res) / 3
assert abs(amoy - 4.049) < 0.001
# rapport d1/d2 = √(4/3) pour CFC (111)/(200)
assert abs(2.338 / 2.024 - math.sqrt(4 / 3)) < 0.002
# (220) et (311) attendus pour Al, a = 4,0494 Å
a0 = 4.0494
tt = lambda h, k, l: 2 * math.degrees(math.asin(lam / (2 * a0 / math.sqrt(h * h + k * k + l * l))))
assert abs(tt(2, 2, 0) - 65.1) < 0.1 and abs(tt(3, 1, 1) - 78.2) < 0.1
# Miller : A(1/2,0,0) B(0,1,0) C(0,0,3/4) -> (6 3 4)
inv = [1 / 0.5, 1 / 1, 1 / 0.75]
assert [round(3 * x) for x in inv] == [6, 3, 4]
# Si (JCPDS 27-1402) : d111 = a/√3
assert abs(5.43088 / math.sqrt(3) - 3.1355) < 0.0001
# Scherrer : β = 0,20° à 2θ = 38,47°, λ = 1,5406
beta = math.radians(0.20); th = math.radians(38.47 / 2)
L = 0.9 * 1.5406 / (beta * math.cos(th))
assert abs(L - 420.6) < 1, L
# correction instrumentale : βexp = 0,25°, βinst = 0,10°
bG = math.sqrt(0.25**2 - 0.10**2); bL = 0.25 - 0.10
assert abs(bG - 0.229) < 0.001 and abs(bL - 0.15) < 1e-9
# Williamson-Hall : données construites avec L = 30 nm, ε = 0,002
K, lamb, Lc, eps = 0.9, 0.15406, 30.0, 0.002     # nm
pts = []
for t2 in (38.47, 44.74, 65.1, 78.2):
    t = math.radians(t2 / 2)
    bt = 4 * eps * math.tan(t) + K * lamb / (Lc * math.cos(t))
    pts.append((math.sin(t), bt * math.cos(t)))
n = len(pts); sx = sum(p[0] for p in pts); sy = sum(p[1] for p in pts)
sxx = sum(p[0] ** 2 for p in pts); sxy = sum(p[0] * p[1] for p in pts)
B = (n * sxy - sx * sy) / (n * sxx - sx * sx); A = (sy - B * sx) / n
assert abs(B / 4 - eps) < 1e-9 and abs(K * lamb / A - Lc) < 1e-6
# Bragg : Cu Kα, d = 2 Å -> 2θ
assert abs(2 * math.degrees(math.asin(1.5405 / 4)) - 45.3) < 0.1

LK = lambda n: f"#/cours/ch08/{n}"
slides = {}
slides["rx:1"] = S("Page de titre : Diffraction de rayons X", "Cours de **diffraction des rayons X (DRX)**, M. Chérif. La DRX sert à déterminer la **structure cristalline** d'un matériau : quelles phases, quelle maille, quelle taille de cristallites.",
    definitions=[("DRX / XRD", "Diffraction des Rayons X / X-Ray Diffraction.")], liens=["Diffraction et loi de Bragg : [chapitre 3, slides 33-34](#/cours/ch03/20)."])
slides["rx:2"] = S("But du cours",
    "Se familiariser avec quelques techniques de caractérisation :\n- rappels sur les **matériaux** (familles, propriétés…) ;\n- rappels de **cristallographie** ;\n- techniques expérimentales : **diffraction de rayons X** ; **MEB + EDX** ; **microscopie électronique en transmission**.",
    alertes=["La microscopie électronique en transmission (MET) est annoncée mais n'est détaillée dans aucun support du dossier (elle est seulement évoquée dans les cours MEB et Chap 2)."],
    liens=["MEB : [chapitre 4](#/cours/ch04) ; EDX : [chapitre 5](#/cours/ch05)."])
slides["rx:3"] = S("Introduction à la science des matériaux", "Slide de transition : rappels sur les matériaux.", liens=[LK(4)])
slides["rx:3"]["liens"] = [f"[Slide 4]({LK(4)})."]
slides["rx:4"] = S("Qu'est-ce qu'un matériau ?",
    "Un **matériau** est une **substance d'origine naturelle ou artificielle**, destinée à être **mise en forme** pour construire des objets (machines, bâtiments…). On les distingue par leurs propriétés :\n- **physiques** : conductivité électrique ou thermique… ;\n- **mécaniques** : dureté, résistance à la rupture, élasticité… ;\n- **chimiques** : résistance à l'oxydation, à la corrosion…",
    pieges=["Confondre matière (ce dont c'est fait) et matériau (matière choisie pour un usage)."], liens=[f"[Slide 5]({LK(5)})."])
slides["rx:5"] = S("Les familles de matériaux",
    "On classe les matériaux en **familles** :\n- **métalliques** : métaux (Fe, Cu, Al, Pb, Zn…) et **alliages** (acier, bronze, laiton…) ;\n- **minéraux ou inorganiques** : roches, **céramiques**, verre ;\n- **organiques ou polymères** : plastiques (PVC, polyester, acrylique…), bois, résines ;\n- **composites** : fibre de verre, fibre de carbone, contreplaqué…",
    exemple=EX("Classer : laiton, alumine, PVC, polymère renforcé de fibres de carbone.", ["Laiton (Cu-Zn) : métallique (alliage).", "Alumine (Al₂O₃) : minéral (céramique).", "PVC : organique (polymère).", "Fibres de carbone + polymère : composite."], "Métal ; céramique ; polymère ; composite.", "ajout IA"),
    liens=["Composite fibre de carbone analysé par XPS : [chapitre 7, slide 19](#/cours/ch07/19)."])
slides["rx:6"] = S("Structure d'un matériau : réseau, motif, maille",
    "La **structure** d'un matériau est la façon dont ses constituants (atomes, molécules…) sont **arrangés dans l'espace**. On la décrit par :\n- un **réseau cristallin** : un ensemble de **nœuds** répétés périodiquement ;\n- un **motif** (un ou plusieurs atomes) placé sur chaque nœud ;\n- la **maille élémentaire** : le plus petit volume qui, répété, reconstruit tout le cristal.\n"
    "Structure cristalline = réseau + motif.",
    definitions=[("Réseau", "ensemble périodique de points (nœuds)."), ("Motif", "groupe d'atomes associé à chaque nœud."), ("Maille", "parallélépipède de base (a, b, c, α, β, γ).")],
    pieges=["Confondre réseau (abstrait, des points) et structure (réseau + atomes)."], liens=[f"[Slide 7]({LK(7)})."])
slides["rx:7"] = S("Types de mailles, 7 systèmes cristallins et 14 réseaux de Bravais",
    "Quatre types de mailles : **primitive (P)**, **centrée (I)**, **faces centrées (F)**, **base centrée (C)**.\n"
    "**7 systèmes cristallins** : cubique (a = b = c, angles 90°), quadratique (a = b ≠ c), orthorhombique (a ≠ b ≠ c, 90°), hexagonal (a = b ≠ c, γ = 120°), trigonal, monoclinique, triclinique.\n"
    "En les combinant, on obtient les **14 réseaux de Bravais** (cubique P, I, F ; quadratique P, I ; orthorhombique P, I, F, C ; hexagonal P ; trigonal P ; monoclinique P, C ; triclinique P).",
    exemple=EX("Combien d'atomes contient une maille cubique à faces centrées (CFC) ?", ["8 sommets × 1/8 = 1.", "6 faces × 1/2 = 3.", "Total : 4."], "4 atomes (c'est le « nombre d'atomes par maille : 4 » de la fiche de l'aluminium).", "ajout IA (lien slide 16)"),
    pieges=["Confondre « centrée (I) » (un nœud au centre du cube) et « faces centrées (F) »."], liens=["Fer cubique centré : [chapitre 1, slide 4](#/cours/ch01/1)."])
slides["rx:8"] = S("Indices de Miller (hkl)",
    "Pour nommer un **plan cristallin** :\n1. on relève ses **intersections u, v, w** avec les axes x, y, z ;\n2. on les exprime en **fractions des paramètres de maille** (u/a, v/b, w/c) ;\n3. on prend les **inverses** : h = 1/(u/a), k = 1/(v/b), l = 1/(w/c) ;\n4. on les rend **entiers** (plus petits entiers proportionnels).\n"
    "Donc **h, k et l sont proportionnels aux inverses des longueurs interceptées** sur chaque axe par le plan. Exemples : plan (111) ; plans (100), (010), (001) faces du cube.",
    definitions=[("(hkl)", "indices de Miller d'une famille de plans parallèles."), ("Plan parallèle à un axe", "intersection à l'infini, donc indice 0.")],
    pieges=["Oublier de prendre les inverses.", "Laisser des fractions : il faut des entiers."], td=["rx-ex1"], liens=[f"Exercice : [slide 9]({LK(9)})."])
slides["rx:9"] = S("Exercice : indices de Miller d'un plan",
    "Question : dans une maille cubique, quels sont les indices de Miller du plan qui passe par **A(1/2, 0, 0)**, **B(0, 1, 0)** et **C(0, 0, 3/4)** ?\nRéponse du cours : OA = a/2, OB = b, OC = 3c/4, donc h ∝ 2, k ∝ 1, l ∝ 4/3 ; avec des entiers : **(h k l) = (6 3 4)**.",
    exemple=EX("Refaire le calcul.", ["Intersections en fractions de maille : 1/2 ; 1 ; 3/4.", "Inverses : 2 ; 1 ; 4/3.", "Multiplier par 3 pour avoir des entiers : 6 ; 3 ; 4."], "(6 3 4).", "Cours RX slide 9 (vérifié avec Python)"),
    pieges=["Multiplier par 4 au lieu de 3 (on cherche le plus petit multiple commun des dénominateurs)."], td=["rx-ex1"], liens=[f"[Slide 8]({LK(8)})."])
slides["rx:10"] = S("Distance interréticulaire $d_{hkl}$ selon le système",
    "La **distance entre deux plans (hkl) voisins** dépend du système cristallin :\n- **cubique** : $d_{hkl} = \\dfrac{a}{\\sqrt{h^2+k^2+l^2}}$ ;\n- **quadratique** : $\\dfrac{1}{d^2} = \\dfrac{h^2+k^2}{a^2} + \\dfrac{l^2}{c^2}$ ;\n"
    "- **orthorhombique** : $\\dfrac{1}{d^2} = \\dfrac{h^2}{a^2} + \\dfrac{k^2}{b^2} + \\dfrac{l^2}{c^2}$ ;\n- **hexagonal** : $\\dfrac{1}{d^2} = \\dfrac{4}{3a^2}(h^2+k^2+hk) + \\dfrac{l^2}{c^2}$ ;\n- **monoclinique** : formule plus longue (avec β).",
    formules=[("d_{hkl} = \\frac{a}{\\sqrt{h^2+k^2+l^2}}", ["$d_{hkl}$ : distance interréticulaire (Å)", "a : paramètre de maille cubique (Å)", "h, k, l : indices de Miller"])],
    exemple=EX("Aluminium (CFC, a = 4,0494 Å) : calculer $d_{111}$ et $d_{200}$.", ["$d_{111}$ = 4,0494/√3 = 2,338 Å.", "$d_{200}$ = 4,0494/√4 = 2,025 Å."], "2,338 Å et 2,025 Å (valeurs de la fiche du slide 16).", "ajout IA (vérifié avec Python)"),
    pieges=["Oublier la racine carrée.", "Utiliser la formule cubique pour un système hexagonal."], td=["rx-ex2"], liens=[f"[Slide 16 : fiche Al]({LK(16)})."])
slides["rx:11"] = S("En résumé : plans réticulaires et DRX",
    "- Un cristal contient une **infinité de plans** où les atomes (ou les nœuds) sont arrangés périodiquement.\n- Ces plans sont les **plans réticulaires**, repérés par leurs **indices de Miller (hkl)**.\n"
    "- La **distance interréticulaire $d_{hkl}$** est la plus courte distance entre 2 plans de la famille.\n- **L'ensemble des $d_{hkl}$ d'un cristal est directement mesurable par DRX** grâce à la **loi de Bragg**.",
    liens=[f"[Slide 12 : loi de Bragg]({LK(12)})."])
slides["rx:12"] = S("Loi de Bragg",
    "Deux ondes (1 et 2) sont réfléchies par deux plans voisins. La différence de chemin vaut $\\delta = AB + BC = 2AB$, et $AB = d_{hkl}\\sin\\theta$, donc $\\delta = 2d_{hkl}\\sin\\theta$.\n"
    "**Interférences constructives** (qui donnent un **pic** sur le détecteur) si δ = nλ. D'où la **loi de Bragg** : $n\\lambda = 2d_{hkl}\\sin\\theta$.",
    formules=[("n\\lambda = 2\\,d_{hkl}\\sin\\theta", ["n : ordre (entier)", "λ : longueur d'onde (Å) ; Cu Kα = 1,5405 Å", "$d_{hkl}$ : distance interréticulaire (Å)", "θ : angle entre le faisceau et les plans"])],
    exemple=EX("Pour Cu Kα (λ = 1,5405 Å), à quel angle 2θ diffracte une famille de plans de d = 2,00 Å ?", ["sin θ = λ/(2d) = 1,5405/4,00 = 0,3851.", "θ = 22,65°.", "2θ = 45,3°."], "2θ ≈ 45,3°.", "ajout IA (vérifié avec Python)"),
    pieges=["Confondre θ et 2θ.", "Oublier que plus d est petit, plus θ est grand."], td=["rx-ex2"], liens=["Même loi dans le WDX : [chapitre 5, slide 19](#/cours/ch05/19)."])
slides["rx:13"] = S("Principe du diffractomètre et informations obtenues",
    "Le **tube à RX** et le **détecteur** tournent autour de l'échantillon : à l'angle θ d'incidence correspond la détection à **2θ**. On obtient un **diffractogramme** : intensité (coups/s) en fonction de 2θ.\n"
    "- **Informations structurales** : la **position des pics** (→ $d_{hkl}$, maille) et leur **intensité** (→ phases, positions des atomes).\n- **Propriétés microstructurales** (taille des cristallites, microdéformations) : par **analyse du profil des raies** (forme, largeur).",
    exemple=EX("Quelle caractéristique d'un pic donne : a) le paramètre de maille ? b) la taille des cristallites ?", ["a) La **position** (2θ → d → a).", "b) La **largeur** du pic (Scherrer)."], "a) position ; b) largeur (profil).", "ajout IA"),
    pieges=["Croire que l'intensité seule identifie une phase : il faut l'ensemble positions + intensités."], liens=[f"Identification : [slide 14]({LK(14)}) ; profil : [slide 21]({LK(21)})."])
slides["rx:14"] = S("Identification des phases",
    "1. **Calculer les $d_{hkl}$** à partir des θ mesurés (loi de Bragg).\n2. **Comparer** ces $d_{hkl}$ et les **intensités relatives** des pics avec celles de substances connues : **fichiers JCPDS** (*Joint Committee on Powder Diffraction Standards*, devenus fichiers ICDD/PDF).",
    definitions=[("Fiche JCPDS (ou ASTM)", "fiche de référence d'une phase : liste des $d_{hkl}$, intensités relatives et indices (hkl).")],
    exemple=EX("Un pic à d = 3,136 Å (100 %) et un à 1,920 Å (55 %). Quelle phase (fiche du slide 15) ?", ["Fiche du silicium : 3,1355 Å (100, (111)) ; 1,9201 Å (55, (220)).", "Positions et intensités concordent."], "Silicium.", "ajout IA (fiche du slide 15)"),
    pieges=["Comparer les 2θ obtenus avec une autre longueur d'onde : il faut comparer les **d** (indépendants de λ)."], td=["rx-ex2"], liens=[f"[Slide 15]({LK(15)})."])
slides["rx:15"] = S("Exemple de fiche JCPDS : le silicium (27-1402)",
    "Fiche du **silicium** : radiation λ = 1,540598 Å (Cu Kα1) ; qualité haute ; **réseau cubique à faces centrées**, groupe d'espace **Fd3m** (227) ; **a = 5,43088 Å** ; Z = 8 ; masse molaire 28,09 ; densité 2,329.\n"
    "Liste des raies : d = 3,1355 Å (I = 100, (111)) ; 1,9201 (55, (220)) ; 1,6375 (30, (311)) ; 1,3577 (6, (400)) ; 1,2459 (11, (331)) ; 1,1086 (12, (422)) ; 1,0452 (6, (511))…\n"
    "La fiche sert à : **identifier le matériau** ($d_{hkl}$ et intensités attendus à la longueur d'onde de référence) et **identifier la maille**.",
    exemple=EX("Vérifier $d_{111}$ du silicium avec a = 5,43088 Å.", ["$d_{111} = a/\\sqrt{3}$ = 5,43088/1,7321 = 3,1355 Å."], "3,1355 Å ✓ (valeur de la fiche).", "ajout IA (vérifié avec Python)"),
    pieges=["Chercher le pic (200) du silicium : il est éteint (structure diamant), il n'est pas dans la fiche."], liens=[f"[Slide 14]({LK(14)})."])
slides["rx:16"] = S("Fiche ASTM n° 4-0787 : l'aluminium",
    "Fiche de l'**aluminium** : Cu Kα (λ = 1,5405 Å) ; **cubique F** ; **a = 4,0494 Å** ; 4 atomes par maille ; couleur argentée.\n"
    "Raies ($d_{hkl}$, I/I₀, hkl) : 2,338 (100, 111) ; 2,024 (47, 200) ; 1,431 (22, 220) ; 1,221 (24, 311) ; 1,169 (7, 222) ; 1,0124 (2, 400) ; 0,9289 (8, 331) ; 0,9055 (8, 420) ; 0,8266 (8, 422).",
    exemple=EX("Pourquoi n'y a-t-il pas de raie (100) ou (110) pour l'aluminium CFC ?", ["Dans un réseau CFC, seules les raies avec h, k, l **tous pairs ou tous impairs** apparaissent (règle d'extinction, ajout IA).", "(100) et (110) mélangent pairs et impairs : éteintes.", "(111), (200), (220), (311), (222) : permises."], "Extinctions du réseau CFC.", "ajout IA"),
    pieges=["Oublier les extinctions en indexant."], td=["rx-ex2"], liens=[f"Exercice : [slide 17]({LK(17)})."])
slides["rx:17"] = S("Exercice : indexer le diffractogramme de l'aluminium",
    "Diffractogramme de l'**Al** avec Cu Kα (λ = 1,5405 Å) : trois pics (2θ, intensité) : **(38,47°, 100)**, **(44,74°, 47)**, **(82,43°, 7)**. Question : **indexer les raies**.",
    exemple=EX("Indexer les trois pics.", ["Bragg : d = λ/(2 sin θ).", "38,47° → d = 2,338 Å ; 44,74° → 2,024 Å ; 82,43° → 1,169 Å.", "Comparaison avec la fiche (slide 16) : 2,338 → **(111)** ; 2,024 → **(200)** ; 1,169 → **(222)**.",
        "Les intensités 100 / 47 / 7 sont celles de la fiche.", "Les pics (220) (≈ 65,1°) et (311) (≈ 78,2°) n'apparaissent pas : orientation préférentielle (**texture**) de l'échantillon (hypothèse, ajout IA)."],
        "(111), (200), (222).", "Cours RX slide 17 (correction proposée par IA, à vérifier ; calculs Python)"),
    pieges=["Calculer d avec 2θ au lieu de θ."], td=["rx-ex2"], liens=[f"Paramètre de maille : [slide 18]({LK(18)})."])
slides["rx:18"] = S("Détermination du paramètre de maille",
    "Démarche : **diffractogramme** → liste des **2θ** → (Bragg) **liste des $d_{hkl}$** → **liste des (hkl)** → (formule) **paramètre de maille a**.\n"
    "Application : **Al est cubique à faces centrées** : $d_{hkl} = ?$ ⇒ $a = ?$",
    formules=[("a = d_{hkl}\\sqrt{h^2+k^2+l^2}", ["a : paramètre de maille (Å)", "$d_{hkl}$ : mesuré par Bragg (Å)"])],
    exemple=EX("Calculer a pour l'aluminium à partir des trois pics du slide 17.", ["(111) : a = 2,338 × √3 = 4,050 Å.", "(200) : a = 2,024 × √4 = 4,048 Å.", "(222) : a = 1,169 × √12 = 4,050 Å.", "Moyenne : 4,049 Å."], "a ≈ 4,049 Å (fiche : 4,0494 Å).", "Cours RX slide 18 (correction proposée par IA, à vérifier ; calculs Python)"),
    pieges=["Prendre $\\sqrt{h+k+l}$ au lieu de $\\sqrt{h^2+k^2+l^2}$."], td=["rx-ex2"], liens=[f"[Slide 10]({LK(10)})."])
slides["rx:19"] = S("État ordonné et désordonné : cristallin, semi-cristallin, amorphe",
    "- **État parfaitement ordonné** (phase **cristalline**) : **raies de Bragg très fines**.\n- **État désordonné** (phase **amorphe**) : **une large bosse** sans pic fin.\n- **Semi-cristallin** (ex. polymères : zones cristallines et amorphes) : des pics fins **sur** une bosse.",
    exemple=EX("Un diffractogramme de verre de silice montre une bosse large vers 2θ ≈ 22°. Conclusion ?", ["Pas de pic fin : pas d'ordre à longue distance.", "La bosse traduit seulement l'ordre local (distances moyennes entre atomes)."], "Matériau amorphe.", "ajout IA"),
    pieges=["Prendre une bosse amorphe pour un pic très large d'un cristal nanométrique (les deux peuvent se ressembler)."], liens=["Diffraction et périodicité : [chapitre 3, slide 33](#/cours/ch03/20)."])
slides["rx:20"] = S("Défauts et élargissement des raies",
    "- Un **alliage AB parfaitement ordonné** donne des **raies de structure** fines (et des raies supplémentaires dues à l'ordre).\n- Si le cristal contient des **défauts** (**lacunes**, atomes **interstitiels**, distorsions), le réseau est moins parfait : **les raies de Bragg s'élargissent** (et leur pied s'étale).",
    definitions=[("Lacune", "site du réseau inoccupé."), ("Interstitiel", "atome placé entre les sites normaux du réseau.")],
    pieges=["Attribuer tout élargissement à la taille des cristallites : les défauts et microdéformations élargissent aussi."], liens=[f"[Slide 24]({LK(24)})."])
slides["rx:21"] = S("Taille des cristallites : relation de Scherrer",
    "Un matériau polycristallin est fait de **cristallites** (domaines cristallins cohérents) séparés par des **joints de grains**. Plus les cristallites sont **petites**, plus les **pics sont larges**.\n"
    "**Relation de Scherrer** : $L = \\dfrac{K\\lambda}{\\beta\\cos\\theta}$, avec **K ≈ 0,9** (constante de Scherrer), **β** la **largeur à mi-hauteur en radians** (FWHM), **λ** la longueur d'onde (Å), **θ** la position du pic.",
    formules=[("L = \\frac{K\\,\\lambda}{\\beta\\,\\cos\\theta}", ["L : taille des cristallites (même unité que λ)", "K ≈ 0,9", "β : largeur à mi-hauteur (rad)", "θ : demi-angle du pic"])],
    exemple=EX("Pic à 2θ = 38,47° (λ = 1,5406 Å), largeur corrigée β = 0,20°. Taille des cristallites ?", ["β en radians : 0,20 × π/180 = 3,49·10⁻³ rad.", "θ = 19,235° ; cos θ = 0,944.", "L = 0,9 × 1,5406 / (3,49·10⁻³ × 0,944) = 421 Å."], "L ≈ 42 nm.", "ajout IA (vérifié avec Python)"),
    pieges=["Oublier de convertir β en radians (erreur d'un facteur 57).", "Utiliser 2θ au lieu de θ dans cos θ.", "Oublier de retirer la largeur instrumentale."], liens=[f"Correction : [slide 23]({LK(23)})."])
slides["rx:22"] = S("Profil des raies : convolution",
    "Le **profil observé** d'une raie, **h(x)**, est le **produit de convolution** d'une **fonction instrumentale g(x)** (effet de l'appareil) et du **profil vrai f(x)** lié à la microstructure de l'échantillon : $h(x) = f(x) \\otimes g(x)$.",
    formules=[("h(x) = f(x) \\otimes g(x)", ["h : raie observée", "f : profil vrai (échantillon)", "g : profil instrumental", "⊗ : produit de convolution"])],
    ajout_ia="La convolution « étale » un profil par un autre : même un cristal parfait donne un pic de largeur non nulle, à cause de l'appareil (fentes, divergence du faisceau, λ non parfaitement monochromatique).",
    pieges=["Attribuer toute la largeur mesurée à l'échantillon."], liens=[f"[Slide 23]({LK(23)})."])
slides["rx:23"] = S("Correction des élargissements expérimentaux",
    "Il faut **déconvoluer $\\beta_{exp}$ de $\\beta_{inst}$** : $\\beta_{inst}$ est fourni selon l'appareil ; le calcul dépend du profil :\n- **profil gaussien** : $\\beta_{ech} = \\sqrt{\\beta_{exp}^2 - \\beta_{inst}^2}$ ;\n- **profil lorentzien** : $\\beta_{ech} = \\beta_{exp} - \\beta_{inst}$.\n"
    "Il est **plus rigoureux d'utiliser la largeur intégrale** (β = aire / $I_{max}$) que la largeur à mi-hauteur pour la taille des cristallites.",
    formules=[("\\beta_{ech} = \\sqrt{\\beta_{exp}^2 - \\beta_{inst}^2} \\ (\\text{Gauss}) \\qquad \\beta_{ech} = \\beta_{exp} - \\beta_{inst} \\ (\\text{Lorentz})", ["$\\beta_{exp}$ : largeur mesurée", "$\\beta_{inst}$ : largeur instrumentale (étalon)", "$\\beta_{ech}$ : largeur due à l'échantillon"]),
              ("\\beta_{int} = \\frac{\\text{aire}}{I_{max}}", ["largeur intégrale"])],
    exemple=EX("$\\beta_{exp}$ = 0,25° et $\\beta_{inst}$ = 0,10°. Largeur de l'échantillon pour chaque profil ?", ["Gauss : √(0,25² − 0,10²) = √0,0525 = 0,229°.", "Lorentz : 0,25 − 0,10 = 0,15°."], "0,23° (gaussien) ou 0,15° (lorentzien) : le choix du profil change le résultat.", "ajout IA (vérifié avec Python)"),
    pieges=["Soustraire directement les largeurs pour un profil gaussien."], liens=[f"[Slide 21]({LK(21)})."])
slides["rx:24"] = S("Taille des cristallites et microdéformations",
    "La méthode de Scherrer **suppose que les imperfections** (déformations, contraintes, défauts…) **sont négligeables**, ce qui n'est **pas toujours le cas**.\n"
    "Le profil de l'échantillon F(x) combine deux effets : **taille des cristallites** ($\\beta_{size} = K\\lambda/(L\\cos\\theta)$) et **microdéformations** ($\\beta_{strain} = 4\\varepsilon\\tan\\theta$) : $F(x) = f_{taille}(x) \\otimes f_{microdéf}(x)$.",
    formules=[("\\beta_{size} = \\frac{K\\lambda}{L\\cos\\theta} \\qquad \\beta_{strain} = 4\\,\\varepsilon\\tan\\theta", ["ε : microdéformation (sans unité, Δd/d)", "L : taille des cristallites", "θ : position du pic"])],
    exemple=EX("Comment distinguer l'effet de taille et l'effet de déformation ?", ["$\\beta_{size}$ varie en 1/cos θ : il change peu avec θ.", "$\\beta_{strain}$ varie en tan θ : il augmente fortement aux grands angles.", "En comparant plusieurs pics, on sépare les deux (Williamson-Hall)."], "Par leur dépendance angulaire différente.", "ajout IA"),
    pieges=["Appliquer Scherrer à un échantillon très déformé (écroui) : on sous-estime la taille."], liens=[f"[Slide 25]({LK(25)})."])
slides["rx:25"] = S("Méthode de Williamson-Hall",
    "La **représentation de Williamson-Hall** sépare la **taille** et les **microdéformations**. On additionne les deux élargissements :\n$\\beta_{total} = 4\\varepsilon\\tan\\theta + \\dfrac{K\\lambda}{L\\cos\\theta}$, puis on multiplie par cos θ :\n"
    "$\\beta_{total}\\cos\\theta = 4\\varepsilon\\sin\\theta + \\dfrac{K\\lambda}{L}$.\nOn trace **β cos θ en fonction de sin θ**.",
    formules=[("\\beta_{tot}\\cos\\theta = 4\\varepsilon\\,\\sin\\theta + \\frac{K\\lambda}{L}", ["$\\beta_{tot}$ : largeur corrigée de l'instrument (rad)", "ε : microdéformation", "L : taille des cristallites", "K ≈ 0,9 ; λ : longueur d'onde"])],
    pieges=["Tracer β en fonction de θ : il faut β cos θ en fonction de sin θ."], liens=[f"[Slide 26]({LK(26)})."])
slides["rx:26"] = S("Williamson-Hall : lecture du diagramme",
    "Le diagramme est une **droite Y = BX + A** avec Y = β cos θ et X = sin θ :\n- l'**ordonnée à l'origine A = Kλ/L** donne la **taille des cristallites L** ;\n- la **pente B = 4ε** donne les **microdéformations ε** du réseau.",
    formules=[("L = \\frac{K\\lambda}{A} \\qquad \\varepsilon = \\frac{B}{4}", ["A : ordonnée à l'origine (rad)", "B : pente", "L : taille ; ε : microdéformation"])],
    exemple=EX("Quatre pics d'Al donnent (sin θ ; β cos θ en rad) sur une droite de pente B = 8,0·10⁻³ et d'ordonnée à l'origine A = 4,62·10⁻³. λ = 0,15406 nm, K = 0,9. L et ε ?", ["ε = B/4 = 8,0·10⁻³/4 = 2,0·10⁻³ (0,2 %).", "L = Kλ/A = 0,9 × 0,15406 / 4,62·10⁻³ = 30 nm."], "L ≈ 30 nm ; ε ≈ 0,2 %.", "ajout IA (données construites puis régression vérifiée avec Python)"),
    pieges=["Oublier le facteur 4 dans la pente."], liens=["Schéma de Williamson-Hall dans les fiches de révision."])
slides["rx:27"] = S("Affinement des spectres DRX : méthode de Rietveld",
    "On **modélise** tout le diffractogramme par des **fonctions analytiques** : $h(2\\theta) = g(2\\theta) \\otimes f(2\\theta)$.\n- **Profil instrumental g(2θ)** : mesuré sur un **échantillon de référence** (Al₂O₃, Si…), bien cristallisé et sans défauts.\n"
    "- **Profil de l'échantillon f(2θ)** : on en tire les **paramètres microstructuraux** : paramètre de maille **a**, taille moyenne des cristallites **⟨L⟩**, microdéformations **⟨ε²⟩^{1/2}**, densité de dislocations **ρ**, fautes d'empilement (**SFP**) et **% des phases**.\n"
    "Programme cité : **MAUD** (**méthode de Rietveld**).",
    definitions=[("Méthode de Rietveld", "ajustement de tout le diffractogramme calculé au diffractogramme mesuré, par moindres carrés."), ("SFP", "Stacking Fault Probability : probabilité de fautes d'empilement.")],
    pieges=["Croire que Rietveld identifie les phases tout seul : il faut d'abord savoir quelles phases mettre dans le modèle."], liens=[f"[Slide 22]({LK(22)})."])
slides["rx:28"] = S("Fin du cours DRX", "Dernier slide du cours. À retenir : Bragg → d → (hkl) → a ; identification avec les fiches JCPDS ; largeur des pics → taille (Scherrer) et microdéformations (Williamson-Hall).", liens=[f"[Fiche DRX](#/fiche/ch08)."])

td = {"exercices": [
    {"id": "rx-ex1", "titre": "Cours RX, slide 9 : indices de Miller", "doc": "rx", "pages": [9], "corrige_prof": True,
     "enonce_texte": "Dans une maille cubique, quels sont les indices de Miller pour un plan qui passe par les points A (1/2, 0, 0), B (0, 1, 0) et C (0, 0, 3/4) ?",
     "slides_lies": [f"[RX slide 8 : indices de Miller]({LK(8)})", f"[RX slide 9]({LK(9)})"],
     "questions": [{"num": "1", "texte": "Indices de Miller du plan ABC.", "etapes": ["Intersections : OA = a/2, OB = b, OC = 3c/4, soit 1/2 ; 1 ; 3/4 en fractions de maille.", "Inverses : h ∝ 2 ; k ∝ 1 ; l ∝ 4/3.", "Multiplier par 3 : (6 3 4)."], "resultat": "(h k l) = (6 3 4) (réponse donnée dans le cours).", "verif": "Python."}]},
    {"id": "rx-ex2", "titre": "Cours RX, slides 17-18 : indexer le diffractogramme de l'aluminium et calculer a", "doc": "rx", "pages": [16, 17, 18], "corrige_prof": False,
     "enonce_texte": "λ(Cu) = 1,5405 Å. Pics : (38,47°, 100), (44,74°, 47), (82,43°, 7). Q : indexer les raies de diffraction ; Al est cubique à faces centrées : d_hkl = ? ⇒ a = ? (fiche ASTM 4-0787 du slide 16).",
     "slides_lies": [f"[RX slide 16 : fiche Al]({LK(16)})", f"[RX slide 17]({LK(17)})", f"[RX slide 18]({LK(18)})", f"[RX slide 12 : Bragg]({LK(12)})"],
     "questions": [
        {"num": "1", "texte": "Indexer les raies.", "etapes": ["d = λ/(2 sin θ) : 38,47° → 2,338 Å ; 44,74° → 2,024 Å ; 82,43° → 1,169 Å.", "Fiche Al : 2,338 (111) ; 2,024 (200) ; 1,169 (222).", "Contrôle CFC : $d_{111}/d_{200}$ = 2,338/2,024 = 1,155 ≈ √(4/3) ✓ ; h, k, l tous pairs ou tous impairs ✓.", "Les raies (220) à ≈ 65,1° et (311) à ≈ 78,2° manquent : texture probable (ajout IA)."],
         "resultat": "(111), (200), (222).", "verif": "calculs Python."},
        {"num": "2", "texte": "Calculer le paramètre de maille a.", "etapes": ["$a = d_{hkl}\\sqrt{h^2+k^2+l^2}$.", "(111) : 2,338 × 1,732 = 4,050 Å ; (200) : 2,024 × 2 = 4,048 Å ; (222) : 1,169 × 3,464 = 4,050 Å.", "Moyenne : a = 4,049 Å."], "resultat": "a ≈ 4,049 Å (fiche : 4,0494 Å).", "verif": "calculs Python."},
     ]},
]}
fiche = {
    "essentiel": ["Un cristal = réseau + motif ; 7 systèmes, 14 réseaux de Bravais ; plans repérés par les indices de Miller (hkl).",
                  "**Loi de Bragg** $n\\lambda = 2d_{hkl}\\sin\\theta$ ; cubique : $d_{hkl} = a/\\sqrt{h^2+k^2+l^2}$.",
                  "**Position** des pics → $d_{hkl}$ → phases (fiches JCPDS) et paramètre de maille ; **intensités** → phases, texture.",
                  "**Largeur** des pics → taille des cristallites (**Scherrer** $L = K\\lambda/\\beta\\cos\\theta$) et microdéformations ; corriger la largeur instrumentale.",
                  "**Williamson-Hall** : β cos θ = 4ε sin θ + Kλ/L (pente → ε ; ordonnée → L) ; Rietveld (MAUD) pour l'affinement complet."],
    "definitions": [{"terme": "Indices de Miller", "def": "inverses des intersections du plan avec les axes, rendus entiers."}, {"terme": "$d_{hkl}$", "def": "distance entre deux plans voisins de la famille (hkl)."},
                    {"terme": "Fiche JCPDS / ASTM", "def": "liste de référence des d et intensités d'une phase."}, {"terme": "Cristallite", "def": "domaine cristallin cohérent (≤ grain)."}, {"terme": "Largeur intégrale", "def": "aire / I_max, plus rigoureuse que la FWHM."}],
    "formules": [{"tex": "n\\lambda = 2d\\sin\\theta", "symboles": ["Cu Kα : λ = 1,5405 Å"]}, {"tex": "d_{hkl} = \\frac{a}{\\sqrt{h^2+k^2+l^2}}", "symboles": ["cubique"]},
                 {"tex": "L = \\frac{K\\lambda}{\\beta\\cos\\theta}", "symboles": ["K ≈ 0,9 ; β en rad"]}, {"tex": "\\beta_{ech} = \\sqrt{\\beta_{exp}^2 - \\beta_{inst}^2}\\ \\text{ou}\\ \\beta_{exp} - \\beta_{inst}", "symboles": ["Gauss / Lorentz"]},
                 {"tex": "\\beta\\cos\\theta = 4\\varepsilon\\sin\\theta + K\\lambda/L", "symboles": ["Williamson-Hall"]}],
    "methode": ["Indexer : 2θ → θ → d (Bragg) → comparer à la fiche (ou à $d = a/\\sqrt{h^2+k^2+l^2}$ avec les extinctions) → (hkl) → a = d√(h²+k²+l²) pour chaque pic → moyenne.",
                "Taille : mesurer β, retirer β_inst, convertir en rad, appliquer Scherrer avec θ (pas 2θ) ; si plusieurs pics, faire Williamson-Hall."],
    "pieges": ["θ et 2θ.", "β en degrés au lieu de radians.", "Oublier la correction instrumentale.", "Oublier les extinctions CFC (h, k, l de même parité) / CC (h + k + l pair).", "Comparer des 2θ obtenus avec des λ différentes (comparer les d)."],
    "a_apprendre": ["Réseau, motif, maille ; 7 systèmes, 14 réseaux de Bravais.", "Indices de Miller (exercice (634)).", "Formule $d_{hkl}$ cubique (et savoir lire les autres).", "Démonstration de la loi de Bragg.", "Identification avec une fiche JCPDS ; exercice de l'aluminium.", "Cristallin / amorphe ; élargissement par les défauts.", "Scherrer, corrections gaussienne/lorentzienne, Williamson-Hall, Rietveld."],
    "sources": "RX-MC 2024-2025, slides 1-28.",
}
quiz = [
    Q("Indices de Miller du plan coupant les axes en a/2, b, 3c/4 :", ["(2 1 4/3)", "(6 3 4)", "(1 2 3)", "(4 3 6)"], 1, "Slide 9."),
    Q("Dans un cristal cubique, $d_{hkl}$ =", ["a(h + k + l)", "$a/\\sqrt{h^2+k^2+l^2}$", "$a\\sqrt{h^2+k^2+l^2}$", "a/(h + k + l)"], 1, "Slide 10."),
    Q("Loi de Bragg :", ["nλ = d sin θ", "nλ = 2d sin θ", "nλ = 2d cos θ", "λ = 2nd sin θ"], 1, "Slide 12."),
    Q("Pic de l'Al à 2θ = 38,47° (Cu Kα) : indices ?", ["(100)", "(110)", "(111)", "(200)"], 2, "Slide 17 : d = 2,338 Å."),
    Q("Paramètre de maille de l'aluminium :", ["2,338 Å", "3,61 Å", "4,05 Å", "5,43 Å"], 2, "Slide 16-18."),
    Q("Dans la formule de Scherrer, β doit être exprimé :", ["en degrés", "en radians", "en Å", "en 2θ"], 1, "Slide 21."),
    Q("Un matériau amorphe donne :", ["des raies très fines", "une large bosse", "aucun signal", "des raies dédoublées"], 1, "Slide 19."),
    Q("Correction de largeur pour un profil gaussien :", ["β_exp − β_inst", "√(β_exp² − β_inst²)", "β_exp + β_inst", "β_exp/β_inst"], 1, "Slide 23."),
    Q("Dans le diagramme de Williamson-Hall, la pente donne :", ["la taille des cristallites", "4 fois la microdéformation", "le paramètre de maille", "la longueur d'onde"], 1, "Slide 26 : pente = 4ε."),
    Q("Les fiches de référence pour identifier les phases sont les fiches :", ["JCPDS (ICDD)", "Siegbahn", "Moseley", "Kanaya"], 0, "Slide 14."),
]
cartes = [("Structure cristalline ?", "Réseau (nœuds) + motif ; maille élémentaire."), ("7 systèmes, combien de réseaux de Bravais ?", "14."),
          ("Indices de Miller : méthode ?", "Intersections en fractions de maille → inverses → entiers."), ("$d_{hkl}$ cubique ?", "$a/\\sqrt{h^2+k^2+l^2}$."),
          ("Loi de Bragg ?", "nλ = 2d sin θ (δ = 2d sin θ)."), ("Informations d'un diffractogramme ?", "Position → d, maille, phases ; intensité → phases, texture ; profil → taille, déformations."),
          ("Scherrer ?", "$L = K\\lambda/(\\beta\\cos\\theta)$, K ≈ 0,9, β en rad."), ("Correction instrumentale ?", "Gauss : √(β_exp² − β_inst²) ; Lorentz : β_exp − β_inst."),
          ("Williamson-Hall ?", "β cos θ = 4ε sin θ + Kλ/L : pente 4ε, ordonnée Kλ/L."), ("Al indexé ?", "38,47° (111) ; 44,74° (200) ; 82,43° (222) ; a = 4,049 Å.")]
write("ch08", slides, td, fiche, quiz, cartes, keys("rx", range(1, 29)))

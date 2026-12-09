import math
from common import S, EX, Q, write, keys

# ---- calculs de contrôle ----
kB = 8.617333e-5
assert round(1 / kB) == 11605                     # 1 eV = 11 605 K (le slide écrit 11 400 K)
assert abs(kB * 300 - 0.0258) < 1e-4
assert abs(kB * 1000 - 0.0862) < 1e-3
assert 7114 - 710 == 6404 and 7114 - 723 - 710 == 5681
hc = 1239.84  # eV·nm
assert abs(hc / 650 - 1.91) < 0.01 and abs(hc / 380 - 3.26) < 0.01
assert abs(hc / 0.1 - 12398) < 1 and abs(hc / 1e6 - 1.24e-3) < 1e-5
# Bragg : Cu Kα sur Al (111), a = 4,05 Å
lam = 1.5406; d111 = 4.05 / math.sqrt(3)
th = math.degrees(math.asin(lam / (2 * d111)))
assert abs(2 * th - 38.47) < 0.05
assert abs(4.1357e-15 * 1e5 - 4.1e-10) < 1e-11 and abs(4.1357e-15 * 3e8 - 1.24e-6) < 1e-8
# Mg Kα : 1253,6 eV → λ
assert abs(12398.4 / 1253.6 - 9.89) < 0.01

C2 = "Chap 2"
slides = {}
slides["chap2:1"] = S("Page de titre : II - Les interactions rayonnement-matière",
    "Titre du chapitre. L'image montre des **trajectoires d'électrons simulées** (méthode de Monte-Carlo) dans un solide : les électrons entrent en haut en un point, puis zigzaguent et s'étalent en une « **poire** » d'environ 0,5 µm (voir l'échelle).\n"
    "Cette image résume le chapitre : un faisceau très fin produit des interactions dans un **volume** beaucoup plus grand que lui.",
    ajout_ia="La simulation de Monte-Carlo tire au hasard, pour chaque électron, les chocs (déviations, pertes d'énergie) selon leurs probabilités. On répète pour des milliers d'électrons.",
    definitions=[("Poire d'interaction", "volume de l'échantillon où les électrons du faisceau perdent leur énergie et produisent des signaux.")],
    liens=["La poire d'interaction explique la résolution de l'analyse X ([slide 30](#/cours/ch03/17)) et du MEB ([chapitre 4](#/cours/ch04))."])
slides["chap2:2"] = S("Plan du chapitre",
    "Le plan : Introduction (I. structure de la matière, II. généralités sur les interactions), puis selon la **nature du rayonnement** :\n"
    "- III. **particules chargées** : interactions électrons-matière (… et les ions) ;\n- IV. **neutrons** ;\n- V. **rayonnements électromagnétiques** : interactions rayons X-matière, interactions moléculaires.",
    ajout_ia="Les parties I (structure de la matière) sont au [chapitre 1](#/cours/ch01). Les supports du dossier ne détaillent pas les neutrons ni les ions (seulement cités aux slides 20 et 34).",
    liens=["Partie I : [chapitre 1](#/cours/ch01)."])
slides["chap2:3"] = S("Principe général de fonctionnement des techniques",
    "Toutes les techniques suivent le **même schéma** :\n- un **faisceau primaire** (électrons, photons, ions, particules diverses) frappe une **cible** ;\n"
    "- il en ressort un **faisceau réfléchi**, un **faisceau transmis** (si la cible est **mince**), des **faisceaux diffusés** et **diffractés**, et des **faisceaux secondaires** (électrons, photons, ions…) ;\n"
    "- les **interactions** sont **élastiques** (sans perte d'énergie) ou **inélastiques** (perte d'énergie : transfert d'énergie, diffusion avec variation angulaire, absorption).\n"
    "En mesurant ces faisceaux, et en connaissant les **mécanismes d'interaction** et la **physique de la matière**, on obtient des **informations sur la nature de la cible**.",
    definitions=[("Interaction élastique", "la particule change de direction sans perdre d'énergie (ex. rétrodiffusion sur un noyau, diffraction)."),
                 ("Interaction inélastique", "la particule perd de l'énergie et la donne à la cible (ionisation, excitation)."), ("Cible mince", "assez fine pour être traversée (lame de MET, ≈ 100 nm).")],
    exemple=EX("Pour chaque technique, dire quel faisceau sort et ce qu'on mesure : MEB (images), EDX, XPS, DRX.",
        ["MEB : primaire = électrons ; on détecte des **électrons secondaires** et **rétrodiffusés**.", "EDX : primaire = électrons ; on détecte des **photons X** (secondaires).",
         "XPS : primaire = photons X ; on détecte des **électrons** (photoélectrons).", "DRX : primaire = photons X ; on détecte les **rayons X diffractés** (élastiques)."],
        "Même schéma, faisceaux entrants et sortants différents.", "ajout IA"),
    pieges=["Croire qu'une technique mesure toujours le même type de particule que celui qu'elle envoie (XPS : X entrants, électrons sortants)."],
    liens=["Carte complète des signaux : [slide 21](#/cours/ch03/8)."])
slides["chap2:14"] = S("Généralités : unités d'énergie et classification",
    "Pour comparer les interactions, on classe les **énergies** mises en jeu. Unités :\n- **joule** (J) ; **erg** (1 erg = 10⁻⁷ J) ;\n- **électron-volt** (1 eV = 1,602·10⁻¹⁹ J), l'unité pratique ;\n"
    "- **kelvin** via $E = k_BT$, avec $k_B$ = 1,3807·10⁻²³ J/K = 8,6175·10⁻⁵ eV/K ; à 300 K, $k_BT$ = 0,0258 eV.\n"
    "Classification : **très faible énergie** < 1 eV (meV) ; **faible** 1 eV à 1 keV ; **haute** 1 keV à 100 keV ; **très haute** > 100 keV (MeV).",
    alertes=["Le slide écrit « 1 eV = 11 400 K ». Le calcul donne **1 eV = 1/k_B ≈ 11 605 K** (avec la valeur de k_B du même slide). Probable coquille, à signaler au professeur."],
    definitions=[("Électron-volt (eV)", "énergie gagnée par un électron accéléré sous 1 V : 1,602·10⁻¹⁹ J."), ("Constante de Boltzmann $k_B$", "relie température et énergie : E = k_B T.")],
    formules=[("E = k_B T", ["E : énergie (J ou eV)", "$k_B$ = 1,3807·10⁻²³ J/K = 8,6175·10⁻⁵ eV/K", "T : température (K)"]),
              ("1\\ \\text{eV} = 1{,}602\\cdot10^{-19}\\ \\text{J} \\qquad 1\\ \\text{erg} = 10^{-7}\\ \\text{J}", ["conversions"])],
    exemple=EX("Énergie thermique à 1000 K ? Peut-on ioniser la couche K du fer (7,1 keV) en chauffant ?",
        ["$k_BT$ = 8,617·10⁻⁵ × 1000 = 0,086 eV.", "Température équivalente à 7114 eV : T = 7114 × 11 605 ≈ 8·10⁷ K.", "Impossible : il faut un faisceau accéléré (électrons ou X)."],
        "0,086 eV ; il faudrait environ 80 millions de kelvins.", "ajout IA (calcul vérifié avec Python)"),
    pieges=["Utiliser 11 400 K au lieu de 11 605 K.", "Oublier que 1 keV = 10³ eV et 1 MeV = 10⁶ eV."],
    liens=["Énergies des niveaux de cœur : [chapitre 1, slide 12](#/cours/ch01/9)."])
slides["chap2:15"] = S("Mécanismes mis en jeu en fonction de l'énergie",
    "Plus le rayonnement incident est énergétique, plus il « touche » profondément l'atome :\n"
    "- **très faible énergie** (0,01-10 eV) : **interactions moléculaires** (rotation, vibration, excitation) → **structure moléculaire** ;\n"
    "- **faible énergie** (0,1-10 eV) : interactions avec le solide (**phonons**, **plasmons**) → structure cristalline ;\n"
    "- **énergie moyenne** (100 eV-1 keV) : **niveaux externes**, bande de valence (excitation) → **structure électronique** ;\n"
    "- **forte énergie** (1-100 keV) : **niveaux profonds** : **ionisation**, **émission X**, **électrons Auger** ; et **diffraction** par la structure cristalline ;\n"
    "- **très forte énergie** (100 keV-10 MeV) : **interactions avec le noyau** (Mössbauer, RBS) → structure nucléaire.",
    definitions=[("Phonon", "vibration collective des atomes d'un cristal."), ("Plasmon", "oscillation collective des électrons libres (gaz d'électrons)."), ("Bande de valence", "niveaux d'énergie des électrons externes, qui forment les liaisons.")],
    exemple=EX("Dans quel domaine d'énergie travaille un MEB à 20 kV, et quels phénomènes peut-il provoquer ?",
        ["20 keV est dans la **forte énergie** (1-100 keV).", "Il peut ioniser les **niveaux profonds** : émission X, électrons Auger, électrons secondaires.", "C'est pourquoi on fait de l'analyse EDX au MEB."],
        "Forte énergie : ionisation des niveaux de cœur.", "ajout IA"),
    pieges=["Croire que l'infrarouge peut ioniser les niveaux de cœur : il n'excite que les vibrations moléculaires."],
    liens=["Analyse EDX : [chapitre 5](#/cours/ch05) ; Auger : [chapitre 6](#/cours/ch06)."])
slides["chap2:16"] = S("Échelles d'énergie : interactions photons-matière et électrons-matière",
    "Deux échelles verticales (de 0,001 eV à 1 MeV) mettent en face l'énergie et le phénomène :\n"
    "**Photons** : micro-ondes (rotations) ; infrarouge (vibrations, phonons) ; visible (1,7-3 eV) et ultraviolet (excitations électroniques externes) ; **rayons X** (≈ 1-100 keV : **ionisation des niveaux de cœur**, nuage électronique) ; **rayons γ** (MeV : réactions nucléaires, création de paires e⁻-e⁺, noyau).\n"
    "**Électrons** : rotations et vibrations à basse énergie (**HREELS**) ; plasmons vers 10 eV (**EELS**) ; excitations externes ; **ionisation des niveaux de cœur** de 1 keV à 100 keV (**MEB, EPMA, SAM**) ; au-delà de 100 keV, déplacements atomiques (dégâts d'irradiation), domaine du **TEM/STEM**.",
    definitions=[("SAM", "Scanning Auger Microscopy : microscopie Auger à balayage."), ("HREELS", "spectroscopie de pertes d'énergie d'électrons à haute résolution (vibrations de surface)."), ("Dégâts d'irradiation", "atomes déplacés par des électrons très énergétiques.")],
    exemple=EX("Pourquoi un MET à 300 kV peut-il abîmer certains échantillons, alors qu'un MEB à 15 kV non ?",
        ["Sur l'échelle électrons, au-delà d'environ 100 keV apparaissent les **déplacements atomiques**.", "300 keV est dans ce domaine ; 15 keV non."],
        "Au-delà de 100 keV, les électrons peuvent déplacer des atomes (dégâts d'irradiation).", "ajout IA (lecture du slide)"),
    pieges=["Lire l'échelle comme linéaire : elle est **logarithmique** (chaque graduation = ×10)."],
    liens=["Domaines des rayonnements en détail : [slide 32](#/cours/ch03/19)."])
slides["chap2:20"] = S("c) Nature du rayonnement primaire et techniques associées",
    "Chaque type de rayonnement donne une famille de techniques :\n"
    "**Particules chargées** :\n- **électrons** : microscopies électroniques, spectrométrie **Auger**, diffraction électronique ;\n- **protons** : **PIXE** (émission de rayons X induite par protons) ;\n- **ions** : **SIMS**, **SDL** (décharge luminescente), **FIB** (faisceau d'ions focalisés).\n"
    "**Neutrons** : diffusion de neutrons, activation nucléaire.\n"
    "**Rayonnements électromagnétiques** : micro-ondes ; infrarouge (absorption **IR et Raman**, émission étincelle/ICP) ; ultraviolet (fluorescence UV) ; **rayons X** (**fluorescence X**, **spectrométrie de photoélectrons (XPS)**, **diffraction X**) ; rayons γ (**Mössbauer**).",
    definitions=[("PIXE", "Particle-Induced X-ray Emission."), ("FIB", "Focused Ion Beam : usinage et imagerie par faisceau d'ions."), ("ICP", "plasma à couplage inductif (analyse chimique de traces).")],
    exemple=EX("Classer : MEB, XPS, DRX, AES, SIMS selon leur rayonnement primaire.",
        ["Électrons : MEB, AES.", "Rayons X : XPS, DRX.", "Ions : SIMS."],
        "Électrons → MEB, AES ; X → XPS, DRX ; ions → SIMS.", "ajout IA (classement d'après le slide)"),
    pieges=["Ranger l'XPS dans les techniques « à électrons » : le primaire est un photon X (seul le signal détecté est un électron)."],
    liens=["MEB [ch. 4](#/cours/ch04) ; AES [ch. 6](#/cours/ch06) ; XPS [ch. 7](#/cours/ch07) ; DRX [ch. 8](#/cours/ch08)."])
slides["chap2:21"] = S("Interactions électrons-matière avec une cible massive : rayonnements observés",
    "Un faisceau d'électrons primaires d'énergie $E_0$ entre dans une cible épaisse et crée une **poire d'interaction**. Il en sort :\n"
    "- des **émissions X** → **spectre élémentaire** et **cartographie X** ;\n- des **émissions électroniques** : **électrons secondaires** (pic à basse énergie, < 50 eV) → **contraste topographique** ; **électrons rétrodiffusés** (pic proche de $E_0$) → **contraste de Z** ; **électrons Auger** (petits pics caractéristiques) ;\n"
    "- un **courant absorbé** (mesuré par la masse de l'échantillon) qui peut aussi former une image.\n"
    "Le spectre N(E) en bas à droite résume tout : gros pic des secondaires à gauche (≈ 10 eV), petits pics Auger, pic des rétrodiffusés à droite (≈ $E_0$).",
    definitions=[("Électrons secondaires (ES)", "électrons de la cible éjectés, d'énergie < 50 eV."), ("Électrons rétrodiffusés (ERD)", "électrons primaires renvoyés vers l'arrière, d'énergie proche de E₀."),
                 ("Courant absorbé", "partie du courant du faisceau qui s'écoule par l'échantillon vers la masse."), ("Cartographie X", "image de la répartition d'un élément obtenue en balayant et en comptant ses rayons X.")],
    exemple=EX("Sur le spectre N(E) d'un échantillon bombardé à E₀ = 20 keV, un électron est détecté à 15 eV et un autre à 19 keV. Lesquels sont-ils ?",
        ["15 eV < 50 eV : c'est un **électron secondaire**.", "19 keV, proche de E₀ = 20 keV : c'est un **électron rétrodiffusé** (il a perdu peu d'énergie)."],
        "15 eV : secondaire ; 19 keV : rétrodiffusé.", "ajout IA"),
    pieges=["Oublier que la limite conventionnelle entre ES et ERD est **50 eV**."],
    td=["meb-ex1"], liens=["Modes d'image du MEB : [chapitre 4](#/cours/ch04)."])
slides["chap2:22"] = S("Interactions électrons-matière avec une cible mince (MET/STEM)",
    "Si la cible est **mince**, on retrouve les mêmes signaux qu'en cible massive (X, secondaires, rétrodiffusés, Auger, courant absorbé), **plus** les électrons qui **traversent** :\n"
    "- **électrons transmis** → **image** (microscopie en transmission) ;\n- **électrons diffractés** (angle $\\theta_{hkl}$) → **cliché de diffraction**, structure cristallographique ;\n- **électrons diffusés** (angle α) ;\n- **spectre de pertes d'énergie (EELS)** → spectre élémentaire.\n"
    "Tout cela est exploité en **microscopie électronique en transmission (TEM-STEM)**.",
    definitions=[("TEM / MET", "microscope électronique en transmission."), ("STEM", "MET à balayage (sonde fine qui balaie la lame mince)."), ("EELS", "mesure de l'énergie perdue par les électrons transmis (identifie les éléments).")],
    exemple=EX("Pourquoi l'analyse X en MET (lame mince) a-t-elle une bien meilleure résolution qu'au MEB (massif) ?",
        ["En massif, les électrons s'étalent dans une poire d'environ 1 µm : les X viennent de tout ce volume.", "Dans une lame de ≈ 100 nm, les électrons traversent avant de s'étaler : le volume émetteur reste proche du diamètre de la sonde (nm)."],
        "Lame mince : pas de poire, volume analysé ≈ nm³ (STEM : nm³, cf. CdM slide 12).", "ajout IA"),
    pieges=["Confondre électrons transmis (image) et électrons diffractés (structure)."],
    liens=["Volumes analysés : [chapitre 2, slide 12](#/cours/ch02/12)."])
slides["chap2:23"] = S("Interaction électron-noyau et interaction électron-électron",
    "Un électron incident peut interagir de deux façons :\n"
    "**Électron-noyau** (le noyau, très lourd et chargé +Ze, dévie l'électron) : **diffusion importante**, changement de **trajectoire**, **émission électronique rétrodiffusée**, et **rayonnement X de fond continu** (l'électron freiné émet un photon : *Bremsstrahlung*).\n"
    "**Électron-électron** (choc avec un électron de l'atome) : **perte d'énergie** (ralentissement), **excitation**, **ionisation**, qui entraîne l'**émission X caractéristique**, l'**émission Auger** et l'**émission électronique secondaire**.",
    ajout_ia="Résumé : électron-noyau = surtout **élastique** (direction change, énergie conservée), sauf le freinage qui donne le fond continu. Électron-électron = **inélastique** (perte d'énergie).",
    definitions=[("Fond continu (Bremsstrahlung)", "rayonnement X de freinage : toutes les énergies de 0 à E₀, sans pic caractéristique."), ("Rayonnement caractéristique", "photons X d'énergie fixée par les niveaux de l'atome : il identifie l'élément.")],
    exemple=EX("Sur un spectre EDX à E₀ = 15 keV, peut-on trouver des photons de fond continu à 16 keV ?",
        ["Le fond continu va de 0 à E₀.", "Un électron ne peut pas céder plus que son énergie (15 keV)."],
        "Non : le fond continu s'arrête à E₀ = 15 keV (limite de Duane-Hunt, ajout IA).", "ajout IA"),
    pieges=["Attribuer les pics du spectre X au fond continu : les **pics** sont caractéristiques, le **fond** est le freinage."],
    liens=["Spectre X et fond continu : [chapitre 5](#/cours/ch05)."])
slides["chap2:24"] = S("Interaction avec les électrons de cœur : ionisation, puis X ou Auger",
    "**Le slide le plus important du chapitre.**\n"
    "1. **Ionisation** : l'électron primaire ($E_0$) éjecte un électron de la couche **K** s'il lui cède une énergie $\\Delta E > E_K$. Il repart avec $E_0 - \\Delta E$ ; l'électron éjecté (électron secondaire) emporte $\\Delta E - E_K$.\n"
    "2. Un **trou** reste en K. En environ **10⁻¹⁵ s**, un électron d'une couche supérieure (L) le comble, et l'énergie libérée part de deux façons :\n"
    "- **transition radiative** (probabilité = **rendement de fluorescence $\\omega_K$**) : émission d'un **photon X** d'énergie $E_K - E_{L3}$ ;\n"
    "- **transition Auger** (probabilité = **rendement Auger $a_K$**) : l'énergie éjecte un autre électron (de L3), l'**électron Auger**, d'énergie $E_K - E_{L1} - E_{L3}$.\n"
    "On a **$a + \\omega = 1$**. Ces deux émissions sont des **rayonnements caractéristiques de la composition chimique de la cible**.",
    definitions=[("Rendement de fluorescence ω", "probabilité que la désexcitation donne un photon X."), ("Rendement Auger a", "probabilité qu'elle donne un électron Auger ; a + ω = 1."), ("Transition KL1L3", "trou en K comblé par un électron L1, électron Auger éjecté de L3.")],
    formules=[("h\\nu_{K\\alpha_1} = E_K - E_{L3}", ["hν : énergie du photon X (eV)", "$E_K$, $E_{L3}$ : énergies de liaison (eV)"]),
              ("E_{Auger}(KL_1L_3) \\approx E_K - E_{L1} - E_{L3}", ["énergie cinétique de l'électron Auger (eV)"]),
              ("a_K + \\omega_K = 1", ["probabilités (sans unité)"])],
    exemple=EX("Avec la table du chapitre 1 (Fe : $E_K$ = 7114 eV ; $E_{L2}$ = 723 eV ; $E_{L3}$ = 710 eV), calculer l'énergie du photon Fe Kα1 et de l'électron Auger Fe KL2L3.",
        ["Photon : $E_K - E_{L3}$ = 7114 − 710 = 6404 eV ≈ 6,40 keV (valeur tabulée de Fe Kα).", "Auger : $E_K - E_{L2} - E_{L3}$ = 7114 − 723 − 710 = 5681 eV.", "La valeur Auger est approchée : l'atome est déjà ionisé quand le 2ᵉ électron part (niveaux décalés)."],
        "Fe Kα1 ≈ 6,40 keV ; Auger KL2L3 ≈ 5,68 keV (calculs vérifiés avec Python).", "ajout IA (table du Chap 2, slide 12)"),
    pieges=["Oublier que l'énergie Auger ne dépend **pas** de $E_0$ (seulement des niveaux de l'atome).", "Croire que les deux processus ont lieu en même temps sur le même atome : c'est l'un **ou** l'autre."],
    td=["aes-ex1", "xps-ex1"],
    liens=["Branche photon X → EDX/WDX ([chapitre 5](#/cours/ch05)) ; branche Auger → AES ([chapitre 6](#/cours/ch06)) ; avec des X en sonde → XPS ([chapitre 7](#/cours/ch07)).", "Notation des niveaux K, L1, L2, L3 : [chapitre 1, slide 10](#/cours/ch01/7)."])
slides["chap2:25"] = S("Notation de Siegbahn des raies d'émission X",
    "Ce tableau donne le **nom** de chaque raie X selon la transition :\n"
    "- **Raies K** (trou en K) : **Kα1** = L3 → K, **Kα2** = L2 → K ; **Kβ1** = M3 → K, **Kβ3** = M2 → K ; Kβ2 = N2,3 → K…\n"
    "- **Raies L** (trou en L1, L2 ou L3) : **Lα1** = M5 → L3, **Lα2** = M4 → L3 ; **Lβ1** = M4 → L2 ; Lγ1 = N4 → L2 ; Lη = M1 → L2 ; Lℓ = M1 → L3…\n"
    "Les transitions **interdites** sont en traits tiretés (ex. L1 → K, 2s → 1s, interdite car Δl = 0).",
    ajout_ia="Règles de sélection (ajout IA) : une transition radiative est permise si **Δl = ±1** et **Δj = 0 ou ±1**. C'est pourquoi L1 (2s) → K (1s) est interdite.",
    definitions=[("Kα", "transition L → K (la plus intense)."), ("Kβ", "transition M → K (plus énergétique que Kα, environ 10 fois moins intense)."), ("Lα", "transition M → L3.")],
    exemple=EX("Pour le cuivre (K = 8979 eV ; L2 = 952 eV ; L3 = 932 eV), calculer Kα1 et Kα2. Peut-on les séparer en EDS (135 eV) ?",
        ["Kα1 = K − L3 = 8979 − 932 = 8047 eV.", "Kα2 = K − L2 = 8979 − 952 = 8027 eV.", "Écart = 20 eV < 135 eV."],
        "Kα1 ≈ 8,05 keV ; Kα2 ≈ 8,03 keV ; non séparables en EDS : on voit un seul pic « Cu Kα ».", "ajout IA (énergies de liaison tabulées)"),
    pieges=["Inverser Kα1 (depuis L3) et Kα2 (depuis L2).", "Oublier que Kβ est à plus haute énergie que Kα."],
    td=["edx-ex1"], liens=["Identification des pics Kα/Kβ dans le [TD EDX](#/cours/ch05)."])
slides["chap2:26"] = S("Contraste de nombre atomique : électrons rétrodiffusés",
    "Image MEB en **électrons rétrodiffusés** d'un alliage **WC/Cr/Ni** (×500, échelle 20 µm) : on voit des **carbures de W** très clairs dans une matrice **Cr-Ni**, ainsi que des **dendrites** (plus riches en Ni) et des **zones interdendritiques** (plus riches en Cr).\n"
    "Explication du cours : la rétrodiffusion est une **interaction élastique électron-noyau**. Les carbures WC ont un **Z plus élevé** que la matrice (environ 70 contre 25) : ils **rétrodiffusent plus**, donc ils apparaissent **plus clairs**. Même de petites différences de composition (Ni ou Cr) se voient.",
    definitions=[("Contraste de Z (contraste chimique)", "différence de luminosité due au numéro atomique moyen des phases."), ("Dendrite", "cristal en forme d'arbre formé pendant la solidification.")],
    exemple=EX("Dans une image en électrons rétrodiffusés d'un acier contenant des inclusions d'alumine (Al₂O₃), les inclusions sont-elles claires ou sombres ?",
        ["Z moyen de l'acier (Fe) ≈ 26.", "Z moyen de Al₂O₃ : (2 × 13 + 3 × 8)/5 = 10 (moyenne simple en atomes ; ajout IA).", "Z plus faible → moins de rétrodiffusion → plus sombre."],
        "Les inclusions d'alumine apparaissent sombres.", "ajout IA"),
    pieges=["Dire que les ERD donnent le relief : ils donnent surtout le **Z** (contraste chimique).", "Dire que la rétrodiffusion est inélastique : elle est **élastique**."],
    td=["meb-ex1"], liens=["Images MEB du TD : [chapitre 4](#/cours/ch04)."])
slides["chap2:27"] = S("L'émission électronique secondaire",
    "Les **électrons secondaires** sont des électrons **de la cible** arrachés par ionisation (l'électron primaire cède ΔE ; l'électron éjecté part avec ΔE − $E_K$).\n"
    "Ils ont une **faible énergie** : **5 à 50 eV**, l'**énergie la plus probable étant 20 eV**.\n"
    "Sur le spectre d'émission électronique de surface N(E) : le grand pic des secondaires est en dessous de 50 eV ; les petits pics des **électrons Auger** sont plus loin ; le pic des **rétrodiffusés** est près de $E_0$ (avec des pics de pertes caractéristiques, **PEC**).\n"
    "Propriétés : **pas d'influence directe de Z** ; **très sensibles aux défauts de surface**.",
    definitions=[("PEC (pertes d'énergie caractéristiques)", "petits pics juste sous E₀ : électrons ayant perdu une énergie précise (plasmons, ionisations)."), ("N(E)", "nombre d'électrons émis en fonction de leur énergie.")],
    exemple=EX("Pourquoi une image en électrons secondaires d'un alliage Cu-Al poli montre-t-elle peu de contraste entre les phases ?",
        ["Les ES dépendent peu de Z (slide).", "Sur une surface **polie** (sans relief), le rendement est presque le même partout.", "Pour voir les phases, il faut les rétrodiffusés (contraste de Z)."],
        "Peu de contraste : il faut utiliser les ERD.", "ajout IA"),
    pieges=["Croire que les ES ont une énergie caractéristique de l'élément : non, c'est un **fond large** (5-50 eV)."],
    td=["meb-ex1"], liens=["Les pics Auger sur ce spectre sont analysés au [chapitre 6](#/cours/ch06)."])
slides["chap2:28"] = S("Conséquence de la faible énergie des électrons secondaires : contraste topographique",
    "Les électrons secondaires ont un **libre parcours moyen faible (quelques nm)** : un ES créé en profondeur perd toute son énergie avant de sortir.\n"
    "Donc **seuls les ES émis près de la surface peuvent s'échapper et être détectés** : c'est une **émission de surface**.\n"
    "Conséquence : **de petits défauts de surface** (arêtes, pentes, marches) changent beaucoup la quantité d'électrons qui s'échappent → **contraste topographique**.",
    ajout_ia="Effet de bord (ajout IA) : sur une arête ou une pente, la zone où les ES sont créés est plus proche de la surface libre, donc plus d'ES s'échappent : les arêtes paraissent **brillantes** sur les images MEB.",
    definitions=[("Libre parcours moyen", "distance moyenne parcourue entre deux chocs avec perte d'énergie."), ("Contraste topographique", "variation de luminosité due au relief de la surface.")],
    exemple=EX("Le faisceau arrive sur une surface inclinée de θ = 60° par rapport à la normale. Le rendement en ES varie environ comme 1/cos θ (loi ajout IA). De combien augmente-t-il par rapport à une surface plane ?",
        ["Surface plane : 1/cos 0° = 1.", "Surface inclinée : 1/cos 60° = 1/0,5 = 2."],
        "Environ 2 fois plus d'ES : la pente paraît plus claire.", "ajout IA"),
    pieges=["Oublier que les ES qui sortent ne viennent que de quelques nm de profondeur, même si la poire fait 1 µm."],
    td=["meb-ex1"], liens=["Résolution de l'image en ES : [slide 30](#/cours/ch03/17) ; MEB : [chapitre 4](#/cours/ch04)."])
slides["chap2:29"] = S("Images en électrons secondaires",
    "Exemples d'images MEB en **électrons secondaires** : **tête de mouche**, **fibre de verre** cassée, **grains de pollen**.\n"
    "Points communs : un **rendu en relief** très parlant (impression 3D) et une **grande profondeur de champ** : tout est net, même les parties éloignées.",
    ajout_ia="La grande profondeur de champ du MEB vient de la très faible ouverture angulaire du faisceau (quelques mrad). C'est un avantage majeur sur le microscope optique.",
    definitions=[("Profondeur de champ", "épaisseur de la zone qui reste nette sur l'image.")],
    pieges=["Interpréter les zones claires d'une image en ES comme des éléments lourds : en ES, clair = arête ou pente (relief)."],
    td=["meb-ex1"], liens=["Profondeur de champ et résolution du MEB : [chapitre 4](#/cours/ch04)."])
slides["chap2:30"] = S("Résolutions spatiales selon le signal analysé (échantillons massifs)",
    "Schéma clé de la **poire d'interaction** (échelle logarithmique) et de la profondeur d'origine de chaque signal :\n"
    "- **émission Auger** : ≈ **nm** (latérale et en profondeur) ;\n- **émission secondaire** : **quelques nm** (1 à 10 nm) ;\n- **émission rétrodiffusée** : **quelques dixièmes de µm** (0,1 à 0,5 µm) ;\n"
    "- **émission X directe** (caractéristique et fond continu) : ≈ **µm** (environ 1 µm) ;\n- **émission X de fluorescence** (X réabsorbés puis réémis) : ≈ **10 µm** et plus.\n"
    "Les ES et ERD servent à l'image **MEB** ; les X à la **microanalyse**.",
    definitions=[("$z_d$, $z_u$, $z_M$", "profondeurs : de diffusion, de génération utile des X (énergie > seuil), maximale (énergie nulle)."), ("Fluorescence secondaire", "photons X primaires absorbés puis réémis plus loin dans l'échantillon.")],
    exemple=EX("Classer par résolution croissante (du plus fin au plus large) : X caractéristiques, électrons Auger, électrons rétrodiffusés, électrons secondaires, X de fluorescence.",
        ["Auger : ≈ 1 nm.", "Secondaires : quelques nm.", "Rétrodiffusés : 0,1-0,5 µm.", "X caractéristiques : ≈ 1 µm.", "X de fluorescence : ≈ 10 µm."],
        "Auger < ES < ERD < X caractéristiques < X de fluorescence.", "Chap 2, slide 30"),
    pieges=["Confondre résolution de l'**image** (ES, quelques nm) et résolution de l'**analyse X** (≈ 1 µm)."],
    td=["meb-ex1", "edx-ex1"], liens=["Mêmes ordres de grandeur dans le [tableau du chapitre 2](#/cours/ch02/14)."])
slides["chap2:31"] = S("V - Interactions photon-matière : le spectre électromagnétique",
    "Le spectre électromagnétique va des **ondes radio** aux **rayons γ**, avec l'énergie (10⁻⁹ à 10⁹ eV) et la longueur d'onde (10³ à 10⁻¹⁵ m).\n"
    "Phénomènes selon le domaine :\n- **micro-ondes** → niveaux **rotationnels** ;\n- **infrarouge** → niveaux **vibrationnels** ;\n- **visible / ultraviolet** → **excitations électroniques** (externes) ;\n"
    "- **rayons X** (λ ≈ **dimension de l'atome**, 10⁻¹⁰ m) → **ionisation, excitation électronique, diffraction** ;\n- **rayons γ** (λ ≈ dimension du noyau) → **interactions nucléaires**.",
    ajout_ia="Pourquoi les rayons X diffractent sur les cristaux : leur longueur d'onde (≈ 1 Å) est du même ordre que la distance entre atomes.",
    formules=[("E(\\text{eV}) = \\frac{1240}{\\lambda(\\text{nm})}", ["E : énergie du photon (eV)", "λ : longueur d'onde (nm)"])],
    exemple=EX("Quelle est l'énergie d'un photon de λ = 0,1 nm ? Dans quel domaine est-il ?",
        ["E = 1240/0,1 = 12 400 eV = 12,4 keV.", "Domaine des rayons X (1 Å = taille d'un atome)."],
        "12,4 keV : rayons X.", "ajout IA (calcul vérifié avec Python)"),
    pieges=["Oublier que l'énergie augmente quand la longueur d'onde diminue."],
    liens=["Formules photon : [chapitre 1, slide 18](#/cours/ch01/12)."])
slides["chap2:32"] = S("Classification des rayonnements électromagnétiques (tableau)",
    "Tableau des domaines, avec énergie (eV), fréquence (Hz), longueur d'onde et nombre d'onde (cm⁻¹) :\n"
    "- radiofréquences : jusqu'à 10⁻⁶ eV ; 3000 m à 1 m (borne basse : voir l'alerte) ;\n- micro-ondes : 10⁻⁶ à 10⁻³ eV ; 1 m à 1 mm ;\n- **IR** lointain, moyen, proche : 1,2·10⁻³ à 1,9 eV ; 1 mm à 0,65 µm ;\n"
    "- **visible** : **1,9 à 3,1 eV** ; **0,65 à 0,38 µm** ;\n- UV proche, moyen, lointain : 3,1 à 100 eV ; 0,38 µm à 10 nm ;\n"
    "- **rayons X mous** 100-1000 eV (10-1,2 nm) ; **X moyens** 1000-5·10⁴ eV (1,2-0,02 nm) ; **X durs** 5·10⁴-10⁵ eV (0,02-0,012 nm) ;\n- **rayons γ** : 10⁴ à 5·10⁸ eV.\n"
    "Au total : de 10⁻⁶ eV à 10⁸ eV, de 10⁵ Hz à 10²³ Hz, de 10⁻⁵ nm à 10³ m.",
    alertes=["Sur le slide, la ligne « radiofréquences » indique « 4 10⁻⁶ – 10⁻⁶ » eV (les deux bornes sont égales). Le calcul E = hν avec 10⁵ Hz donne **≈ 4·10⁻¹⁰ eV** (et 3·10⁸ Hz donne 1,24·10⁻⁶ eV). Probable coquille sur l'exposant, sans importance pour l'examen."],
    formules=[("E = h\\nu = \\frac{hc}{\\lambda} \\qquad \\tilde\\nu = \\frac{1}{\\lambda}", ["ν : fréquence (Hz)", "λ : longueur d'onde (m)", "$\\tilde\\nu$ : nombre d'onde (cm⁻¹)", "h = 4,136·10⁻¹⁵ eV·s"])],
    exemple=EX("Vérifier une ligne du tableau : le visible va de 0,65 à 0,38 µm. Quelles énergies ?",
        ["E = 1240/λ(nm).", "λ = 650 nm → E = 1,91 eV.", "λ = 380 nm → E = 3,26 eV (le tableau arrondit à 3,1 eV pour 400 nm)."],
        "≈ 1,9 à 3,1-3,3 eV : cohérent avec le tableau.", "ajout IA (calcul vérifié avec Python)"),
    pieges=["Confondre fréquence (Hz) et nombre d'onde (cm⁻¹)."],
    liens=["Source Mg Kα (1253,6 eV) et Al Kα (1486,6 eV) de l'XPS : rayons X mous/moyens ([chapitre 7](#/cours/ch07))."])
slides["chap2:33"] = S("Diffusion cohérente : notions de diffraction",
    "Une **onde plane** (vecteur d'onde $\\vec k$) arrive sur un cristal. Lors de la **diffusion cohérente**, **chaque atome** du réseau **diffuse l'onde sous forme d'une onde sphérique**.\n"
    "Comme le cristal est **périodique**, ces ondes sphériques **interfèrent** entre elles. Dans la plupart des directions elles s'annulent ; dans quelques **directions privilégiées**, elles s'additionnent et l'intensité est forte : c'est la **diffraction** (vecteur $\\vec{k'}$).",
    definitions=[("Diffusion cohérente", "diffusion sans changement de longueur d'onde, avec une relation de phase fixe entre ondes diffusées."), ("Interférences", "addition des ondes : constructive (en phase) ou destructive (en opposition).")],
    exemple=EX("Pourquoi un verre (amorphe) ne donne-t-il pas de pics de diffraction fins ?",
        ["La diffraction exige un arrangement **périodique** des atomes.", "Dans un verre, il n'y a pas d'ordre à longue distance : les interférences ne se renforcent dans aucune direction précise.", "On obtient seulement une large bosse (ajout IA)."],
        "Pas de périodicité, donc pas de pics fins.", "ajout IA"),
    pieges=["Confondre diffusion (chaque atome) et diffraction (interférence collective du réseau)."],
    liens=["Diffraction des rayons X : [chapitre 8](#/cours/ch08)."])
slides["chap2:34"] = S("Loi de Bragg",
    "Des plans atomiques parallèles, distants de **d**, reçoivent une onde plane sous l'angle **θ**. L'onde réfléchie par un plan plus profond parcourt un chemin plus long.\n"
    "Si la **différence de chemin** entre deux ondes est un **nombre entier de longueurs d'onde**, les amplitudes **s'ajoutent** ; sinon, elles s'annulent.\n"
    "Entre deux plans voisins, la différence de chemin vaut $2d\\sin\\theta$ (sur le dessin, entre les ondes 1 et 4 : 3 × 2d sin θ). D'où la **condition de diffraction de Bragg** : $2d\\sin\\theta = n\\lambda$.\n"
    "**Origine** de la diffraction : **rayons X** → interactions élastiques avec le **nuage électronique** ; **électrons** → avec le **noyau et le nuage électronique** ; **neutrons** → avec le **noyau**.",
    definitions=[("d (ou $d_{hkl}$)", "distance entre deux plans atomiques parallèles (Å)."), ("θ (angle de Bragg)", "angle entre le faisceau incident et les plans (pas la normale !)."), ("n", "ordre de diffraction (entier).")],
    formules=[("2\\,d\\,\\sin\\theta = n\\,\\lambda", ["d : distance interréticulaire (Å)", "θ : angle de Bragg (°)", "n : ordre (entier)", "λ : longueur d'onde (Å)"])],
    exemple=EX("Aluminium (cubique, a = 4,05 Å), plans (111), rayons Cu Kα (λ = 1,5406 Å). À quel angle 2θ apparaît le pic ?",
        ["$d_{111} = a/\\sqrt{3}$ = 4,05/1,732 = 2,338 Å.", "sin θ = λ/(2d) = 1,5406/4,677 = 0,3294.", "θ = 19,23°, donc 2θ = 38,47°."],
        "2θ ≈ 38,5° : c'est le premier pic de l'aluminium (cours RX, vérifié avec Python).", "ajout IA (lien avec le cours RX)"),
    pieges=["Mesurer θ depuis la normale au plan (c'est depuis le plan).", "Confondre θ et 2θ (le diffractomètre affiche 2θ)."],
    liens=["DRX : [chapitre 8](#/cours/ch08) ; la même loi fait fonctionner le spectromètre **WDS** ([chapitre 5](#/cours/ch05))."])

order = [1, 2, 3, 14, 15, 16] + list(range(20, 35))
td = {"exercices": []}
fiche = {
    "essentiel": ["Un faisceau primaire (électrons, photons, ions) frappe la cible : il en sort des faisceaux réfléchi, transmis, diffusé, diffracté et des particules secondaires.",
                  "Interactions **élastiques** (ERD, diffraction : pas de perte d'énergie) ou **inélastiques** (ionisation, ES, X, Auger).",
                  "Après ionisation K : **photon X** (ω) ou **électron Auger** (a), avec **a + ω = 1** ; durée de vie ≈ 10⁻¹⁵ s.",
                  "**ES** : 5-50 eV, quelques nm, **topographie** ; **ERD** : ≈ E₀, 0,1-0,5 µm, **contraste de Z** ; Auger ≈ nm ; X ≈ 1 µm.",
                  "Diffusion cohérente par un cristal = **diffraction** : $2d\\sin\\theta = n\\lambda$."],
    "definitions": [{"terme": "Élastique / inélastique", "def": "sans / avec perte d'énergie."},
                    {"terme": "Électrons secondaires", "def": "électrons de la cible, 5-50 eV (le plus probable 20 eV)."},
                    {"terme": "Électrons rétrodiffusés", "def": "électrons primaires renvoyés après interaction élastique avec le noyau (≈ E₀)."},
                    {"terme": "Rendement de fluorescence ω", "def": "probabilité d'émettre un photon X ; a = 1 − ω pour l'Auger."},
                    {"terme": "Fond continu", "def": "rayonnement X de freinage (0 à E₀)."},
                    {"terme": "Notation de Siegbahn", "def": "Kα1 = L3→K ; Kα2 = L2→K ; Kβ1 = M3→K ; Lα1 = M5→L3."}],
    "formules": [{"tex": "E = k_BT \\qquad 1\\ \\text{eV} \\leftrightarrow 11\\,605\\ \\text{K}", "symboles": ["$k_B$ = 8,617·10⁻⁵ eV/K (le slide écrit 11 400 K : coquille)"]},
                 {"tex": "h\\nu = E_K - E_{L3} \\qquad E_{Auger} = E_K - E_{L1} - E_{L3}", "symboles": ["énergies de liaison en eV"]},
                 {"tex": "a + \\omega = 1", "symboles": ["probabilités Auger et fluorescence"]},
                 {"tex": "2\\,d\\,\\sin\\theta = n\\,\\lambda", "symboles": ["d (Å), θ angle depuis le plan, n ordre, λ (Å)"]},
                 {"tex": "E(\\text{eV}) = 12400/\\lambda(\\text{Å})", "symboles": ["photon"]}],
    "methode": ["Relief → électrons secondaires.", "Phases de Z différents → électrons rétrodiffusés.", "Éléments en volume (µm) → photons X (EDX/WDX).",
                "Éléments en surface (nm) → électrons Auger, ou photoélectrons si la sonde est un faisceau X (XPS).", "Structure cristalline → diffraction (DRX, électrons en MET)."],
    "pieges": ["Dire que les ES donnent un contraste chimique (c'est le relief).", "Dire que les ERD sont inélastiques (ils sont élastiques).", "Oublier a + ω = 1 et que l'Auger domine pour Z faible.",
               "Confondre résolution de l'image (nm) et de l'analyse X (µm).", "Utiliser 11 400 K au lieu de 11 605 K."],
    "a_apprendre": ["Le schéma faisceau primaire → cible → faisceaux émis (slide 3).", "Le tableau énergie ↔ phénomène (slides 15-16).", "Rayonnement primaire ↔ techniques (slide 20).",
                    "Le schéma ionisation → X ou Auger, avec formules (slide 24).", "ES / ERD : énergie, profondeur, contraste (slides 26-28).", "La poire et les résolutions de chaque signal (slide 30).", "La loi de Bragg et qui diffuse quoi (slide 34)."],
    "sources": "Chap 2 (Interaction rayonnement-matière), slides 1-3, 14-16, 20-34.",
}
quiz = [
    Q("Les électrons rétrodiffusés résultent d'une interaction :", ["inélastique avec un électron", "élastique avec le noyau", "avec les phonons", "nucléaire"], 1, "Slide 26 : interaction élastique électron-noyau."),
    Q("Énergie la plus probable des électrons secondaires :", ["2 eV", "20 eV", "200 eV", "≈ E₀"], 1, "Slide 27 : 5-50 eV, le plus probable 20 eV."),
    Q("Après ionisation K, si ω = 0,3, la probabilité d'émission Auger vaut :", ["0,3", "0,7", "1,3", "on ne peut pas savoir"], 1, "a + ω = 1, donc a = 0,7 (slide 24)."),
    Q("Énergie du photon Kα1 :", ["$E_K + E_{L3}$", "$E_K - E_{L3}$", "$E_K - E_{L1} - E_{L3}$", "$E_0 - E_K$"], 1, "Transition L3 → K (slides 24-25)."),
    Q("Quel signal donne le contraste topographique au MEB ?", ["Électrons secondaires", "Électrons rétrodiffusés", "Rayons X", "Courant absorbé"], 0, "Slide 28 : émission de surface, sensible au relief."),
    Q("Profondeur d'origine des rayons X caractéristiques (échantillon massif) :", ["≈ 1 nm", "quelques nm", "≈ 1 µm", "≈ 1 mm"], 2, "Slide 30 : émission X directe ≈ µm."),
    Q("1 eV correspond à une température d'environ :", ["300 K", "11 605 K", "11 400 K exactement", "1 K"], 1, "1/k_B = 11 605 K (le slide écrit 11 400 K : coquille)."),
    Q("Les rayons X diffractent sur les cristaux car leur longueur d'onde est :", ["≈ taille du noyau", "≈ distance entre atomes (1 Å)", "≈ 1 µm", "infinie"], 1, "Slide 31 : λ ≈ dimension de l'atome."),
    Q("La diffraction des neutrons provient d'interactions avec :", ["le nuage électronique", "le noyau", "les phonons", "les plasmons"], 1, "Slide 34."),
    Q("Le rayonnement X de fond continu est dû :", ["à l'ionisation K", "au freinage des électrons par les noyaux", "à l'effet Auger", "à la diffraction"], 1, "Slide 23 : interaction électron-noyau (Bremsstrahlung)."),
]
cartes = [("ES : énergie, profondeur, information ?", "5-50 eV (20 eV), quelques nm, topographie."),
          ("ERD : origine, énergie, information ?", "Élastique sur le noyau, ≈ E₀, 0,1-0,5 µm, contraste de Z."),
          ("Après ionisation K : deux voies ?", "Photon X (ω, transition radiative) ou électron Auger (a) ; a + ω = 1."),
          ("Énergie Auger KL1L3 ?", "$E_K - E_{L1} - E_{L3}$ (ne dépend pas de E₀)."),
          ("Kα1, Kα2, Kβ1 ?", "L3→K ; L2→K ; M3→K."),
          ("Profondeurs : Auger, ES, ERD, X, X de fluorescence ?", "≈ nm ; quelques nm ; 0,1-0,5 µm ; ≈ 1 µm ; ≈ 10 µm."),
          ("Loi de Bragg ?", "$2d\\sin\\theta = n\\lambda$ (θ mesuré depuis les plans)."),
          ("Diffraction : X, électrons, neutrons interagissent avec… ?", "X : nuage électronique ; électrons : noyau + nuage ; neutrons : noyau."),
          ("Domaines d'énergie ?", "< 1 eV très faible ; 1 eV-1 keV faible ; 1-100 keV haute ; > 100 keV très haute."),
          ("Électron-noyau vs électron-électron ?", "Noyau : diffusion, rétrodiffusion, fond continu. Électron : perte d'énergie, ionisation → X, Auger, ES.")]
write("ch03", slides, td, fiche, quiz, cartes, keys("chap2", order))

# Examen blanc (ajout IA) : énoncés + corrections, calculs vérifiés ici.
import json, math, os, sys
SITE = sys.argv[1]

# Ex. 2 : électrons à 20 kV
V = 20000
l_nr = 1.23 / math.sqrt(V); l_r = 1.23 / math.sqrt(V + 1e-6 * V * V)
assert abs(l_nr - 0.008697) < 1e-6 and abs(l_r - 0.008612) < 1e-6
ecart = (l_nr - l_r) / l_nr * 100
assert abs(ecart - 0.98) < 0.01
v = 0.593e8 * math.sqrt(V) / 100 / 1000          # km/s
assert abs(v - 83863) < 1
# Ex. 3 : EDX
mos = lambda Z: 10.2 * (Z - 1) ** 2
assert abs(mos(26) - 6375) < 1 and abs(mos(24) - 5396) < 1
assert round(5947 - 5899) == 48
# Ex. 4 : XPS Mg Kα
MG, AL = 1253.6, 1486.6
assert round(MG - 968.6, 1) == 285.0 and round(MG - 965.6, 1) == 288.0
assert round(AL - 285.0, 1) == 1201.6 and round(AL - 288.0, 1) == 1198.6
# Ex. 6 : DRX cuivre (CFC, a = 3,615 Å), Cu Kα 1,5406 Å
a, lam = 3.615, 1.5406
tt = lambda h, k, l: 2 * math.degrees(math.asin(lam / (2 * a / math.sqrt(h*h + k*k + l*l))))
t111, t200 = tt(1, 1, 1), tt(2, 0, 0)
assert abs(t111 - 43.32) < 0.01 and abs(t200 - 50.45) < 0.01, (t111, t200)
d111 = lam / (2 * math.sin(math.radians(43.32 / 2))); d200 = lam / (2 * math.sin(math.radians(50.45 / 2)))
assert abs(d111 - 2.087) < 0.001 and abs(d200 - 1.808) < 0.001
assert abs(d111 * math.sqrt(3) - 3.615) < 0.002 and abs(d200 * 2 - 3.615) < 0.002
assert abs((d111 / d200) ** 2 - 4 / 3) < 0.003
L = 0.9 * lam / (math.radians(0.30) * math.cos(math.radians(43.32 / 2)))
assert abs(L - 284.9) < 0.5, L

ex = {
 "titre": "Examen blanc (ajout IA, 2 h, sans document)",
 "avertissement": "Ce sujet a été **rédigé par l'IA** dans le style des TD et des questions du cours, faute d'annales dans votre dossier. Ce n'est **pas** un sujet du professeur. Les corrections sont proposées par l'IA (calculs vérifiés avec Python), à vérifier.",
 "exercices": [
  {"id": "exb-1", "titre": "Exercice 1 : questions de cours (4 points)", "chapitres": ["ch02", "ch03", "ch04"], "questions": [
    {"num": "1.a", "texte": "Classer XRF, EPMA, XPS, AES et SIMS en techniques de surface et de volume. Justifier.",
     "etapes": ["Surface (≈ 1 nm) : XPS, AES, SIMS : on détecte des électrons ou des ions de basse énergie, qui ne sortent que des premières couches.", "Volume : XRF (≈ 1 mm), EPMA (≈ 1 µm) : on détecte des photons X, qui traversent la matière."],
     "resultat": "Surface : XPS, AES, SIMS ; volume : XRF, EPMA.", "lien": "#/cours/ch02/14"},
    {"num": "1.b", "texte": "Comparer électrons secondaires et rétrodiffusés au MEB : origine, énergie, profondeur, type de contraste.",
     "etapes": ["ES : chocs inélastiques, électrons de la cible ; < 50 eV ; quelques nm ; contraste topographique ; ∝ Z faible.", "ERD : chocs élastiques sur les noyaux ; ≈ E₀ ; 0,1-0,5 µm ; contraste de Z (∝ Z²) + inclinaison."],
     "resultat": "ES = relief ; ERD = composition.", "lien": "#/cours/ch04/45"},
    {"num": "1.c", "texte": "Après l'ionisation de la couche K, quelles sont les deux voies de désexcitation ? Écrire l'énergie émise dans chaque cas.",
     "etapes": ["Radiative (probabilité ω) : photon X, $h\\nu = E_K - E_{L3}$ (Kα1).", "Auger (probabilité a = 1 − ω) : électron d'énergie $E_K - E_{L1} - E^*_{L3}$."],
     "resultat": "Photon X ou électron Auger, a + ω = 1.", "lien": "#/cours/ch03/11"}]},
  {"id": "exb-2", "titre": "Exercice 2 : électrons du MEB (3 points)", "chapitres": ["ch01"], "questions": [
    {"num": "2.a", "texte": "Calculer la longueur d'onde (nm) et la vitesse (km/s) d'un électron accéléré sous 20 kV, sans correction relativiste.",
     "etapes": ["λ(nm) = 1,23/√V = 1,23/√20 000 = 1,23/141,4.", "λ = 8,70·10⁻³ nm.", "v(cm/s) = 0,593·10⁸ √V = 0,593·10⁸ × 141,4 = 8,39·10⁹ cm/s = 83 860 km/s."],
     "resultat": "λ ≈ 0,0087 nm ; v ≈ 83 900 km/s.", "lien": "#/cours/ch01/13"},
    {"num": "2.b", "texte": "Recalculer λ avec la formule relativiste. La correction est-elle nécessaire ?",
     "etapes": ["λ(nm) = 1,23/√(V + 10⁻⁶V²) = 1,23/√(20 000 + 400) = 1,23/142,8.", "λ = 8,61·10⁻³ nm.", "Écart : (8,70 − 8,61)/8,70 ≈ 1 %."],
     "resultat": "≈ 0,0086 nm ; écart ≈ 1 % : correction faible au MEB, mais indispensable au MET (≥ 100 kV).", "lien": "#/cours/ch01/13"}]},
  {"id": "exb-3", "titre": "Exercice 3 : spectre EDX d'un acier (4 points)", "chapitres": ["ch05"], "questions": [
    {"num": "3.a", "texte": "Un spectre EDX (E₀ = 20 keV) montre quatre pics à 5,41 ; 5,95 ; 6,40 et 7,06 keV. Le pic à 6,40 keV est le plus grand. Identifier les raies (aide : Moseley, Kα ≈ 10,2 (Z − 1)² eV).",
     "etapes": ["6,40 keV : Moseley donne Z − 1 ≈ √(6400/10,2) = 25,0 → Z = 26 : **Fe Kα** ; 7,06 keV = **Fe Kβ** (≈ +10 %, plus petit).", "5,41 keV : Z − 1 ≈ √(5410/10,2) = 23,0 → Z = 24 : **Cr Kα** ; 5,95 keV = **Cr Kβ**."],
     "resultat": "Fe Kα, Fe Kβ, Cr Kα, Cr Kβ : acier au chrome (Fe majoritaire).", "lien": "#/cours/ch05/11"},
    {"num": "3.b", "texte": "L'acier contient aussi 1 % de Mn (Mn Kα = 5,899 keV). Peut-on le voir en EDX ? en WDX ?",
     "etapes": ["Cr Kβ = 5,947 keV ; écart avec Mn Kα = 48 eV.", "EDX : résolution ≈ 130-150 eV > 48 eV : les pics se confondent.", "WDX : ≈ 10 eV < 48 eV : séparés (et limite de détection < 0,01 %)."],
     "resultat": "Non en EDX, oui en WDX.", "lien": "#/cours/ch02/16"}]},
  {"id": "exb-4", "titre": "Exercice 4 : XPS d'un polymère (3 points)", "chapitres": ["ch07"], "questions": [
    {"num": "4.a", "texte": "Avec une source Mg Kα (1253,6 eV), on mesure deux pics C 1s à 968,6 et 965,6 eV d'énergie cinétique (Φ négligé). Calculer les énergies de liaison et attribuer les groupes.",
     "etapes": ["$E_L = h\\nu - E_c$.", "1253,6 − 968,6 = 285,0 eV : C-C / C-H.", "1253,6 − 965,6 = 288,0 eV : C=O (carbonyle)."],
     "resultat": "285,0 eV (C-C) et 288,0 eV (C=O).", "lien": "#/cours/ch07/9"},
    {"num": "4.b", "texte": "Où apparaîtraient ces pics (énergie cinétique) avec une source Al Kα ? Et un pic Auger C KLL ?",
     "etapes": ["$E_c$ = 1486,6 − 285,0 = 1201,6 eV et 1486,6 − 288,0 = 1198,6 eV.", "Le pic Auger C KLL reste à la même énergie cinétique (≈ 272 eV) : il ne dépend pas de hν."],
     "resultat": "1201,6 et 1198,6 eV ; l'Auger ne bouge pas.", "lien": "#/cours/ch07/6"}]},
  {"id": "exb-5", "titre": "Exercice 5 : Auger (2 points)", "chapitres": ["ch06"], "questions": [
    {"num": "5.a", "texte": "Pourquoi l'AES analyse-t-elle seulement quelques nm ? Quelle épaisseur contient 95 % du signal si λ = 1 nm ?",
     "etapes": ["Seuls les électrons Auger qui n'ont subi aucun choc inélastique gardent leur énergie caractéristique.", "Atténuation $e^{-d/\\lambda}$ : 95 % du signal vient de 3λ.", "3 × 1 nm = 3 nm."],
     "resultat": "≈ 3 nm.", "lien": "#/cours/ch06/9"}]},
  {"id": "exb-6", "titre": "Exercice 6 : diffraction X du cuivre (4 points)", "chapitres": ["ch08"], "questions": [
    {"num": "6.a", "texte": "Le cuivre (CFC) donne avec Cu Kα (λ = 1,5406 Å) deux premiers pics à 2θ = 43,32° et 50,45°. Calculer les distances d et indexer.",
     "etapes": ["d = λ/(2 sin θ) : 43,32° → 2,087 Å ; 50,45° → 1,808 Å.", "(d₁/d₂)² = 1,333 = 4/3 : rapport (h²+k²+l²) de 3 à 4.", "CFC : premiers pics permis (111) puis (200)."],
     "resultat": "43,32° → (111) ; 50,45° → (200).", "lien": "#/cours/ch08/17"},
    {"num": "6.b", "texte": "En déduire le paramètre de maille.",
     "etapes": ["a = d√(h²+k²+l²).", "(111) : 2,087 × √3 = 3,615 Å ; (200) : 1,808 × 2 = 3,615 Å."],
     "resultat": "a ≈ 3,615 Å.", "lien": "#/cours/ch08/18"},
    {"num": "6.c", "texte": "Le pic (111) a une largeur à mi-hauteur corrigée de 0,30°. Taille des cristallites (K = 0,9) ?",
     "etapes": ["β = 0,30 × π/180 = 5,24·10⁻³ rad ; θ = 21,66° ; cos θ = 0,929.", "L = 0,9 × 1,5406 / (5,24·10⁻³ × 0,929) = 285 Å."],
     "resultat": "L ≈ 28 nm.", "lien": "#/cours/ch08/21"}]},
 ]}
with open(os.path.join(SITE, "data", "examens.json"), "w", encoding="utf-8") as f:
    json.dump(ex, f, ensure_ascii=False, indent=1)
print("examens.json OK :", len(ex["exercices"]), "exercices,", sum(len(e["questions"]) for e in ex["exercices"]), "questions")

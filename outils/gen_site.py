# Génère data/site.json (plan complet) ; le contenu des chapitres est dans gen_chXX.py
import json, os, sys

SITE = sys.argv[1]
D = os.path.join(SITE, "data")
os.makedirs(D, exist_ok=True)

def r(a, b):
    return list(range(a, b + 1))

documents = {
    "cdm":    {"url": "documents/cours/cdm.pdf",   "court": "CdM partie 1", "original": "cour caracterisation/Cours_CdM_partie1 (1).pdf", "pages": 17},
    "chap2":  {"url": "documents/cours/chap2.pdf", "court": "Chap 2", "original": "cour caracterisation/Chap 2- Interaction Rayonnement matière (2).pdf", "pages": 34},
    "meb":    {"url": "documents/cours/meb.pdf",   "court": "MEB", "original": "cour caracterisation/Présentation-MEB-M.-CHERIF-26-27.pdf", "pages": 48},
    "edx":    {"url": "documents/cours/edx.pdf",   "court": "EDX", "original": "cour caracterisation/EDX-MC 2020-2021 (2).pdf", "pages": 21},
    "aes":    {"url": "documents/cours/aes.pdf",   "court": "AES", "original": "cour caracterisation/Spectromètrie Auger (AES).pdf", "pages": 17},
    "xps":    {"url": "documents/cours/xps.pdf",   "court": "XPS", "original": "cour caracterisation/Spectrométrie de photoélectrons X.pdf", "pages": 22},
    "rx":     {"url": "documents/cours/rx.pdf",    "court": "RX", "original": "cour caracterisation/RX-MC 2024-2025.pdf", "pages": 28},
    "td1":    {"url": "documents/td/td1.pdf",      "court": "TD1", "original": "td caracterisation/TD1_MDC.pdf", "pages": 1},
    "td_meb": {"url": "documents/td/td_meb.pdf",   "court": "TD MEB", "original": "td caracterisation/TD MEB_26-27 (1).pdf", "pages": 2},
    "td_edx": {"url": "documents/td/td_edx.pdf",   "court": "TD EDX", "original": "td caracterisation/TD EPMA par EDS (EDX) (1).pdf", "pages": 3},
    "td_aes": {"url": "documents/td/td_aes.pdf",   "court": "TD AES", "original": "td caracterisation/TD de spectrométrie d’électrons Auger.pdf", "pages": 4},
    "td_xps": {"url": "documents/td/td_xps.pdf",   "court": "TD XPS", "original": "td caracterisation/TD de spectrométrie de photoélectrons.pdf", "pages": 3},
}

def sl(doc, pages):
    return [[doc, p] for p in pages]

PRETS = set(sys.argv[2].split(",")) if len(sys.argv) > 2 else {"ch01"}

chapitres = [
    {"id": "ch01", "num": 1, "titre": "Rappels : structure de l'atome et dualité onde-corpuscule",
     "resume": "Les couches K, L, M et leurs nombres quantiques (la « signature » lue par EDX, Auger et XPS), puis la longueur d'onde des électrons (de Broglie), qui fixe la résolution des microscopes.",
     "sources": "Chap 2, slides 4-13 et 17-19 ; TD1",
     "note": "Ce chapitre reprend la première partie du PDF « Chap 2 » (slides 4 à 13 et 17 à 19). Les slides 1-3, 14-16 et 20-34 du même PDF sont expliqués au chapitre 3.",
     "slides": sl("chap2", r(4, 13) + r(17, 19))},
    {"id": "ch02", "num": 2, "titre": "Généralités sur la caractérisation",
     "resume": "Échelles, types d'analyse (globale, localisée, surface), concentration et titre, résolutions spatiale et spectrale.",
     "sources": "Cours_CdM_partie1, slides 1-17", "slides": sl("cdm", r(1, 17))},
    {"id": "ch03", "num": 3, "titre": "Interactions rayonnement-matière",
     "resume": "Le chapitre central : interactions élastiques et inélastiques, ionisation, émission X ou Auger, électrons secondaires et rétrodiffusés, loi de Bragg.",
     "sources": "Chap 2, slides 1-3, 14-16, 20-34", "slides": sl("chap2", r(1, 3) + r(14, 16) + r(20, 34))},
    {"id": "ch04", "num": 4, "titre": "Microscopie électronique à balayage (MEB)",
     "resume": "Colonne, canons, grandissement, modes d'imagerie en électrons secondaires et rétrodiffusés, contrastes.",
     "sources": "Présentation-MEB, slides 1-48 ; TD MEB", "slides": sl("meb", r(1, 48))},
    {"id": "ch05", "num": 5, "titre": "Microanalyse X : EDX et WDX (EPMA)",
     "resume": "Raies X caractéristiques, loi de Moseley, détecteur EDX, spectromètre WDX, lecture de spectre.",
     "sources": "EDX-MC, slides 1-21 ; TD EDX", "slides": sl("edx", r(1, 21))},
    {"id": "ch06", "num": 6, "titre": "Spectrométrie des électrons Auger (AES)",
     "resume": "Effet Auger, énergie E = E_X − E_Y − E_Y', spectre dérivé, sensibilité de surface, identification des éléments.",
     "sources": "Spectromètrie Auger, slides 1-17 ; TD AES", "slides": sl("aes", r(1, 17))},
    {"id": "ch07", "num": 7, "titre": "Spectrométrie de photoélectrons X (XPS)",
     "resume": "E_c = hν − E_L − φ, déplacement chimique, doublets, distinguer photoélectrons et électrons Auger.",
     "sources": "Spectrométrie de photoélectrons X, slides 1-22 ; TD XPS", "slides": sl("xps", r(1, 22))},
    {"id": "ch08", "num": 8, "titre": "Diffraction des rayons X (DRX)",
     "resume": "Indices de Miller, loi de Bragg, identification de phases, paramètre de maille, Scherrer, Williamson-Hall.",
     "sources": "RX-MC 2024-2025, slides 1-28", "slides": sl("rx", r(1, 28))},
]
for c in chapitres:
    c["statut"] = "pret" if c["id"] in PRETS else "a_venir"

priorites = [
    {"niveau": 3, "notion": "Ionisation d'un niveau de cœur, puis émission d'un **photon X** ou d'un **électron Auger** ($\\omega + a = 1$)", "ou": "TD EDX, TD AES, TD XPS ; Chap 2 slide 24, EDX slide 3, AES slide 2", "difficulte": "moyenne", "chapitres": ["ch03", "ch05", "ch06"]},
    {"niveau": 3, "notion": "Identifier un élément sur un spectre (EDX, Auger, XPS)", "ou": "TD EDX, TD AES, TD XPS ; EDX slide 15, AES slide 13, XPS slides 7 et 22", "difficulte": "élevée", "chapitres": ["ch05", "ch06", "ch07"]},
    {"niveau": 3, "notion": "Énergies : $E_c = h\\nu - E_L - \\phi$ (XPS) et $E = E_X - E_Y - E_{Y'}$ (Auger)", "ou": "TD XPS, TD AES", "difficulte": "moyenne", "chapitres": ["ch06", "ch07"]},
    {"niveau": 3, "notion": "Modes d'imagerie MEB : électrons secondaires (relief) et rétrodiffusés (contraste de Z)", "ou": "TD MEB (6 images) ; MEB slides 34-48 ; Chap 2 slides 26-29", "difficulte": "moyenne", "chapitres": ["ch03", "ch04"]},
    {"niveau": 3, "notion": "Longueur d'onde de de Broglie, avec correction relativiste", "ou": "TD1 exercice 2 ; Chap 2 slides 18-19 ; MEB slides 4-5", "difficulte": "moyenne (calcul)", "chapitres": ["ch01"]},
    {"niveau": 2, "notion": "Nombres quantiques, couches K, L, M, configuration du fer", "ou": "TD1 exercice 1 ; Chap 2 slides 7-11", "difficulte": "faible", "chapitres": ["ch01"]},
    {"niveau": 2, "notion": "Résolution en énergie d'un détecteur (EDX environ 130 eV, WDX environ 10 eV)", "ou": "TD EDX question 1 ; EDX slide 12 ; CdM slides 15-16", "difficulte": "moyenne", "chapitres": ["ch02", "ch05"]},
    {"niveau": 2, "notion": "Loi de Bragg, indexation, paramètre de maille", "ou": "Questions des slides RX 17-18 ; Chap 2 slide 34", "difficulte": "moyenne (calcul)", "chapitres": ["ch08"]},
    {"niveau": 2, "notion": "Scherrer et Williamson-Hall", "ou": "RX slides 21-26", "difficulte": "moyenne (calcul)", "chapitres": ["ch08"]},
    {"niveau": 2, "notion": "Techniques de surface ou de volume ; tableau des résolutions", "ou": "Question du slide CdM 14", "difficulte": "faible", "chapitres": ["ch02"]},
    {"niveau": 1, "notion": "Fonctionnement du MEB (canons, lentilles, grandissement)", "ou": "MEB slides 10-30", "difficulte": "faible", "chapitres": ["ch04"]},
    {"niveau": 1, "notion": "Déplacement chimique et doublets en XPS", "ou": "XPS slides 9-11", "difficulte": "moyenne", "chapitres": ["ch07"]},
]

erreurs = [
    "**TD1, exercice 2.3** : l'énoncé écrit $m_r = m/(1-(v/c)^2)$. La formule habituelle a une racine : $m/\\sqrt{1-(v/c)^2}$ (le slide 19 du Chap 2 l'écrit d'ailleurs avec la racine).",
    "**Chap 2, slide 14** : « 1 eV = 11400 K ». Le calcul donne 1 eV / $k_B$ ≈ **11 605 K**.",
    "**Chap 2, slide 18** : « $E_{eV} = 12400/\\lambda_{nm}$ ». Avec λ en nm, c'est **1240** ; 12400 correspond à λ en **Å**.",
    "**Chap 2, slide 19** : dans le texte caché du tableau, λ relativiste à 10 keV = 0,0112 nm ; le calcul donne **0,0122 nm**.",
    "**Chap 2, slide 10** : la colonne titrée « $m_s$ » contient en fait les valeurs de $m_j$ (−j … +j).",
    "**MEB, slide 33** : « poire d'autant plus petite que Z faible ». En général, la pénétration des électrons diminue quand Z augmente : la poire est plus petite pour Z **élevé**.",
    "**Chap 2, slide 32** : ligne « radiofréquences » : « 4 10⁻⁶ – 10⁻⁶ » eV (bornes égales) ; la borne basse devrait être d'environ 4·10⁻¹⁰ eV.",
    "**CdM partie 1, slide 15** : « τ·ΔE < h/2π » ; la relation d'incertitude s'écrit habituellement τ·ΔE ≳ ℏ.",
    "**AES, slide 6** : le terme à retirer est l'énergie de liaison du niveau L2 (≈ 100 eV), et une transition L1 → K est interdite (règles de sélection) : à vérifier avec le professeur.",
    "**Noms développés** : MEB slide 8 (« Electron Dispersive Energy » → Energy Dispersive X-ray spectroscopy) ; EDX slide 13 (« Field Emission Transistor » → Field Effect Transistor).",
]

examens = {
    "sujets": [],
    "message": "**Aucun sujet d'examen n'a été trouvé dans votre dossier de cours.** Cette page montre les notions les plus demandées d'après les TD et les questions posées dans les slides.",
    "types": [
        "Calcul (TD1) : vitesse et longueur d'onde des électrons à 10 keV, 100 keV, 1 MeV, avec et sans correction relativiste.",
        "Commentaire d'images MEB (TD MEB) : reconnaître le mode (ES ou ERD) et le contraste.",
        "Interprétation de spectre (TD EDX, AES, XPS) : positions des pics, identification, résolution, rapport d'intensités.",
        "Question de cours : « Rappeler le principe de… » (dans tous les TD).",
        "DRX : indices de Miller, indexation, paramètre de maille, Scherrer.",
    ],
    "ajout": "Copiez le PDF du sujet dans le dossier `documents/examens/` du site, puis demandez-moi de l'ajouter : je l'afficherai ici avec une correction par exercice.",
}

site = {"matiere": "Caractérisation des matériaux", "niveau": "Master 1 SGM", "professeur": "M. Chérif",
        "documents": documents, "chapitres": chapitres, "priorites": priorites, "erreurs": erreurs, "examens": examens}
json.dump(site, open(os.path.join(D, "site.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("site.json OK ; chapitres prêts :", sorted(PRETS), "; total slides :", sum(len(c["slides"]) for c in chapitres))

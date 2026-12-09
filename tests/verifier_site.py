# -*- coding: utf-8 -*-
"""Vérification du site de révision (sans Internet, sans rien modifier).

Lancer depuis le dossier du site :   python tests\\verifier_site.py
Contrôle :
  1. chaque slide de chaque chapitre a une explication ;
  2. chaque exercice (TD et examen blanc) a une correction ;
  3. chaque fiche est complète, chaque quiz a 10 questions, chaque chapitre a des cartes ;
  4. tous les liens internes (#/cours/..., #/td/..., etc.) mènent à une page qui existe ;
  5. tous les fichiers (PDF, images, bibliothèques) existent, et les numéros de page existent dans les PDF.
Résultat : la liste de ce qui manque, aussi écrite dans tests/rapport.txt.
"""
import json, os, re, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
manques, avertissements, infos = [], [], []


def lire(chemin):
    with open(os.path.join(RACINE, chemin), encoding="utf-8") as f:
        return json.load(f)


def existe(chemin):
    return os.path.isfile(os.path.join(RACINE, chemin))


def nb_pages_pdf(chemin):
    """Nombre de pages réel du PDF (pymupdf si installé, sinon lecture simple du fichier)."""
    try:
        import pymupdf
        with pymupdf.open(os.path.join(RACINE, chemin)) as d:
            return d.page_count
    except ImportError:
        data = open(os.path.join(RACINE, chemin), "rb").read()
        n = [int(x) for x in re.findall(rb"/Type\s*/Pages\b[^>]*?/Count\s+(\d+)", data)]
        return max(n) if n else None


def textes(obj):
    """Toutes les chaînes contenues dans un objet JSON."""
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from textes(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from textes(v)


site = lire("data/site.json")
docs = site["documents"]
chapitres = {c["id"]: c for c in site["chapitres"]}

# ---------- 5a. Fichiers de base et bibliothèques ----------
for f in ["index.html", "css/style.css", "js/app.js", "js/util.js", "js/pdfview.js", "lancer.bat",
          "lib/pdfjs/pdf.min.mjs", "lib/pdfjs/pdf.worker.min.mjs", "lib/katex/katex.min.js",
          "lib/katex/katex.min.css", "lib/katex/auto-render.min.js"]:
    if not existe(f):
        manques.append(f"Fichier manquant : {f}")
if not os.path.isdir(os.path.join(RACINE, "lib/katex/fonts")):
    manques.append("Dossier des polices KaTeX manquant : lib/katex/fonts")

# ---------- 5b. Documents PDF ----------
pages_reelles = {}
for k, d in docs.items():
    if not existe(d["url"]):
        manques.append(f"PDF manquant : {d['url']} ({d['original']})")
        continue
    n = nb_pages_pdf(d["url"])
    pages_reelles[k] = n
    if n is not None and n != d["pages"]:
        avertissements.append(f"{d['url']} : site.json annonce {d['pages']} pages, le PDF en a {n}")

# ---------- 1, 3. Chapitres ----------
td_ids, nb_slides_total, slides_ok, slides_alertes = set(), 0, 0, 0
td_par_chap = {}
for cid, c in chapitres.items():
    if c.get("statut") != "pret":
        manques.append(f"Chapitre {c['num']} ({cid}) pas encore rédigé")
        continue
    cours = lire(f"data/chapitres/{cid}.json")["slides"]
    for i, (doc, page) in enumerate(c["slides"], 1):
        nb_slides_total += 1
        cle = f"{doc}:{page}"
        lieu = f"Chapitre {c['num']}, slide {i} ({docs[doc]['court']} p. {page})"
        if doc not in docs:
            manques.append(f"{lieu} : document « {doc} » inconnu")
            continue
        if pages_reelles.get(doc) and page > pages_reelles[doc]:
            manques.append(f"{lieu} : la page {page} n'existe pas (le PDF a {pages_reelles[doc]} pages)")
        e = cours.get(cle)
        if not e:
            manques.append(f"{lieu} : aucune explication")
            continue
        if not e.get("explication", "").strip():
            manques.append(f"{lieu} : explication vide")
            continue
        if not e.get("titre", "").strip():
            manques.append(f"{lieu} : titre manquant")
        slides_ok += 1
        if e.get("alertes"):
            slides_alertes += 1
    td = lire(f"data/td/{cid}.json")["exercices"]
    td_par_chap[cid] = td
    for t in td:
        td_ids.add(t["id"])
    fiche = lire(f"data/fiches/{cid}.json")
    for champ in ["essentiel", "definitions", "formules", "methode", "pieges", "a_apprendre", "sources"]:
        if not fiche.get(champ):
            manques.append(f"Fiche {c['num']} : rubrique « {champ} » vide")
    if len(fiche.get("essentiel", [])) != 5:
        avertissements.append(f"Fiche {c['num']} : l'essentiel a {len(fiche.get('essentiel', []))} lignes au lieu de 5")
    ent = lire(f"data/entrainement/{cid}.json")
    if len(ent.get("quiz", [])) != 10:
        manques.append(f"Quiz {c['num']} : {len(ent.get('quiz', []))} questions au lieu de 10")
    for k, q in enumerate(ent.get("quiz", []), 1):
        if not (0 <= q.get("bonne", -1) < len(q.get("choix", []))):
            manques.append(f"Quiz {c['num']}, question {k} : bonne réponse invalide")
        if not q.get("explication", "").strip():
            manques.append(f"Quiz {c['num']}, question {k} : pas d'explication")
    if not ent.get("cartes"):
        manques.append(f"Chapitre {c['num']} : aucune carte question/réponse")
    for k, q in enumerate(ent.get("cartes", []), 1):
        if not q.get("recto", "").strip() or not q.get("verso", "").strip():
            manques.append(f"Carte {c['num']}.{k} : recto ou verso vide")

# ---------- 2. Exercices de TD ----------
nb_q_td = 0
for cid, td in td_par_chap.items():
    for t in td:
        if t["doc"] not in docs:
            manques.append(f"{t['id']} : document « {t['doc']} » inconnu")
        for p in t.get("pages", []):
            if pages_reelles.get(t["doc"]) and p > pages_reelles[t["doc"]]:
                manques.append(f"{t['id']} : page {p} inexistante dans {docs[t['doc']]['url']}")
        if not t.get("questions"):
            manques.append(f"{t['id']} : aucune question")
        for q in t.get("questions", []):
            nb_q_td += 1
            if not q.get("etapes"):
                manques.append(f"{t['id']}, question {q.get('num')} : pas de correction")

# ---------- 2 bis. Examens ----------
nb_q_exam = 0
if existe("data/examens.json"):
    ex = lire("data/examens.json")
    for e in ex["exercices"]:
        for q in e["questions"]:
            nb_q_exam += 1
            if not q.get("etapes") or not q.get("resultat"):
                manques.append(f"Examen blanc, question {q['num']} : correction incomplète")
else:
    avertissements.append("Pas d'examen blanc (data/examens.json absent)")
if not site["examens"]["sujets"]:
    infos.append("Aucun sujet d'examen du professeur : seul l'examen blanc (ajout IA) est proposé.")

# ---------- 4. Liens internes et images dans tous les JSON ----------
fichiers_json = [os.path.join(dp, f) for dp, _, fs in os.walk(os.path.join(RACINE, "data")) for f in fs if f.endswith(".json")]
liens_vus = 0
for chemin in fichiers_json:
    rel = os.path.relpath(chemin, RACINE).replace("\\", "/")
    with open(chemin, encoding="utf-8") as f:
        data = json.load(f)
    for s in textes(data):
        for lien in re.findall(r"#/[A-Za-z0-9_/\-?=%.]+", s):
            liens_vus += 1
            m = re.fullmatch(r"#/(cours|fiche|quiz)/(ch\d\d)(?:/(\d+))?", lien) or re.fullmatch(r"#/cartes/(ch\d\d)/(\d+)", lien)
            if lien.startswith("#/cartes/") and m:
                cid, n = m.group(1), int(m.group(2))
                ok = cid in chapitres and existe(f"data/entrainement/{cid}.json") and 1 <= n <= len(lire(f"data/entrainement/{cid}.json")["cartes"])
            elif m:
                cid, n = m.group(2), m.group(3)
                ok = cid in chapitres and (n is None or 1 <= int(n) <= len(chapitres[cid]["slides"]))
            elif lien.startswith("#/td/"):
                ok = lien[5:] in td_ids
            else:
                ok = lien in ("#/", "#/cours", "#/td", "#/examens", "#/fiches", "#/entrainement") or lien.startswith("#/recherche")
            if not ok:
                manques.append(f"Lien cassé dans {rel} : {lien}")
        for img in re.findall(r"(?:images|documents)/[A-Za-z0-9_./\-]+\.(?:png|jpg|jpeg|svg|pdf)", s):
            if not existe(img):
                manques.append(f"Fichier introuvable cité dans {rel} : {img}")

# images et fichiers cités dans le code
for code in ["index.html", "js/app.js"]:
    txt = open(os.path.join(RACINE, code), encoding="utf-8").read()
    for img in set(re.findall(r"(?:images|lib|css)/[A-Za-z0-9_./\-]+\.(?:png|jpg|svg|css|js|mjs)", txt)):
        if not existe(img):
            manques.append(f"Fichier introuvable cité dans {code} : {img}")

# images du dossier non utilisées
dossier_img = os.path.join(RACINE, "images", "schemas")
if os.path.isdir(dossier_img):
    tout = " ".join(open(p, encoding="utf-8").read() for p in fichiers_json + [os.path.join(RACINE, "js/app.js")])
    for f in sorted(os.listdir(dossier_img)):
        if f"images/schemas/{f}" not in tout:
            avertissements.append(f"Image jamais affichée : images/schemas/{f}")

# ---------- Rapport ----------
infos.insert(0, f"{slides_ok}/{nb_slides_total} slides expliqués ; {slides_alertes} slides portent une alerte (erreur ou passage à vérifier).")
infos.insert(1, f"{nb_q_td} questions de TD et {nb_q_exam} questions d'examen blanc contrôlées ; {liens_vus} liens internes contrôlés.")
lignes = ["VÉRIFICATION DU SITE", "=" * 20, ""]
lignes += ["Résumé :"] + [f"  - {x}" for x in infos] + [""]
lignes += [f"CE QUI MANQUE ({len(manques)}) :"] + ([f"  - {x}" for x in manques] or ["  Rien : tout est présent."]) + [""]
lignes += [f"À VÉRIFIER ({len(avertissements)}) :"] + ([f"  - {x}" for x in avertissements] or ["  Rien."])
rapport = "\n".join(lignes)
with open(os.path.join(RACINE, "tests", "rapport.txt"), "w", encoding="utf-8") as f:
    f.write(rapport + "\n")
sys.stdout.reconfigure(encoding="utf-8")
print(rapport)
sys.exit(1 if manques else 0)

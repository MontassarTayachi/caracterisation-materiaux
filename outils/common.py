import json, os, sys

SITE = sys.argv[1] if len(sys.argv) > 1 else "C:/Users/ASUS/revision-site/caracterisation-materiaux"
D = os.path.join(SITE, "data")
for sub in ("chapitres", "td", "fiches", "entrainement"):
    os.makedirs(os.path.join(D, sub), exist_ok=True)


def S(titre, explication, definitions=(), formules=(), exemple=None, pieges=(), td=(), liens=(), alertes=(), ajout_ia=None):
    d = {"titre": titre, "explication": explication, "definitions": [{"terme": a, "def": b} for a, b in definitions],
         "formules": [{"tex": t, "symboles": list(s)} for t, s in formules], "pieges": list(pieges), "td": list(td), "liens": list(liens)}
    if exemple: d["exemple"] = exemple
    if alertes: d["alertes"] = list(alertes)
    if ajout_ia: d["ajout_ia"] = ajout_ia
    return d


def EX(enonce, etapes, resultat, source):
    return {"enonce": enonce, "etapes": list(etapes), "resultat": resultat, "source": source}


def Q(q, choix, bonne, explication):
    return {"q": q, "choix": choix, "bonne": bonne, "explication": explication}


def write(cid, slides, td, fiche, quiz, cartes, expected_keys=None):
    if expected_keys:
        miss = [k for k in expected_keys if k not in slides]
        extra = [k for k in slides if k not in expected_keys]
        assert not miss and not extra, (miss, extra)
    assert len(quiz) == 10, len(quiz)
    for q in quiz: assert 0 <= q["bonne"] < len(q["choix"])
    def dump(path, obj):
        with open(os.path.join(D, path), "w", encoding="utf-8") as f:
            json.dump(obj, f, ensure_ascii=False, indent=1)
    dump(f"chapitres/{cid}.json", {"chapitre": cid, "slides": slides})
    dump(f"td/{cid}.json", td)
    dump(f"fiches/{cid}.json", fiche)
    dump(f"entrainement/{cid}.json", {"quiz": quiz, "cartes": [{"recto": a, "verso": b} for a, b in cartes]})
    print(cid, "OK :", len(slides), "slides,", sum(len(x["questions"]) for x in td["exercices"]), "questions de TD,", len(quiz), "quiz,", len(cartes), "cartes")


def keys(doc, pages):
    return [f"{doc}:{p}" for p in pages]

# Site de révision : Caractérisation des matériaux (M1 SGM)

Site de révision personnel. Il marche en ligne (GitHub Pages) ou sur votre PC, **sans Internet**.

## Ouvrir le site

**En ligne** : https://montassartayachi.github.io/caracterisation-materiaux/

**Sur le PC, sans Internet** :

1. Double-cliquez sur **`lancer.bat`**.
2. Une fenêtre noire s'ouvre, puis le navigateur affiche le site à l'adresse `http://127.0.0.1:8000/`.
3. **Laissez la fenêtre noire ouverte** pendant la révision. Fermez-la pour arrêter le site.

Le site n'est visible que depuis votre PC (adresse 127.0.0.1) : personne d'autre sur le réseau ne peut l'ouvrir.

Si le navigateur affiche « impossible d'accéder au site », attendez deux secondes et rechargez la page.
Il faut que Python soit installé (c'est le cas sur ce PC).

## Ce qu'il y a dans le site

| Page | Contenu |
|---|---|
| **Accueil** | Plan en 8 chapitres, ordre conseillé, priorités d'examen, votre progression, carte des liens entre les cours, erreurs repérées dans les documents. |
| **Cours** | Les slides **originaux** du professeur. Cliquez sur un slide : à côté s'affichent l'explication simple, les définitions et formules, un exemple résolu, les pièges et les TD liés. Flèches ← → du clavier pour changer de slide. |
| **TD** | L'énoncé original, puis la correction cachée derrière « Voir la correction » : cherchez d'abord ! |
| **Examens** | Notions les plus demandées, types d'exercices, et un **examen blanc** avec corrections. |
| **Fiches** | Une fiche par chapitre (l'essentiel, définitions, formules, schémas, méthode, pièges, à apprendre). Bouton « Imprimer / enregistrer en PDF ». |
| **Entraînement** | Quiz de 10 questions par chapitre et cartes question/réponse. |
| **Recherche** | Case en haut à droite : un mot, une formule ou une notion (ex. « bragg », « auger », « scherrer »). |

Votre progression (slides vus, corrections ouvertes, scores) est gardée dans le navigateur. Elle disparaît si vous effacez les données du navigateur.

## Qui a écrit quoi ?

- **Les slides et les énoncés** sont ceux du professeur. Ils font foi.
- **Les explications, exemples, corrections, quiz, fiches et schémas** ont été écrits par une IA (Claude) à partir de ces documents.
  - Badge violet **« ajout IA »** : contenu qui ne vient pas du cours.
  - **« correction proposée par IA, à vérifier »** : aucun corrigé du professeur n'était dans le dossier (sauf l'exercice des indices de Miller, corrigé dans le cours RX).
  - Les calculs ont été refaits avec du code Python.
- Encadré jaune ⚠️ : erreur probable du document, ou passage à vérifier. Rien n'a été corrigé en silence.

## À vérifier de votre côté

1. **Les erreurs probables des documents** (liste complète sur la page d'accueil), à confirmer avec le professeur. Par exemple :
   - TD1, question 2.3 : il manque une racine carrée dans la masse relativiste ;
   - Chap 2, slide 14 : 1 eV ≈ 11 605 K (et non 11 400 K) ;
   - Chap 2, slide 18 : 1240 (et non 12400) si λ est en nm ;
   - MEB, slide 33 : la phrase sur la taille de la poire d'interaction semble inversée.
2. **Positions des pics** lues à l'œil sur les spectres des TD (EDX, Auger, XPS) : comparez avec votre exemplaire imprimé.
3. **L'examen blanc** a été inventé par l'IA dans le style des TD : ce n'est **pas** un sujet du professeur.

## Limites

- **Pas d'annales** dans votre dossier : les priorités d'examen sont déduites des TD et des questions posées dans les slides.
- **Sujets annoncés mais absents des documents** : AFM/STM, SIMS, MET. Ils ne sont pas traités.
- Les slides **animés** (vidéos) apparaissent comme des images fixes.
- Le chapitre 1 (rappels) n'a pas de PDF à lui : il utilise les slides 4 à 13 et 17 à 19 du Chap 2.

## Ajouter un sujet d'examen plus tard

Copiez le PDF dans `documents/examens/`, puis demandez à Claude de l'ajouter à la page Examens avec une correction.

## Vérifier que le site est complet

Dans un terminal ouvert dans ce dossier :

```
python tests\verifier_site.py
```

Le test contrôle que chaque slide a une explication, que chaque exercice a une correction, que chaque quiz a 10 questions, et que tous les liens, PDF et images existent. Le résultat est aussi écrit dans `tests\rapport.txt`.

Test facultatif dans le navigateur (le site doit être lancé avec `lancer.bat`) :

```
node tests\test_navigateur.mjs http://127.0.0.1:8000/ tests\captures accueil cours/ch04/33 td/meb-ex1
```

## Organisation des fichiers

```
index.html, css/, js/      le site (HTML, CSS et JavaScript simples, sans outil de construction)
data/                      tout le contenu, en JSON (un fichier par chapitre pour le cours, les TD, les fiches, l'entraînement)
documents/cours, td/       copies des PDF originaux (vos fichiers d'origine n'ont pas été touchés)
images/schemas/            schémas dessinés avec Python
lib/pdfjs, lib/katex       pdf.js (affichage des PDF) et KaTeX (formules), copiés localement
tests/                     vérification du site
outils/                    scripts Python qui ont produit le contenu de data/ (avec les calculs vérifiés)
lancer.bat                 démarre le site sur 127.0.0.1:8000
```

## Droits

Les slides, les énoncés de TD et les PDF du dossier `documents/` appartiennent à leur auteur (le professeur) et à l'école. Ils sont reproduits ici uniquement pour la révision. Les explications, corrections, quiz, fiches et schémas sont des ajouts produits avec une IA, à vérifier.

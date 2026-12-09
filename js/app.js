// Application de révision : routeur par "#/..." et rendu des pages.
import { esc, md, ul, renderMath, loadJSON, norm, progress } from "./util.js";
import { renderPage, lazyThumb } from "./pdfview.js";

const app = document.getElementById("app");
let SITE = null;

/* ---------- données ---------- */
const chapById = (id) => SITE.chapitres.find((c) => c.id === id);
const docUrl = (docId) => SITE.documents[docId].url;
const slideKey = (s) => `${s[0]}:${s[1]}`;
const slideLabel = (s) => `${SITE.documents[s[0]].court}, slide ${s[1]}`;
const ready = (c) => c.statut === "pret";

async function chapData(id) {
  const [cours, td, fiche, ent] = await Promise.all([
    loadJSON(`data/chapitres/${id}.json`),
    loadJSON(`data/td/${id}.json`),
    loadJSON(`data/fiches/${id}.json`),
    loadJSON(`data/entrainement/${id}.json`),
  ]);
  return { cours, td, fiche, ent };
}

async function allTD() {
  const out = [];
  for (const c of SITE.chapitres.filter(ready)) {
    const td = await loadJSON(`data/td/${c.id}.json`);
    for (const ex of td.exercices) out.push({ ...ex, chapitre: c.id });
  }
  return out;
}

function sourceBadge(src) {
  const s = norm(src);
  if (s.includes("ajout ia")) return `<span class="badge ia">ajout IA</span>`;
  // énoncé tiré du cours ou d'un TD, mais réponse rédigée par l'IA : on affiche les deux badges
  const parIA = /proposee par ia|verification ajout ia|par ia/.test(s) ? ` <span class="badge ia">réponse IA, à vérifier</span>` : "";
  if (s.startsWith("td")) return `<span class="badge">TD</span>${parIA}`;
  return `<span class="badge cours">cours</span>${parIA}`;
}

function setView(html) {
  app.innerHTML = html;
  renderMath(app);
  app.focus({ preventScroll: true });
}

function activeNav(name) {
  document.querySelectorAll(".mainnav a").forEach((a) => a.classList.toggle("active", a.dataset.nav === name));
}

/* ---------- ACCUEIL ---------- */
async function pageAccueil() {
  activeNav("accueil");
  const chaps = SITE.chapitres.map((c) => {
    const n = c.slides.length;
    const seen = progress.slidesSeen(c.id);
    const pct = n ? Math.round((100 * seen) / n) : 0;
    const q = progress.quiz(c.id);
    return `<div class="card chapcard ${ready(c) ? "" : "disabled"}">
      <h3>${c.num}. ${esc(c.titre)}</h3>
      <p>${md(c.resume)}</p>
      <p class="meta">${n} slides · sources : ${esc(c.sources)}</p>
      ${ready(c)
        ? `<div class="progress" title="${seen}/${n} slides vus"><span style="width:${pct}%"></span></div>
           <p class="meta">${seen}/${n} slides vus${q !== undefined ? ` · meilleur quiz : ${q}/10` : ""}</p>
           <div class="btnrow"><a class="btn" href="#/cours/${c.id}">Cours</a>
           <a class="btn secondary" href="#/fiche/${c.id}">Fiche</a>
           <a class="btn secondary" href="#/quiz/${c.id}">Quiz</a></div>`
        : `<span class="badge todo">à venir</span>`}
    </div>`;
  }).join("");
  const prio = SITE.priorites.map((p) =>
    `<tr><td>${"★".repeat(p.niveau)}${"☆".repeat(3 - p.niveau)}</td><td>${md(p.notion)}</td><td>${md(p.ou)}</td><td>${esc(p.difficulte)}</td><td>${p.chapitres.map((c) => `<a href="#/cours/${c}">${chapById(c).num}</a>`).join(", ")}</td></tr>`).join("");
  const err = SITE.erreurs.map((e) => `<li>${md(e)}</li>`).join("");
  setView(`
    <h1>Caractérisation des matériaux <span class="src">(M1 SGM, M. Chérif)</span></h1>
    <div class="card">
      <h2 style="margin-top:0">Comment utiliser ce site</h2>
      <ol>
        <li><strong>Cours</strong> : ouvrez un chapitre, cliquez sur un slide. L'explication s'ouvre à côté. Flèches ← → du clavier pour avancer.</li>
        <li><strong>TD</strong> : cherchez d'abord seul, puis cliquez sur « Voir la correction ».</li>
        <li><strong>Fiches</strong> : à relire avant l'examen, imprimables.</li>
        <li><strong>Entraînement</strong> : quiz de 10 questions et cartes question/réponse.</li>
      </ol>
      <p class="src">Légende : <span class="badge cours">cours</span> vient des documents du professeur ·
      <span class="badge ia">ajout IA</span> explication ou exemple ajouté, à vérifier ·
      <span class="badge">TD</span> vient d'un TD.</p>
    </div>
    <h2>Plan de la matière (ordre conseillé)</h2>
    <img src="images/schemas/carte_des_cours.png" alt="Carte des liens entre les chapitres" style="max-width:100%;background:#fff;border:1px solid var(--line);border-radius:10px">
    <div class="grid" style="margin-top:1rem">${chaps}</div>
    <h2>Priorités d'examen</h2>
    <div class="alert">Aucun sujet d'examen dans le dossier : ces priorités sont déduites des TD et des questions posées dans les slides.</div>
    <table><thead><tr><th>Priorité</th><th>Notion</th><th>Où elle revient</th><th>Difficulté</th><th>Chapitre</th></tr></thead><tbody>${prio}</tbody></table>
    <h2>Erreurs probables repérées dans les documents</h2>
    <div class="card"><ul>${err}</ul><p class="src">Signalées, pas corrigées en silence : à confirmer avec le professeur.</p></div>
    <p class="noprint"><button class="btn secondary" id="resetProg">Remettre la progression à zéro</button></p>
  `);
  document.getElementById("resetProg").onclick = () => {
    if (confirm("Effacer toute votre progression (slides vus, quiz, cartes) ?")) { progress.reset(); pageAccueil(); }
  };
}

/* ---------- COURS : liste des chapitres ---------- */
function pageCoursIndex() {
  activeNav("cours");
  setView(`<h1>Cours</h1><div class="grid">${SITE.chapitres.map((c) => `
    <div class="card chapcard ${ready(c) ? "" : "disabled"}">
      <h3>${c.num}. ${esc(c.titre)}</h3><p class="meta">${c.slides.length} slides · ${esc(c.sources)}</p>
      ${ready(c) ? `<a class="btn" href="#/cours/${c.id}">Ouvrir</a>` : `<span class="badge todo">à venir</span>`}
    </div>`).join("")}</div>`);
}

/* ---------- COURS : miniatures d'un chapitre ---------- */
function pageChapitre(id) {
  activeNav("cours");
  const c = chapById(id);
  if (!c) return notFound();
  if (!ready(c)) return setView(`<h1>${esc(c.titre)}</h1><p>Ce chapitre n'est pas encore prêt.</p>`);
  setView(`
    <p><a href="#/cours">← Tous les chapitres</a></p>
    <h1>${c.num}. ${esc(c.titre)}</h1>
    <p>${md(c.resume)}</p>
    ${c.note ? `<div class="alert">${md(c.note)}</div>` : ""}
    <p class="src">Cliquez sur un slide pour l'ouvrir en grand avec son explication.</p>
    <div class="thumbs">${c.slides.map((s, i) => `
      <div class="thumb ${progress.isSlideSeen(id, i) ? "seen" : ""}" tabindex="0" data-i="${i}" role="button" aria-label="Ouvrir ${esc(slideLabel(s))}">
        <canvas></canvas><div>${i + 1}. ${esc(slideLabel(s))}</div>
      </div>`).join("")}</div>`);
  app.querySelectorAll(".thumb").forEach((el) => {
    const s = c.slides[+el.dataset.i];
    lazyThumb(el.querySelector("canvas"), docUrl(s[0]), s[1], 220);
    const go = () => { location.hash = `#/cours/${id}/${+el.dataset.i + 1}`; };
    el.onclick = go;
    el.onkeydown = (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); go(); } };
  });
}

/* ---------- COURS : un slide en grand + panneau d'explication ---------- */
async function pageSlide(id, n) {
  activeNav("cours");
  const c = chapById(id);
  if (!c || !ready(c)) return notFound();
  const i = Math.min(Math.max(n - 1, 0), c.slides.length - 1);
  const s = c.slides[i];
  const { cours } = await chapData(id);
  const tds = await allTD();
  const e = cours.slides[slideKey(s)];
  progress.markSlide(id, i);

  let panel;
  if (!e) {
    panel = `<div class="alert">Explication manquante pour ce slide.</div>`;
  } else {
    const formules = (e.formules || []).map((f) => `
      <div class="formule"><div class="tex">$$${f.tex}$$</div>${ul(f.symboles)}</div>`).join("");
    const defs = (e.definitions || []).map((d) => `<li><strong>${md(d.terme)}</strong> : ${md(d.def)}</li>`).join("");
    const ex = e.exemple;
    const exemple = ex ? `
      <section><h3>Exemple résolu ${sourceBadge(ex.source)}</h3>
        <p>${md(ex.enonce)}</p><ol class="steps">${ex.etapes.map((t) => `<li>${md(t)}</li>`).join("")}</ol>
        ${ex.resultat ? `<p><strong>Résultat :</strong> ${md(ex.resultat)}</p>` : ""}
        <p class="src">Source : ${md(ex.source)}</p></section>` : "";
    const tdLinks = (e.td || []).map((tid) => {
      const t = tds.find((x) => x.id === tid);
      return t ? `<li><a href="#/td/${tid}">${esc(t.titre)}</a></li>` : `<li>${esc(tid)} (à venir)</li>`;
    }).join("");
    panel = `
      <h2>${esc(e.titre)}</h2>
      <p class="src">${esc(slideLabel(s))} · fichier original : ${esc(SITE.documents[s[0]].original)}</p>
      ${(e.alertes || []).map((a) => `<div class="alert">⚠️ ${md(a)}</div>`).join("")}
      <section><h3>Explication simple</h3><p>${md(e.explication)}</p>
        ${e.ajout_ia ? `<div class="iabox"><span class="badge ia">ajout IA</span> ${md(e.ajout_ia)}</div>` : ""}</section>
      ${defs ? `<section><h3>Définitions</h3><ul>${defs}</ul></section>` : ""}
      ${formules ? `<section><h3>Formules</h3>${formules}</section>` : ""}
      ${exemple}
      ${e.pieges?.length ? `<section><h3>Pièges à éviter</h3>${ul(e.pieges)}</section>` : ""}
      ${tdLinks ? `<section><h3>Exercices de TD liés</h3><ul>${tdLinks}</ul></section>` : ""}
      ${e.liens?.length ? `<section><h3>Liens avec d'autres chapitres</h3>${ul(e.liens)}</section>` : ""}`;
  }

  setView(`
    <p><a href="#/cours/${id}">← Miniatures du chapitre ${c.num}</a></p>
    <div class="slideview">
      <div class="slidebox">
        <canvas id="bigslide" aria-label="${esc(slideLabel(s))}"></canvas>
        <div class="slidenav">
          <button class="btn secondary" id="prev" ${i === 0 ? "disabled" : ""}>← Précédent</button>
          <span>${i + 1} / ${c.slides.length}</span>
          <button class="btn secondary" id="next" ${i === c.slides.length - 1 ? "disabled" : ""}>Suivant →</button>
        </div>
        <p class="kbdhint">Astuce : flèches ← et → du clavier.</p>
      </div>
      <aside class="panel">${panel}</aside>
    </div>`);
  const canvas = document.getElementById("bigslide");
  renderPage(docUrl(s[0]), s[1], canvas, Math.min(canvas.parentElement.clientWidth - 12, 1100))
    .catch((err) => canvas.replaceWith(Object.assign(document.createElement("p"), { className: "alert", textContent: "Impossible d'afficher ce slide : " + err.message })));
  const go = (k) => { location.hash = `#/cours/${id}/${k + 1}`; };
  document.getElementById("prev").onclick = () => i > 0 && go(i - 1);
  document.getElementById("next").onclick = () => i < c.slides.length - 1 && go(i + 1);
  keyHandler = (ev) => {
    if (ev.target.matches("input, textarea")) return;
    if (ev.key === "ArrowLeft" && i > 0) go(i - 1);
    if (ev.key === "ArrowRight" && i < c.slides.length - 1) go(i + 1);
  };
}
let keyHandler = null;
document.addEventListener("keydown", (ev) => keyHandler && keyHandler(ev));

/* ---------- TD ---------- */
async function pageTDIndex() {
  activeNav("td");
  const tds = await allTD();
  const parChap = SITE.chapitres.map((c) => {
    const list = tds.filter((t) => t.chapitre === c.id);
    if (!ready(c)) return `<div class="card disabled"><h3>${c.num}. ${esc(c.titre)}</h3><span class="badge todo">à venir</span></div>`;
    return `<div class="card"><h3>${c.num}. ${esc(c.titre)}</h3>${list.length ? `<ul>${list.map((t) =>
      `<li><a href="#/td/${t.id}">${esc(t.titre)}</a> ${progress.tdSeen(t.id) ? `<span class="badge ok">correction vue</span>` : ""}</li>`).join("")}</ul>` : "<p>Pas de TD pour ce chapitre.</p>"}</div>`;
  }).join("");
  setView(`<h1>Travaux dirigés</h1>
    <div class="alert">Aucun corrigé du professeur n'était dans le dossier. Toutes les corrections sont des « corrections proposées par IA, à vérifier ». Les calculs ont été refaits avec du code.</div>${parChap}`);
}

async function pageTD(tid) {
  activeNav("td");
  const tds = await allTD();
  const t = tds.find((x) => x.id === tid);
  if (!t) return notFound();
  const doc = SITE.documents[t.doc];
  const questions = t.questions.map((q, k) => `
    <div class="question">
      <h3>Question ${esc(q.num)}</h3><p>${md(q.texte)}</p>
      <button class="btn secondary" data-q="${k}">Voir la correction</button>
      <div class="correction" id="corr${k}" hidden>
        <p><span class="badge ${t.corrige_prof ? "ok" : "ia"}">${t.corrige_prof ? "corrigé du professeur" : "correction proposée par IA, à vérifier"}</span></p>
        <ol class="steps">${q.etapes.map((x) => `<li>${md(x)}</li>`).join("")}</ol>
        ${q.resultat ? `<p><strong>Résultat :</strong> ${md(q.resultat)}</p>` : ""}
        ${q.verif ? `<p class="src">Vérification : ${md(q.verif)}</p>` : ""}
      </div>
    </div>`).join("");
  setView(`
    <p><a href="#/td">← Tous les TD</a></p>
    <h1>${esc(t.titre)}</h1>
    <p class="src">Fichier original : ${esc(doc.original)} · page(s) ${t.pages.join(", ")} · chapitre <a href="#/cours/${t.chapitre}">${chapById(t.chapitre).num}</a></p>
    ${(t.alertes || []).map((a) => `<div class="alert">⚠️ ${md(a)}</div>`).join("")}
    <div class="card enonce"><h2 style="margin-top:0">Énoncé original</h2>
      ${t.pages.map((p) => `<canvas data-page="${p}"></canvas>`).join("")}
      ${t.enonce_texte ? `<details><summary>Transcription du texte</summary><p>${md(t.enonce_texte)}</p></details>` : ""}
    </div>
    <div class="card"><h2 style="margin-top:0">Questions et corrections</h2>
      <p class="src">Cherchez d'abord seul, puis ouvrez la correction.</p>${questions}
      ${t.slides_lies?.length ? `<h3>Slides du cours liés</h3>${ul(t.slides_lies)}` : ""}
    </div>`);
  app.querySelectorAll(".enonce canvas").forEach((cv) => {
    renderPage(doc.url, +cv.dataset.page, cv, Math.min(app.clientWidth - 80, 900)).catch((e) => { cv.replaceWith(`Page illisible : ${e.message}`); });
  });
  app.querySelectorAll("button[data-q]").forEach((b) => {
    b.onclick = () => {
      const box = document.getElementById("corr" + b.dataset.q);
      box.hidden = !box.hidden;
      b.textContent = box.hidden ? "Voir la correction" : "Cacher la correction";
      progress.markTD(t.id);
    };
  });
}

/* ---------- EXAMENS ---------- */
async function pageExamens() {
  activeNav("examens");
  const ex = SITE.examens;
  let blanc = null;
  try { blanc = await loadJSON("data/examens.json"); } catch (e) { blanc = null; }
  let html = "";
  if (blanc) {
    html = blanc.exercices.map((e) => `<div class="card" id="${e.id}"><h3>${esc(e.titre)}</h3>
      <p class="src">Chapitre(s) : ${e.chapitres.map((c) => `<a href="#/cours/${c}">${chapById(c).num}</a>`).join(", ")}</p>
      ${e.questions.map((q) => { const k = e.id + "-" + q.num.replace(/\W/g, ""); return `
      <div class="question"><h4>Question ${esc(q.num)}</h4><p>${md(q.texte)}</p>
        <button class="btn secondary" data-q="${k}">Voir la correction</button>
        <div class="correction" id="corr${k}" hidden>
          <p><span class="badge ia">correction proposée par IA, à vérifier</span></p>
          <ol class="steps">${q.etapes.map((x) => `<li>${md(x)}</li>`).join("")}</ol>
          <p><strong>Résultat :</strong> ${md(q.resultat)}</p>
          ${q.lien ? `<p class="src">Revoir le cours : <a href="${q.lien}">${q.lien.replace("#/cours/", "chapitre ").replace("/", ", slide ")}</a></p>` : ""}
        </div></div>`; }).join("")}</div>`).join("");
    html = `<h2>${esc(blanc.titre)} <span class="badge ia">ajout IA</span></h2><div class="alert">${md(blanc.avertissement)}</div>${html}`;
  }
  setView(`<h1>Examens</h1>
    ${ex.sujets.length ? "" : `<div class="alert">${md(ex.message)}</div>`}
    <h2>Notions les plus demandées (d'après les TD et les slides)</h2>
    <ol>${SITE.priorites.filter((p) => p.niveau === 3).map((p) => `<li>${md(p.notion)} <span class="src">(${md(p.ou)})</span></li>`).join("")}</ol>
    <h2>Types d'exercices à préparer</h2>${ul(ex.types)}
    ${html}
    <h2>Ajouter un sujet plus tard</h2><p>${md(ex.ajout)}</p>`);
  app.querySelectorAll("button[data-q]").forEach((b) => {
    b.onclick = () => {
      const box = document.getElementById("corr" + b.dataset.q);
      box.hidden = !box.hidden;
      b.textContent = box.hidden ? "Voir la correction" : "Cacher la correction";
    };
  });
}

/* ---------- FICHES ---------- */
function pageFichesIndex() {
  activeNav("fiches");
  setView(`<h1>Fiches de révision</h1><div class="grid">${SITE.chapitres.map((c) => `
    <div class="card chapcard ${ready(c) ? "" : "disabled"}"><h3>${c.num}. ${esc(c.titre)}</h3>
    ${ready(c) ? `<a class="btn" href="#/fiche/${c.id}">Lire la fiche</a>` : `<span class="badge todo">à venir</span>`}</div>`).join("")}</div>`);
}

async function pageFiche(id) {
  activeNav("fiches");
  const c = chapById(id);
  if (!c || !ready(c)) return notFound();
  const { fiche: f } = await chapData(id);
  let schemas = [];
  try { schemas = (await loadJSON("data/schemas.json"))[id] || []; } catch (e) { schemas = []; }
  const formules = f.formules.map((x) => `<div class="formule"><div class="tex">$$${x.tex}$$</div>${ul(x.symboles)}</div>`).join("");
  setView(`
    <div class="btnrow noprint"><a href="#/fiches">← Toutes les fiches</a>
      <button class="btn" onclick="window.print()">Imprimer / enregistrer en PDF</button></div>
    <div class="card">
      <h1>Fiche ${c.num} : ${esc(c.titre)}</h1>
      <h2>L'essentiel en 5 lignes</h2><ol>${f.essentiel.map((x) => `<li>${md(x)}</li>`).join("")}</ol>
      <h2>Définitions</h2><ul>${f.definitions.map((d) => `<li><strong>${md(d.terme)}</strong> : ${md(d.def)}</li>`).join("")}</ul>
      <h2>Formules</h2>${formules}
      ${schemas.length ? `<h2>Schémas <span class="badge ia">ajout IA</span></h2>${schemas.map((x) => `<figure class="schema"><img src="${x.img}" alt="${esc(x.legende)}" style="max-width:100%;background:#fff"><figcaption class="src">${md(x.legende)}</figcaption></figure>`).join("")}` : ""}
      <h2>Méthode type</h2><ol>${f.methode.map((x) => `<li>${md(x)}</li>`).join("")}</ol>
      <h2>Pièges</h2>${ul(f.pieges)}
      <h2>🎯 À apprendre pour l'examen</h2>${ul(f.a_apprendre)}
      <p class="src">Sources : ${md(f.sources)}</p>
    </div>`);
}

/* ---------- ENTRAÎNEMENT ---------- */
function pageEntrainement() {
  activeNav("entrainement");
  setView(`<h1>Entraînement</h1><div class="grid">${SITE.chapitres.map((c) => `
    <div class="card chapcard ${ready(c) ? "" : "disabled"}"><h3>${c.num}. ${esc(c.titre)}</h3>
    ${ready(c) ? `<div class="btnrow"><a class="btn" href="#/quiz/${c.id}">Quiz (10 questions)</a><a class="btn secondary" href="#/cartes/${c.id}">Cartes</a></div>
    ${progress.quiz(c.id) !== undefined ? `<p class="meta">Meilleur score : ${progress.quiz(c.id)}/10</p>` : ""}` : `<span class="badge todo">à venir</span>`}</div>`).join("")}</div>`);
}

async function pageQuiz(id) {
  activeNav("entrainement");
  const c = chapById(id);
  if (!c || !ready(c)) return notFound();
  const { ent } = await chapData(id);
  setView(`<p><a href="#/entrainement">← Entraînement</a></p><h1>Quiz : ${esc(c.titre)}</h1>
    <form id="quiz">${ent.quiz.map((q, k) => `
      <div class="quizq card"><p><strong>${k + 1}.</strong> ${md(q.q)}</p>
        ${q.choix.map((ch, j) => `<label><input type="radio" name="q${k}" value="${j}"> ${md(ch)}</label>`).join("")}
        <p class="expl" hidden>${md(q.explication)}</p></div>`).join("")}
      <div class="btnrow"><button class="btn" type="submit">Corriger</button><span id="score"></span></div>
    </form>`);
  document.getElementById("quiz").onsubmit = (ev) => {
    ev.preventDefault();
    let score = 0;
    ent.quiz.forEach((q, k) => {
      const box = app.querySelectorAll(".quizq")[k];
      const chosen = box.querySelector(`input[name=q${k}]:checked`);
      box.querySelectorAll("label").forEach((l, j) => {
        l.classList.toggle("good", j === q.bonne);
        l.classList.toggle("bad", chosen && +chosen.value === j && j !== q.bonne);
      });
      if (chosen && +chosen.value === q.bonne) score++;
      box.querySelector(".expl").hidden = false;
    });
    progress.setQuiz(id, score);
    document.getElementById("score").textContent = `Score : ${score}/10`;
  };
}

async function pageCartes(id, n = 1) {
  activeNav("entrainement");
  const c = chapById(id);
  if (!c || !ready(c)) return notFound();
  const { ent } = await chapData(id);
  const cards = ent.cartes;
  const i = Math.min(Math.max(n - 1, 0), cards.length - 1);
  const known = progress.cards(id);
  const nKnown = Object.values(known).filter(Boolean).length;
  setView(`<p><a href="#/entrainement">← Entraînement</a></p><h1>Cartes : ${esc(c.titre)}</h1>
    <p class="src">Carte ${i + 1} / ${cards.length} · ${nKnown} marquée(s) « je sais ». Cliquez sur la carte pour la retourner.</p>
    <div class="flashcard" id="fc" tabindex="0">${md(cards[i].recto)}</div>
    <div class="btnrow">
      <button class="btn secondary" id="cprev" ${i === 0 ? "disabled" : ""}>← Précédente</button>
      <button class="btn secondary" id="ko">À revoir</button><button class="btn" id="ok">Je sais</button>
      <button class="btn secondary" id="cnext" ${i === cards.length - 1 ? "disabled" : ""}>Suivante →</button>
      ${known[i] === true ? `<span class="badge ok">je sais</span>` : known[i] === false ? `<span class="badge warn">à revoir</span>` : ""}
    </div>`);
  const fc = document.getElementById("fc");
  let back = false;
  const flip = () => { back = !back; fc.innerHTML = md(back ? cards[i].verso : cards[i].recto); fc.classList.toggle("back", back); renderMath(fc); };
  fc.onclick = flip;
  fc.onkeydown = (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); flip(); } };
  const go = (k) => { location.hash = `#/cartes/${id}/${k + 1}`; };
  document.getElementById("cprev").onclick = () => go(i - 1);
  document.getElementById("cnext").onclick = () => go(i + 1);
  document.getElementById("ok").onclick = () => { progress.setCard(id, i, true); i < cards.length - 1 ? go(i + 1) : pageCartes(id, i + 1); };
  document.getElementById("ko").onclick = () => { progress.setCard(id, i, false); i < cards.length - 1 ? go(i + 1) : pageCartes(id, i + 1); };
  keyHandler = (ev) => {
    if (ev.key === "ArrowLeft" && i > 0) go(i - 1);
    if (ev.key === "ArrowRight" && i < cards.length - 1) go(i + 1);
  };
}

/* ---------- RECHERCHE ---------- */
async function buildIndex() {
  const idx = [];
  const add = (titre, texte, href, type) => idx.push({ titre, texte, href, type, n: norm(titre + " " + texte) });
  for (const c of SITE.chapitres.filter(ready)) {
    const { cours, td, fiche, ent } = await chapData(c.id);
    c.slides.forEach((s, i) => {
      const e = cours.slides[slideKey(s)];
      if (!e) return;
      const txt = [e.explication, e.ajout_ia, ...(e.definitions || []).map((d) => d.terme + " " + d.def),
        ...(e.formules || []).map((f) => f.tex + " " + (f.symboles || []).join(" ")),
        e.exemple ? e.exemple.enonce + " " + e.exemple.etapes.join(" ") : "", ...(e.pieges || [])].join(" ");
      add(`${e.titre} (${slideLabel(s)})`, txt, `#/cours/${c.id}/${i + 1}`, "Slide");
    });
    for (const t of td.exercices) add(t.titre, t.enonce_texte + " " + t.questions.map((q) => q.texte + " " + q.etapes.join(" ")).join(" "), `#/td/${t.id}`, "TD");
    add(`Fiche ${c.num} : ${c.titre}`, [...fiche.essentiel, ...fiche.definitions.map((d) => d.terme + " " + d.def), ...fiche.formules.map((f) => f.tex), ...fiche.pieges, ...fiche.methode].join(" "), `#/fiche/${c.id}`, "Fiche");
    ent.quiz.forEach((q, k) => add(`Quiz ${c.num}, question ${k + 1}`, q.q + " " + q.choix.join(" ") + " " + q.explication, `#/quiz/${c.id}`, "Quiz"));
    ent.cartes.forEach((q, k) => add(`Carte ${c.num}.${k + 1}`, q.recto + " " + q.verso, `#/cartes/${c.id}/${k + 1}`, "Carte"));
  }
  try {
    const blanc = await loadJSON("data/examens.json");
    for (const e of blanc.exercices) add(`Examen blanc : ${e.titre}`, e.questions.map((q) => q.texte + " " + q.etapes.join(" ") + " " + q.resultat).join(" "), "#/examens", "Examen");
  } catch (e) { /* pas d'examen blanc */ }
  return idx;
}
let INDEX = null;

async function pageRecherche(q) {
  activeNav("");
  document.getElementById("searchInput").value = q;
  INDEX ??= await buildIndex();
  const words = norm(q).split(/\s+/).filter(Boolean);
  const res = words.length ? INDEX.filter((r) => words.every((w) => r.n.includes(w))) : [];
  const snip = (r) => {
    // extrait en texte brut : sans gras markdown ni délimiteurs $ (une formule coupée s'afficherait mal)
    const t = r.texte.replace(/\*\*/g, "").replace(/\$/g, "").replace(/\\(?:text|mathrm|mathbf)\{([^}]*)\}/g, "$1").replace(/\s+/g, " ");
    const pos = norm(t).indexOf(words[0]);
    const part = t.slice(Math.max(0, pos - 80), pos + 160);
    let h = esc(part);
    for (const w of words) h = h.replace(new RegExp(`(${w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")})`, "gi"), "<mark>$1</mark>");
    return (pos > 80 ? "…" : "") + h + "…";
  };
  setView(`<h1>Recherche : « ${esc(q)} »</h1><p class="src">${res.length} résultat(s). La recherche ignore les accents et les majuscules.</p>
    ${res.map((r) => `<div class="result"><span class="badge">${r.type}</span> <a href="${r.href}">${esc(r.titre)}</a><div class="src">${snip(r)}</div></div>`).join("")}`);
}

function notFound() { setView(`<h1>Page introuvable</h1><p><a href="#/">Retour à l'accueil</a></p>`); }

/* ---------- routeur ---------- */
async function route() {
  keyHandler = null;
  const h = decodeURIComponent(location.hash.replace(/^#\/?/, ""));
  const [path, query] = h.split("?");
  const p = path.split("/").filter(Boolean);
  try {
    if (!p.length) return await pageAccueil();
    switch (p[0]) {
      case "cours": return p[2] ? await pageSlide(p[1], +p[2]) : p[1] ? pageChapitre(p[1]) : pageCoursIndex();
      case "td": return p[1] ? await pageTD(p[1]) : await pageTDIndex();
      case "examens": return pageExamens();
      case "fiches": return pageFichesIndex();
      case "fiche": return await pageFiche(p[1]);
      case "entrainement": return pageEntrainement();
      case "quiz": return await pageQuiz(p[1]);
      case "cartes": return await pageCartes(p[1], +(p[2] || 1));
      case "recherche": return await pageRecherche(new URLSearchParams(query).get("q") || "");
      default: return notFound();
    }
  } catch (e) {
    console.error(e);
    setView(`<div class="alert">Erreur : ${esc(e.message)}</div>`);
  }
}

document.getElementById("searchForm").onsubmit = (e) => {
  e.preventDefault();
  location.hash = `#/recherche?q=${encodeURIComponent(document.getElementById("searchInput").value)}`;
};

async function start() {
  if (location.protocol === "file:") {
    app.innerHTML = `<div class="alert">Ouvrez le site avec <strong>lancer.bat</strong> (double-clic), pas en ouvrant index.html directement.</div>`;
    return;
  }
  SITE = await loadJSON("data/site.json");
  window.addEventListener("hashchange", route);
  route();
}
// KaTeX est chargé en "defer" : on attend que la page soit prête.
if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();

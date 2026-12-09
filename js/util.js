// Petites fonctions utiles partagées par toutes les pages.

/** Échappe le texte pour l'insérer sans risque dans du HTML. */
export function esc(s) {
  return String(s ?? "")
    .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
}

/**
 * Mise en forme minimale du texte de contenu :
 * **gras**, retours à la ligne, et liens internes [texte](#/route).
 * Les formules $...$ et $$...$$ sont laissées telles quelles pour KaTeX.
 */
export function md(s) {
  let h = esc(s);
  h = h.replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>");
  h = h.replace(/\[([^\]]+)\]\((#\/[^)\s]*)\)/g, '<a href="$2">$1</a>');
  h = h.replace(/\n/g, "<br>");
  return h;
}

/** Liste HTML à partir d'un tableau de chaînes. */
export function ul(items, cls = "") {
  if (!items || !items.length) return "";
  return `<ul class="${cls}">${items.map((i) => `<li>${md(i)}</li>`).join("")}</ul>`;
}

/** Affiche les formules KaTeX présentes dans un élément. */
export function renderMath(el) {
  if (window.renderMathInElement) {
    window.renderMathInElement(el, {
      delimiters: [
        { left: "$$", right: "$$", display: true },
        { left: "$", right: "$", display: false },
      ],
      throwOnError: false,
    });
  }
}

/** Chargement JSON avec cache. */
const cache = new Map();
export async function loadJSON(path) {
  if (!cache.has(path)) {
    cache.set(path, fetch(path).then((r) => {
      if (!r.ok) throw new Error(`Fichier introuvable : ${path}`);
      return r.json();
    }));
  }
  return cache.get(path);
}

/** Texte sans accents, en minuscules, pour la recherche. */
export function norm(s) {
  return String(s ?? "").normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();
}

/* ---------- progression (stockée dans le navigateur) ---------- */
const KEY = "revision-caracterisation-v1";
function readStore() {
  try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch { return {}; }
}
function writeStore(s) { localStorage.setItem(KEY, JSON.stringify(s)); }

export const progress = {
  markSlide(chap, idx) {
    const s = readStore(); s.slides ??= {}; s.slides[chap] ??= [];
    if (!s.slides[chap].includes(idx)) s.slides[chap].push(idx);
    writeStore(s);
  },
  slidesSeen(chap) { return (readStore().slides?.[chap] || []).length; },
  isSlideSeen(chap, idx) { return (readStore().slides?.[chap] || []).includes(idx); },
  markTD(id) { const s = readStore(); s.td ??= []; if (!s.td.includes(id)) s.td.push(id); writeStore(s); },
  tdSeen(id) { return (readStore().td || []).includes(id); },
  setQuiz(chap, score) {
    const s = readStore(); s.quiz ??= {};
    s.quiz[chap] = Math.max(score, s.quiz[chap] ?? 0); writeStore(s);
  },
  quiz(chap) { return readStore().quiz?.[chap]; },
  setCard(chap, i, known) { const s = readStore(); s.cards ??= {}; s.cards[chap] ??= {}; s.cards[chap][i] = known; writeStore(s); },
  cards(chap) { return readStore().cards?.[chap] || {}; },
  reset() { localStorage.removeItem(KEY); },
};

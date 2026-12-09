// Affichage des pages PDF originales avec pdf.js (copie locale dans lib/pdfjs).
import * as pdfjsLib from "../lib/pdfjs/pdf.min.mjs";

pdfjsLib.GlobalWorkerOptions.workerSrc = new URL("../lib/pdfjs/pdf.worker.min.mjs", import.meta.url).href;
const FONTS = new URL("../lib/pdfjs/standard_fonts/", import.meta.url).href;
const CMAPS = new URL("../lib/pdfjs/cmaps/", import.meta.url).href;

const docs = new Map();

/** Ouvre (une seule fois) un PDF du site. */
export function openPdf(url) {
  if (!docs.has(url)) {
    docs.set(url, pdfjsLib.getDocument({
      url, standardFontDataUrl: FONTS, cMapUrl: CMAPS, cMapPacked: true,
    }).promise);
  }
  return docs.get(url);
}

/**
 * Dessine la page `pageNum` de `url` dans `canvas`, à la largeur `cssWidth` (pixels).
 * Retourne une promesse. Une nouvelle demande sur le même canvas annule la précédente.
 */
export async function renderPage(url, pageNum, canvas, cssWidth) {
  const pdf = await openPdf(url);
  const page = await pdf.getPage(pageNum);
  const base = page.getViewport({ scale: 1 });
  const ratio = window.devicePixelRatio || 1;
  const scale = (cssWidth / base.width) * ratio;
  const viewport = page.getViewport({ scale });
  if (canvas._task) { try { canvas._task.cancel(); } catch { /* rien */ } }
  canvas.width = Math.floor(viewport.width);
  canvas.height = Math.floor(viewport.height);
  canvas.style.aspectRatio = `${base.width} / ${base.height}`;
  const task = page.render({ canvasContext: canvas.getContext("2d"), viewport });
  canvas._task = task;
  try {
    await task.promise;
  } catch (e) {
    if (e?.name !== "RenderingCancelledException") throw e;
  }
}

/** File d'attente : dessine les miniatures quand elles deviennent visibles, 2 à la fois. */
const queue = [];
let running = 0;
function pump() {
  while (running < 2 && queue.length) {
    const job = queue.shift();
    running++;
    renderPage(job.url, job.page, job.canvas, job.width)
      .catch((e) => { job.canvas.replaceWith(Object.assign(document.createElement("p"), { textContent: "Page illisible : " + e.message })); })
      .finally(() => { running--; pump(); });
  }
}
const observer = new IntersectionObserver((entries) => {
  for (const en of entries) {
    if (en.isIntersecting) {
      observer.unobserve(en.target);
      queue.push(en.target._job);
      pump();
    }
  }
}, { rootMargin: "300px" });

export function lazyThumb(canvas, url, page, width = 220) {
  canvas._job = { canvas, url, page, width };
  observer.observe(canvas);
}

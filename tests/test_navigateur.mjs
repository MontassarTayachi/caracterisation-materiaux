// Test navigateur (facultatif) : ouvre chaque page dans Chrome sans fenêtre, vérifie que les slides PDF sont dessinés,
// que les formules KaTeX sont sans erreur, et qu'il n'y a ni erreur JavaScript ni fichier introuvable.
// Démarrer le site (lancer.bat), puis : node tests\test_navigateur.mjs http://127.0.0.1:8000/ tests\captures accueil cours/ch04/33 td/meb-ex1
import { spawn } from "node:child_process";
import { writeFileSync, mkdirSync } from "node:fs";
import { resolve } from "node:path";
const [base, outDir, ...routes] = process.argv.slice(2);
mkdirSync(outDir, { recursive: true });
const chrome = spawn("C:/Program Files/Google/Chrome/Application/chrome.exe",
  ["--headless=new", "--disable-gpu", "--remote-debugging-port=9335", "--window-size=1400,1000",
   `--user-data-dir=${resolve(outDir, "prof")}`, "about:blank"], { stdio: "ignore" });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
let ws;
for (let i = 0; i < 120; i++) {
  try { const l = await (await fetch("http://127.0.0.1:9335/json")).json(); const t = l.find((x) => x.type === "page"); if (t) { ws = new WebSocket(t.webSocketDebuggerUrl); break; } } catch {}
  await sleep(250);
}
await new Promise((r) => ws.addEventListener("open", r));
let id = 0; const pend = new Map(); const logs = [];
ws.addEventListener("message", (ev) => {
  const m = JSON.parse(ev.data);
  if (m.id && pend.has(m.id)) { pend.get(m.id)(m); pend.delete(m.id); }
  if (m.method === "Runtime.consoleAPICalled" && ["error", "warning"].includes(m.params.type)) logs.push(m.params.type + ": " + m.params.args.map((a) => a.value ?? a.description).join(" "));
  if (m.method === "Runtime.exceptionThrown") logs.push("exception: " + (m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text));
  if (m.method === "Network.loadingFailed") logs.push("réseau: " + m.params.errorText);
  if (m.method === "Network.responseReceived" && m.params.response.status >= 400) logs.push("HTTP " + m.params.response.status + " " + m.params.response.url);
});
const send = (method, params = {}) => new Promise((r) => { const i = ++id; pend.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
await send("Runtime.enable"); await send("Network.enable"); await send("Page.enable");
const report = {};
for (const route of routes) {
  logs.length = 0;
  await send("Page.navigate", { url: base + "#/" + (route === "accueil" ? "" : route) });
  await sleep(1500);
  await send("Page.reload", { ignoreCache: true });
  await sleep(6000);
  const ev = await send("Runtime.evaluate", { returnByValue: true, expression: `(() => {
    const cs = [...document.querySelectorAll('canvas')];
    const painted = cs.filter(c => { try { const x = c.getContext('2d'); if (!c.width) return false; const d = x.getImageData(0,0,c.width,c.height).data; for (let i=0;i<d.length;i+=4*97) if (d[i+3] && (d[i]<240||d[i+1]<240||d[i+2]<240)) return true; return false; } catch(e) { return 'err' } }).length;
    return { canvas: cs.length, peints: painted, katex: document.querySelectorAll('.katex').length, katexErr: document.querySelectorAll('.katex-error').length, h1: (document.querySelector('h1,h2')||{}).textContent };
  })()` });
  const shot = await send("Page.captureScreenshot", { format: "png" });
  const name = route.replace(/[^a-z0-9]+/gi, "_") || "accueil";
  writeFileSync(`${outDir}/${name}.png`, Buffer.from(shot.result.data, "base64"));
  report[route] = { ...ev.result.result.value, logs: [...logs] };
}
console.log(JSON.stringify(report, null, 1));
ws.close(); chrome.kill();
process.exit(0);

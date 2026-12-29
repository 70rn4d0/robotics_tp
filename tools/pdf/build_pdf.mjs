// Turns report/compte_rendu.md into report/compte_rendu.pdf (needs Node and Chrome or Edge).
//
//   cd tools/pdf && npm install && node build_pdf.mjs
//
// With your details, the PDF goes to report/compte_rendu_personnel.pdf, which Git ignores:
//   node build_pdf.mjs --nom "Prénom Nom" --groupe "G1" --date "12/01/2027"
import { execFileSync } from "node:child_process";
import { existsSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join, resolve } from "node:path";
import { createRequire } from "node:module";
import { fileURLToPath, pathToFileURL } from "node:url";
import katex from "katex";
import { marked } from "marked";

const here = dirname(fileURLToPath(import.meta.url));
const root = resolve(here, "../..");
const arg = (n) => { const i = process.argv.indexOf("--" + n); return i > 0 ? process.argv[i + 1] : ""; };
const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const who = { nom: arg("nom"), groupe: arg("groupe"), date: arg("date") };

let md = readFileSync(join(root, "report/compte_rendu.md"), "utf8").replace(/\r/g, "");
const math = [];
const keep = (tex, displayMode) => {
  math.push(katex.renderToString(tex, { displayMode, throwOnError: true, strict: false }));
  return `@@M${math.length - 1}@@`;
};
md = md.replace(/```math\n([\s\S]*?)```/g, (_, t) => "\n" + keep(t, true) + "\n")
       .replace(/\$([^$\n]+)\$/g, (_, t) => keep(t, false));

const title = md.match(/^# (.*)$/m)[1];
const note = md.match(/^> (.*)$/m)[1];
md = md.slice(md.indexOf("## Introduction"));
const intro = md.slice(0, md.indexOf("---"));
md = md.slice(md.indexOf("---") + 3);
const script = readFileSync(join(root, "TP1_Robotique/tp1_pose.m"), "utf8");
const render = (s) => marked.parse(s, { breaks: true }).replace(/@@M(\d+)@@/g, (_, i) => math[i]);
const body = render(md)
  .replace(/src="\.\.\//g, `src="${pathToFileURL(root).href}/`)
  .replace(/<img ([^>]*mujoco_xy[^>]*)>/, '<img class="small" $1>')
  .replace("<hr>", "")
  .replace("<h2>Annexe A", '<h2 class="annex">Annexe A')
  .replace(/(<p>Fichier : <code>TP1_Robotique\/tp1_pose.m<\/code><\/p>)/, (m) => `${m}<pre class="code">${esc(script)}</pre>`);
const line = (v) => (v ? `<b>${esc(v)}</b>` : '<span class="blank"></span>');
const katexCss = createRequire(import.meta.url).resolve("katex/dist/katex.min.css");

const html = `<!doctype html><html lang="fr"><meta charset="utf-8"><title>${title}</title>
<link rel="stylesheet" href="${pathToFileURL(katexCss).href}"><style>
@page { size: A4; margin: 15mm 16mm 15mm; @bottom-center { content: counter(page); font: 9pt "Segoe UI", Arial, sans-serif; color: #555; } }
@page :first { @bottom-center { content: ""; } }
body { font: 9.6pt/1.36 "Segoe UI", Arial, sans-serif; color: #111; margin: 0; }
h1, h2, h3 { color: #0b245b; break-after: avoid; } h2 { font-size: 14pt; margin: 12pt 0 5pt; border-bottom: 1.2pt solid #0b245b; }
h3 { font-size: 10.6pt; color: #00704a; margin: 8pt 0 2pt; }
p, ul { margin: 3pt 0; } ul { padding-left: 15pt; } .katex { font-size: 1.04em; } .katex-display { margin: 4pt 0; }
table { border-collapse: collapse; margin: 4pt auto; font-size: 8.9pt; break-inside: avoid; }
th { background: #0b245b; color: #fff; } th, td { border: .5pt solid #9aa3b8; padding: 1.8pt 6pt; text-align: center; }
code { font: 8.6pt Consolas, monospace; background: #f0f2f7; padding: 0 2pt; }
img { display: block; margin: 4pt auto; max-width: 92%; max-height: 82mm; } img.small { max-height: 74mm; }
p:has(> img) { break-inside: avoid; break-after: avoid; } p:has(> img) + p { text-align: center; font-size: 8.8pt; }
.cover { height: 262mm; break-after: page; display: flex; flex-direction: column; justify-content: center; }
.cover h1 { font-size: 23pt; text-align: center; margin: 0 0 6mm; } .cover .sub { text-align: center; font-size: 12pt; margin-bottom: 16mm; }
.id { font-size: 12pt; line-height: 2.3; margin: 0 auto 14mm; } .blank { display: inline-block; width: 80mm; border-bottom: .7pt dotted #333; }
.note { border-left: 3pt solid #c2410c; background: #fdf4ee; padding: 5pt 9pt; margin-top: 8mm; }
.annex { break-before: page; } .code { font: 7.4pt/1.28 Consolas, monospace; white-space: pre-wrap; background: #f6f7fa; padding: 6pt; }
</style><section class="cover"><h1>${title}</h1><div class="sub">Compte-rendu de travaux pratiques, Robotique médicale<br>Année universitaire 2026–2027</div>
<div class="id">Nom et prénom : ${line(who.nom)}<br>Groupe : ${line(who.groupe)}<br>Date : ${line(who.date)}</div>
${render(intro)}<div class="note">${render(note)}</div></section>${body}</html>`;

const browser = [process.env.CHROME, "C:/Program Files/Google/Chrome/Application/chrome.exe",
  "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe", "/usr/bin/google-chrome", "/usr/bin/chromium",
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"].find((p) => p && existsSync(p));
if (!browser) throw new Error("Chrome or Edge not found: set the CHROME environment variable to its path");
const personal = Object.values(who).some(Boolean);
const pdf = join(root, "report", personal ? "compte_rendu_personnel.pdf" : "compte_rendu.pdf");
const tmp = mkdtempSync(join(tmpdir(), "tp1-"));
try {
  const page = join(tmp, "report.html");
  writeFileSync(page, html);
  execFileSync(browser, ["--headless", "--disable-gpu", "--no-pdf-header-footer", "--allow-file-access-from-files",
    `--user-data-dir=${join(tmp, "profile")}`, `--print-to-pdf=${pdf}`, pathToFileURL(page).href], { stdio: "ignore", timeout: 60000 });
} finally {
  rmSync(tmp, { recursive: true, force: true, maxRetries: 5, retryDelay: 300 });
}
console.log("Written:", pdf);

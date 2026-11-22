// Render a Slides deck folder (project/deck.json, deck.css, slides/*.html) to a 16:9 PDF.
// usage: node render.mjs <deckRoot> <out.pdf> [--png <dir>]
import { chromium } from 'playwright';
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';

const [root, out, flag, pngDir] = process.argv.slice(2);
const idx = JSON.parse(readFileSync(join(root, 'project/deck.json'), 'utf8'));
const deckCss = readFileSync(join(root, 'project/deck.css'), 'utf8');
const slides = idx.order.map((id) => readFileSync(join(root, 'project/slides', id + '.html'), 'utf8')).join('\n');
// Static font files, not Google's variable fonts: Chromium embeds variable fonts as Type 3,
// which PDF viewers can't select or copy cleanly.
const faces = [['IBM Plex Sans', 'IBMPlexSans', [400, 600, 700]], ['JetBrains Mono', 'JetBrainsMono', [400, 600]]];
const links = '<style>' + faces.flatMap(([family, file, weights]) => weights.map((w) =>
  `@font-face{font-family:'${family}';font-weight:${w};font-style:normal;src:url('${new URL(`./fonts/${file}-${w}.woff`, import.meta.url).href}') format('woff')}`)).join('') + '</style>';

const base = `
@page { size: 1920px 1080px; margin: 0 }
* { margin: 0; animation: none !important; transition: none !important }
html, body { padding: 0 }
body { font: 32px/1.2 sans-serif; -webkit-print-color-adjust: exact; print-color-adjust: exact }
body > section { width: 1920px !important; height: 1080px !important; overflow: hidden !important; box-sizing: border-box !important; position: relative; isolation: isolate; break-after: page }
section[hidden], aside, noscript { display: none !important }
h1 { font-size: 96px; font-weight: 600 } h2 { font-size: 64px; font-weight: 600 } h3 { font-size: 44px; font-weight: 600 }
p, li, h1, h2, h3, td, th { overflow-wrap: break-word; text-wrap: pretty }
table { width: 100%; border-collapse: collapse }
th, td { padding: .35em .6em; text-align: left; border-bottom: 2px solid rgba(128,128,128,.35); vertical-align: top }
th { border-bottom-width: 3px }
x-shape, x-icon { display: block }
x-connector { display: block }
`;

// Draws <x-connector> the way Slides does: pinned (x1..y2, route) or a flow child (corner to corner).
const connectorJs = `
for (const el of document.querySelectorAll('x-connector')) {
  const cs = getComputedStyle(el);
  const color = cs.color;
  const sw = parseFloat(el.style.borderWidth) || 2;
  const dash = el.style.borderStyle === 'dashed' ? '12 10' : el.style.borderStyle === 'dotted' ? '2 8' : '';
  const head = el.getAttribute('head') || 'end';
  const id = 'h' + Math.random().toString(36).slice(2);
  const marker = '<defs><marker id="' + id + '" orient="auto" markerWidth="5" markerHeight="5" refX="2" refY="2" overflow="visible"><path d="M0 0 L4 2 L0 4 Z" fill="' + color + '"/></marker></defs>';
  let d, svg;
  if (el.hasAttribute('x1')) {
    const [x1, y1, x2, y2] = ['x1', 'y1', 'x2', 'y2'].map((a) => parseFloat(el.getAttribute(a)));
    const r = el.getAttribute('route') || 'straight';
    if (r === 'hv') d = 'M' + x1 + ' ' + y1 + ' L' + x2 + ' ' + y1 + ' L' + x2 + ' ' + y2;
    else if (r === 'vh') d = 'M' + x1 + ' ' + y1 + ' L' + x1 + ' ' + y2 + ' L' + x2 + ' ' + y2;
    else if (r === 'elbow') { const mx = (x1 + x2) / 2; d = 'M' + x1 + ' ' + y1 + ' L' + mx + ' ' + y1 + ' L' + mx + ' ' + y2 + ' L' + x2 + ' ' + y2; }
    else d = 'M' + x1 + ' ' + y1 + ' L' + x2 + ' ' + y2;
    el.style.cssText += ';position:absolute;left:0;top:0;width:0;height:0;overflow:visible;border:none';
    svg = '<svg style="position:absolute;left:0;top:0;overflow:visible" width="1" height="1">';
  } else {
    const w = el.offsetWidth, h = el.offsetHeight;
    const from = el.getAttribute('from') || 'tl';
    const pts = { tl: [0, 0, w, h], tr: [w, 0, 0, h], bl: [0, h, w, 0], br: [w, h, 0, 0] }[from];
    d = 'M' + pts[0] + ' ' + pts[1] + ' L' + pts[2] + ' ' + pts[3];
    el.style.cssText += ';overflow:visible;border:none';
    svg = '<svg style="overflow:visible;display:block" width="' + Math.max(w, 1) + '" height="' + Math.max(h, 1) + '">';
  }
  const me = head === 'end' || head === 'both' ? ' marker-end="url(#' + id + ')"' : '';
  const ms = head === 'both' ? ' marker-start="url(#' + id + ')"' : '';
  el.innerHTML = svg + marker + '<path d="' + d + '" fill="none" stroke="' + color + '" stroke-width="' + sw + '" stroke-linecap="round" stroke-linejoin="round"' + (dash ? ' stroke-dasharray="' + dash + '"' : '') + me + ms + '/></svg>';
}
`;

const html = `<!doctype html><html><head><meta charset="utf-8">${links}<style>${base}</style><style>${deckCss}</style></head><body>${slides}</body></html>`;

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
const tmp = pathToFileURL(join(root, '_render.html'));
writeFileSync(tmp, html);
await page.goto(tmp.href, { waitUntil: 'networkidle' });
await page.evaluate(() => document.fonts.ready);
await page.evaluate(connectorJs);

// Report anything past the 128px bottom margin or wider than its box.
const report = await page.evaluate(() => {
  const out = [];
  for (const s of document.querySelectorAll('body > section')) {
    const sr = s.getBoundingClientRect();
    let maxB = 0, worst = '';
    const wide = [];
    for (const el of s.querySelectorAll('*')) {
      if (el.closest('aside') || el.closest('x-connector')) continue;
      const r = el.getBoundingClientRect();
      if (!r.height) continue;
      const b = r.bottom - sr.top;
      if (b > maxB) { maxB = b; worst = el.tagName + ' ' + (el.textContent || '').trim().slice(0, 30); }
      if (['P', 'TD', 'TH', 'H1', 'H2', 'H3'].includes(el.tagName) && el.scrollWidth > el.clientWidth + 2) wide.push((el.textContent || '').trim().slice(0, 30));
    }
    out.push({ id: s.id, bottom: Math.round(maxB), worst, wide });
  }
  return out;
});
for (const r of report) {
  const flag = r.bottom > 956 || r.wide.length ? '  <-- CHECK' : '';
  console.log(`${r.id.padEnd(22)} bottom=${r.bottom}${r.wide.length ? ' wide: ' + r.wide.join(' | ') : ''}${flag}`);
}

if (flag === '--png') {
  mkdirSync(pngDir, { recursive: true });
  const ids = report.map((r) => r.id);
  for (const id of ids) {
    await page.locator('#' + id).screenshot({ path: join(pngDir, id + '.png'), scale: 'css' });
  }
}

await page.emulateMedia({ media: 'print' });
await page.pdf({ path: out, width: '1920px', height: '1080px', printBackground: true, preferCSSPageSize: true });
await browser.close();
console.log('wrote', out);

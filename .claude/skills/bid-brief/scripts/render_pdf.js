#!/usr/bin/env node
// Render a Bid Brief HTML file to a Letter-size PDF and check it fits on exactly 2 pages.
// Usage: node render_pdf.js brief.html [out.pdf] [--png]
// Exits 1 if any .page overflows, if a {{placeholder}} is left behind, or if the PDF is not 2 pages.
const path = require('path');
const fs = require('fs');
let chromium;
try { ({ chromium } = require('playwright')); }
catch (e) { console.error('playwright not found. Install it, or open the HTML in Chrome and Print > Save as PDF (Letter, no margins, background graphics on).'); process.exit(2); }

(async () => {
  const args = process.argv.slice(2).filter(a => !a.startsWith('--'));
  const wantPng = process.argv.includes('--png');
  if (!args[0]) { console.error('usage: node render_pdf.js brief.html [out.pdf] [--png]'); process.exit(2); }
  const src = path.resolve(args[0]);
  const out = path.resolve(args[1] || src.replace(/\.html?$/i, '.pdf'));
  const html = fs.readFileSync(src, 'utf8');
  const problems = [];

  const leftover = html.replace(/<!--[\s\S]*?-->/g, '').match(/\{\{[^}]*\}\}/g);
  if (leftover) problems.push(`placeholders left: ${[...new Set(leftover)].slice(0, 8).join(', ')}`);
  if (/—/.test(html.replace(/<!--[\s\S]*?-->/g, ''))) problems.push('em dash found (house style: no em dashes)');

  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 816, height: 1056 } });
  await page.goto('file://' + src, { waitUntil: 'load', timeout: 20000 }).catch(() => {});
  await page.evaluate(() => document.fonts && document.fonts.ready).catch(() => {});
  const fontsOk = await page.evaluate(() => document.fonts ? document.fonts.check('12px Newsreader') && document.fonts.check('12px Onest') : false).catch(() => false);
  if (!fontsOk) console.warn('note: brand web fonts did not load (offline?); fell back to Georgia/Arial. Layout may differ slightly.');

  const overflow = await page.evaluate(() => [...document.querySelectorAll('.page')].map((p, i) => {
    const inner = p.querySelector('.inner');
    const footer = p.querySelector('footer');
    const limit = footer ? footer.getBoundingClientRect().top : p.getBoundingClientRect().bottom;
    let maxBottom = 0;
    inner.querySelectorAll('*').forEach(el => { const r = el.getBoundingClientRect(); if (r.height) maxBottom = Math.max(maxBottom, r.bottom); });
    return { page: i + 1, over: Math.round(maxBottom - limit + 2) };
  }));
  overflow.forEach(o => { if (o.over > 0) problems.push(`page ${o.page} overflows by ~${o.over}px: cut words, do not shrink the type`); });
  const pageCount = await page.evaluate(() => document.querySelectorAll('.page').length);
  if (pageCount !== 2) problems.push(`expected 2 .page blocks, found ${pageCount}`);

  await page.pdf({ path: out, format: 'Letter', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 }, preferCSSPageSize: true });
  if (wantPng) {
    const pages = await page.$$('.page');
    for (let i = 0; i < pages.length; i++) await pages[i].screenshot({ path: out.replace(/\.pdf$/i, `-p${i + 1}.png`) });
  }
  await browser.close();

  const pdfPages = (fs.readFileSync(out, 'latin1').match(/\/Type\s*\/Page[^s]/g) || []).length;
  if (pdfPages && pdfPages !== 2) problems.push(`PDF has ${pdfPages} pages, expected 2`);

  console.log(`wrote ${out}`);
  overflow.forEach(o => console.log(`page ${o.page}: ${o.over > 0 ? 'OVERFLOW ' + o.over + 'px' : 'fits, ' + (-o.over) + 'px spare'}`));
  if (problems.length) { console.error('PROBLEMS:\n- ' + problems.join('\n- ')); process.exit(1); }
  console.log('OK: 2 pages, nothing overflows, no placeholders.');
})();

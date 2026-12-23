// SVG -> PNG transparente a 300 dpi
const { chromium } = require('playwright'), fs = require('fs');
(async () => { const b = await chromium.launch();
  for (const [n, w, h] of [['espalda-A', 4016, 3874], ['espalda-B', 4016, 3874], ['pecho', 1182, 422]]) for (const c of ['blanco', 'negro']) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.setContent(`<style>*{margin:0}svg{display:block;width:${w}px;height:${h}px}</style>` + fs.readFileSync(`${__dirname}/fibo-${n}-${c}.svg`));
    await p.screenshot({ path: `${__dirname}/fibo-${n}-${c}.png`, omitBackground: true }); await p.close(); }
  await b.close(); })();

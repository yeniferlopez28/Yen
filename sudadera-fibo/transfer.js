const { chromium } = require('playwright'), fs = require('fs');
(async () => { const b = await chromium.launch();
  for (const [n, w, h] of [['A-carta', 8.5, 11], ['A-tabloide', 11, 17], ['B-carta', 8.5, 11], ['B-tabloide', 11, 17]]) { const p = await b.newPage({ viewport: { width: w * 96, height: h * 96 } });
    await p.setContent(`<style>@page{size:${w}in ${h}in;margin:0}*{margin:0}svg{display:block;width:${w}in;height:${h - .01}in}</style>` + fs.readFileSync(`${__dirname}/transfer-${n}.svg`));
    await p.pdf({ path: `${__dirname}/transfer-${n}.pdf`, width: w + 'in', height: h + 'in', printBackground: true }); }
  await b.close(); })();

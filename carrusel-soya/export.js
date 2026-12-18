// Exporta el carrusel a PNG 1080x1350: node export.js
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:1400},deviceScaleFactor:1});
await p.goto('file://'+path.join(__dirname,'soya.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
for(let i=1;i<=7;i++){await (await p.$('#s'+i)).screenshot({path:path.join(__dirname,'export',`soya-${String(i).padStart(2,'0')}.png`)})}
await b.close();console.log('ok')})();

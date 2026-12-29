const {chromium}=require('playwright'),path=require('path');
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+path.join(__dirname,'carrusel.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
const n=await p.$$eval('section.s',e=>e.length);for(let i=1;i<=n;i++)await(await p.$('#s'+i)).screenshot({path:path.join(__dirname,'export',`byensita-${String(i).padStart(2,'0')}.png`)});await b.close();console.log('ok',n)})();

process.on('exit',()=>require('fs').copyFileSync(require('path').join(__dirname,'portadas/portada-d.png'),require('path').join(__dirname,'export/byensita-01.png')));

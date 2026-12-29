const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+path.join(__dirname,'definitivo.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
fs.copyFileSync(path.join(__dirname,'portadas/portada-d.png'),path.join(__dirname,'definitivo/lupita-01.png'));
const n=await p.$$eval('section.s',e=>e.length);for(let i=1;i<=n;i++)await(await p.$('#s'+i)).screenshot({path:path.join(__dirname,'definitivo',`lupita-0${i+1}.png`)});await b.close();console.log('ok',n+1)})();

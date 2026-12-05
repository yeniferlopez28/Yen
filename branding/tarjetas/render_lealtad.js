const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:400,height:240},deviceScaleFactor:600/96});
await p.goto('file://'+__dirname+'/lealtad.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.pdf({path:__dirname+'/imprenta/bela-tarjeta-lealtad-imprenta.pdf',width:'96mm',height:'56mm',printBackground:true});
for(const s of ['frente','reverso']){await p.goto('file://'+__dirname+'/lealtad-'+s+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 await p.locator('#pg').screenshot({path:__dirname+'/png/lealtad-'+s+'-rebase.png'});}
await b.close()})()

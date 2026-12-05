const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:400,height:240},deviceScaleFactor:600/96});
for(const [h,o] of [['clienta','bela-tarjeta-clienta-favorita-imprenta'],['clienta-cereza','bela-tarjeta-clienta-favorita-cereza-imprenta']]){
await p.goto('file://'+__dirname+'/'+h+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.pdf({path:__dirname+'/imprenta/'+o+'.pdf',width:'96mm',height:'56mm',printBackground:true});}
for(const s of ['frente','frente-cereza','reverso']){await p.goto('file://'+__dirname+'/clienta-'+s+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 await p.locator('#pg').screenshot({path:__dirname+'/png/clienta-'+s+'-rebase.png'});}
await b.close()})()

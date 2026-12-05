const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:400,height:240},deviceScaleFactor:600/96});
for(const c of ['presentacion','visitas']){
 await p.goto('file://'+__dirname+'/'+c+'.html');await p.evaluate(()=>document.fonts.ready);
 await p.pdf({path:__dirname+'/imprenta/bela-tarjeta-'+c+'-imprenta.pdf',width:'96mm',height:'56mm',printBackground:true});
 for(const s of ['frente','reverso']){
  await p.goto('file://'+__dirname+'/'+c+'-'+s+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
  await p.locator('#pg').screenshot({path:__dirname+'/png/'+c+'-'+s+'-rebase.png'});
 }}
await b.close()})()

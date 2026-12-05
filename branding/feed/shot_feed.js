const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:1400}});
for(const [f,ids] of [['posts',[...Array(12)].map((_,i)=>'p'+String(i+1).padStart(2,'0'))],['covers',['h1','h2','h3','h4','h5','h6']]]){
await p.goto('file://'+__dirname+'/'+f+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
for(const id of ids) await p.locator('#'+id).screenshot({path:__dirname+'/posts/'+id+'.png'});}
await b.close()})()

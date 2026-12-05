const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1300,height:1000},deviceScaleFactor:+process.argv[2]||1});
await p.goto('file://'+__dirname+'/index.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
for(const id of ['b1','b2','b3']){await p.locator('#'+id).screenshot({path:(process.argv[3]||'/tmp/claude-0/s/170639774644/scratchpad/')+id+'.png'});}
await b.close()})()

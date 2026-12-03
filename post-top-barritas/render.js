// node render.js [still]  → top-barritas.png ; node render.js → top-barritas.mp4 (9:16, 30 fps)
const {chromium}=require('playwright');const path=require('path');const {spawn}=require('child_process');
const FPS=30,dir=__dirname,url='file://'+path.join(dir,'top-barritas.html');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader']});const p=await b.newPage({viewport:{width:1080,height:1920}});
if(process.argv[2]==='still'){await p.goto(url+'?still=6');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
  await p.screenshot({path:path.join(dir,'top-barritas.png')});await b.close();return}
await p.goto(url+'?rec');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
const dur=await p.evaluate(()=>window.__dur),n=Math.round(dur*FPS);
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','17','-preset','medium','-movflags','+faststart',path.join(dir,'top-barritas.mp4')]);
const done=new Promise(r=>ff.on('close',r));
for(let f=0;f<n;f++){await p.evaluate(t=>window.__setTime(t),f/FPS);const buf=await p.screenshot({type:'jpeg',quality:94});
  if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await done;await b.close();console.log('listo',n,'cuadros')})();

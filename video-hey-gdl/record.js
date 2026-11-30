// Graba "Hey GDL" como video: node record.js
// Salida: video/fibo-hey-gdl-4x5.mp4 (feed) y video/fibo-hey-gdl-9x16.mp4 (reels/historias)
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');const {spawn}=require('child_process');
const FPS=30,out=path.join(__dirname,'video');fs.mkdirSync(out,{recursive:true});
async function rec(H,name){const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:H}});
await p.goto('file://'+path.join(__dirname,'hey-gdl.html'));await p.evaluate(()=>window.__ready);
const dur=await p.evaluate(()=>window.__dur),n=Math.round(dur*FPS),f45=path.join(out,name);
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','17','-preset','medium','-movflags','+faststart',f45]);
const done=new Promise(r=>ff.on('close',r));
for(let f=0;f<n;f++){await p.evaluate(t=>__setTime(t),f/FPS);const buf=await p.screenshot({type:'jpeg',quality:93});
  if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await done;await b.close();console.log(dur+'s',n,'cuadros');
}
(async()=>{await rec(1350,'fibo-hey-gdl-4x5.mp4');await rec(1920,'fibo-hey-gdl-9x16.mp4');console.log('listo')})();

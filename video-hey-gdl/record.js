// Graba "Hey GDL" como video: node record.js
// Salida: video/fibo-hey-gdl-4x5.mp4 (feed) y video/fibo-hey-gdl-9x16.mp4 (reels/historias)
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');const {spawn}=require('child_process');const http=require('http');
const FPS=30,out=path.join(__dirname,'video');fs.mkdirSync(out,{recursive:true});
async function rec(H,name){const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:H}});
await p.goto(`http://127.0.0.1:${PORT}/video-hey-gdl/hey-gdl.html`);await p.evaluate(()=>window.__ready);
const dur=await p.evaluate(()=>window.__dur),n=Math.round(dur*FPS),f45=path.join(out,name);
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','17','-preset','medium','-movflags','+faststart',f45]);
const done=new Promise(r=>ff.on('close',r));
for(let f=0;f<n;f++){await p.evaluate(t=>__setTime(t),f/FPS);const buf=await p.screenshot({type:'jpeg',quality:93});
  if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await done;await b.close();console.log(dur+'s',n,'cuadros');
}
// vista previa: node record.js prev <carpeta> t1 t2 ...
async function prev(){const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});await p.goto(`http://127.0.0.1:${PORT}/video-hey-gdl/hey-gdl.html`);await p.evaluate(()=>window.__ready);
for(const t of process.argv.slice(4)){await p.evaluate(t=>__setTime(t),+t);await p.screenshot({path:path.join(process.argv[3],'m-'+t+'.jpg'),quality:85})}await b.close()}
// servidor local: las máscaras CSS no cargan desde file://
const PORT=8765,root=path.join(__dirname,'..'),types={'.html':'text/html','.png':'image/png','.webp':'image/webp','.jpg':'image/jpeg'};
const srv=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'Content-Type':types[path.extname(f)]||'application/octet-stream'});r.end(d)})}).listen(PORT);
(async()=>{if(process.argv[2]==='prev'){await prev();srv.close();return}await rec(1350,'fibo-hey-gdl-4x5.mp4');await rec(1920,'fibo-hey-gdl-9x16.mp4');console.log('listo');srv.close()})();

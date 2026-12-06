{
const IMG={heartc:'__HEARTC__',heartv:'__HEARTV__',pm:'__PMV__',pmc:'__PMC__',logo:'__LOGO__',wm:'__WMV__'};
const FILL={cake:'__FCAKE__',cup:'__FCUP__',ck1:'__FCK1__',ck2:'__FCK2__',mini:'__FMINI__',pan:'__FPAN__'};
const L=[-.45,.55,.85],Ln=Math.hypot(...L),LL=L.map(v=>v/Ln);
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const len=a=>Math.hypot(...a);
const STR={vc:['#7A0A1C','#F7EEDD'],rc:['#E9AFA7','#FBF3EA']};
function face(fl,k,p,u,v,cls,html='',st){
 const lu=len(u),lv=len(v),a=u.map(x=>x/lu),b=v.map(x=>x/lv),n=cross(a,b);
 const d=Math.max(0,n[0]*LL[0]+n[1]*LL[1]+n[2]*LL[2]);const br=.6+.4*d;
 const e=document.createElement('div');e.className='pk-f '+cls;
 e.style.width=lu*k+'px';e.style.height=lv*k+'px';
 e.style.transform=`matrix3d(${a[0]},${a[1]},${a[2]},0,${b[0]},${b[1]},${b[2]},0,${n[0]},${n[1]},${n[2]},0,${p[0]*k},${p[1]*k},${p[2]*k},1)`;
 e.style.setProperty('--shade',`rgba(40,12,6,${((1-br)*.9).toFixed(3)})`);
 if(st){e.style.setProperty('--sa',STR[st][0]);e.style.setProperty('--sb',STR[st][1]);e.style.setProperty('--sw',1.5*k+'px')}
 e.innerHTML=html;fl.appendChild(e);return e;
}
function cast(fl,k,x,y,w,d,blur,op){const c=document.createElement('div');c.className='pk-cast';Object.assign(c.style,{width:w*k+'px',height:d*k+'px',transform:`translate3d(${x*k}px,${y*k}px,0)`,filter:`blur(${blur*k}px)`,opacity:op});fl.appendChild(c)}
const px=(v,k)=>(v*k).toFixed(1)+'px';
function rib(k,x,y,w,h,dir){return `<span class="pk-rib ${dir}" style="left:${px(x,k)};top:${px(y,k)};width:${px(w,k)};height:${px(h,k)}"></span>`}
function seal(k,cx,cy,s){return `<img class="pk-seal" src="${IMG.logo}" alt="" style="left:${px(cx-s/2,k)};top:${px(cy-s/2,k)};width:${px(s,k)}">`}
function plq(k,cx,cy,w,src){return `<span class="pk-plq" style="left:${px(cx-w/2,k)};top:${px(cy-w*.31,k)};width:${px(w,k)};height:${px(w*.62,k)}"><img src="${src||IMG.pm}" alt=""></span>`}
/* o: x,y,z,W,D,H, top,side (class), st (stripes key), wins[{x,y,w,d,r}], fill{src,x,y,w,h}, ribs[{dir,at,w}], seal, sealAt, front(html fn), lid */
function box(fl,k,o){
 const {x,y,W,D,H}=o,z=o.z||0,rw=o.ribW||2.4;
 if(!z)cast(fl,k,x+.8,y+1.3,W,D,1.2,.5);
 const side=o.st?'pk-st':o.side;
 let top='';
 for(const w of o.wins||[]){const f=o.fill;
  top+=`<div class="pk-win" style="left:${px(w.x,k)};top:${px(w.y,k)};width:${px(w.w,k)};height:${px(w.d,k)};border-radius:${w.r==='c'?'50%':px(w.r??1,k)};background-image:url(${f.src});background-size:${px(f.w,k)} ${px(f.h,k)};background-position:${px(f.x-w.x,k)} ${px(f.y-w.y,k)}"></div>`}
 for(const r of (o.ribs||[]).filter(r=>r.dir==='y'))top+=rib(k,r.at-rw/2,0,rw,D,'v');
 for(const r of (o.ribs||[]).filter(r=>r.dir==='x'))top+=rib(k,0,r.at-rw/2,W,rw,'h');
 if(o.topHtml)top+=o.topHtml(k);
 if(o.seal)top+=seal(k,o.sealAt?.[0]??W/2,o.sealAt?.[1]??D/2,o.seal);
 face(fl,k,[x,y,z+H],[W,0,0],[0,D,0],o.top,top);
 const lid=o.lid??Math.min(3,H*.3),seam=`<span class="pk-seam" style="top:${px(lid,k)}"></span>`;
 // front (+y)
 let fr=seam;for(const r of (o.ribs||[]).filter(r=>r.dir==='y'))fr+=rib(k,r.at-rw/2,0,rw,H,'v');
 if(o.front)fr+=o.front(k);
 face(fl,k,[x,y+D,z+H],[W,0,0],[0,0,-H],side,fr,o.st);
 // right (+x) and left (-x)
 let rt=seam,lf=seam;for(const r of (o.ribs||[]).filter(r=>r.dir==='x')){rt+=rib(k,D-r.at-rw/2,0,rw,H,'v');lf+=rib(k,r.at-rw/2,0,rw,H,'v')}
 if(o.left)lf+=o.left(k);
 face(fl,k,[x+W,y+D,z+H],[0,-D,0],[0,0,-H],side,rt,o.st);
 face(fl,k,[x,y,z+H],[0,D,0],[0,0,-H],side,lf,o.st);
}
function gable(fl,k,o){
 const {x,y,W,D,H,R,g}=o,a=D/2-g;
 cast(fl,k,x+.8,y+1.3,W,D,1.2,.5);
 face(fl,k,[x,y+D,H],[W,0,0],[0,0,-H],'pk-st',plq(k,W/2,H/2+.3,7.4),'vc');
 const p1=(D/2-g)/D*100,p2=(D/2+g)/D*100,ah=(R-H)/R*100,clip=`polygon(0% 100%,100% 100%,100% ${ah}%,${p2}% 0%,${p1}% 0%,0% ${ah}%)`;
 face(fl,k,[x+W,y+D,R],[0,-D,0],[0,0,-R],'pk-st','','vc').style.clipPath=clip;
 face(fl,k,[x,y,R],[0,D,0],[0,0,-R],'pk-st','','vc').style.clipPath=clip;
 const sl=Math.hypot(a,R-H);
 face(fl,k,[x,y+D/2+g,R],[W,0,0],[0,a,-(R-H)],'pk-cr',rib(k,W*.24-1.2,0,2.4,sl,'v')+seal(k,W*.24,sl*.55,4.6)+`<img src="${IMG.wm}" alt="" style="position:absolute;left:${px(W*.42,k)};top:${px(sl*.18,k)};width:${px(W*.5,k)}">`);
 face(fl,k,[x+W,y+D/2-g,R],[-W,0,0],[0,-a,-(R-H)],'pk-cr');
 const hw=W-3,hh=o.hh,hole=`<span style="position:absolute;left:${px(hw/2-4.5,k)};top:${px(1.6,k)};width:${px(9,k)};height:${px(2.4,k)};border-radius:${px(1.2,k)};background:#1a0608;box-shadow:inset 0 3px 6px #000"></span>`;
 for(const s of [1,-1]){const hf=s>0?face(fl,k,[x+1.5,y+D/2,R+hh],[hw,0,0],[0,0,-(hh+1)],'pk-vi',hole):face(fl,k,[x+1.5+hw,y+D/2,R+hh],[-hw,0,0],[0,0,-(hh+1)],'pk-vi',hole);
  hf.style.borderRadius=`${hw*k/2}px ${hw*k/2}px 0 0 / ${hh*k}px ${hh*k}px 0 0`}
}
// pastel 25: 4 windows in quadrants around a ribbon cross
const q=(W,m,gap,rw)=>{const s=(W-2*m-rw-2*gap)/2;return [m,W-m-s,s]};
const S={
 pastel:{w:600,h:600,k:12.2,rx:56,rz:-32,dy:50,build(fl,k){const W=25,[a,b,s]=q(W,2.6,.9,2.4);
  box(fl,k,{x:-12.5,y:-12.5,W,D:W,H:15,top:'pk-cr',st:'vc',lid:3.2,wins:[[a,a],[b,a],[a,b],[b,b]].map(([x,y])=>({x,y,w:s,d:s,r:1.4})),fill:{src:FILL.cake,x:0,y:0,w:W,h:W},ribs:[{dir:'x',at:12.5},{dir:'y',at:12.5}],seal:7.6})}},
 duo:{w:1200,h:600,k:13,rx:56,rz:-30,dy:40,build(fl,k){
  box(fl,k,{x:-26,y:-12,W:16,D:16,H:16,top:'pk-vi',st:'vc',lid:3,wins:[{x:3,y:2.4,w:10,d:10,r:1.6}],fill:{src:FILL.mini,x:0,y:-.6,w:16,h:16},topHtml:k=>`<img src="${IMG.pmc}" alt="" style="position:absolute;left:${px(3.2,k)};top:${px(13.2,k)};width:${px(9.6,k)}">`,front:k=>seal(k,8,.2,4.4)+plq(k,8,9,7)});
  const W=19.5,[a,b,s]=q(W,1.6,.6,2.2);
  box(fl,k,{x:1,y:-9,W,D:W,H:9.5,top:'pk-cr',st:'rc',lid:2.6,ribW:2.2,wins:[[a,a],[b,a],[a,b],[b,b]].map(([x,y])=>({x,y,w:s,d:s,r:'c'})),fill:{src:FILL.cup,x:0,y:0,w:W,h:W},ribs:[{dir:'x',at:W/2},{dir:'y',at:W/2}],seal:5.4})}},
 duoM:{w:600,h:600,k:9.6,rx:56,rz:-30,dy:20,build(fl,k){
  box(fl,k,{x:-17,y:-19,W:16,D:16,H:16,top:'pk-vi',st:'vc',lid:3,wins:[{x:3,y:2.4,w:10,d:10,r:1.6}],fill:{src:FILL.mini,x:0,y:-.6,w:16,h:16},topHtml:k=>`<img src="${IMG.pmc}" alt="" style="position:absolute;left:${px(3.2,k)};top:${px(13.2,k)};width:${px(9.6,k)}">`,front:k=>seal(k,8,.2,4.4)+plq(k,8,9,7)});
  const W=19.5,[a,b,s]=q(W,1.6,.6,2.2);
  box(fl,k,{x:-6,y:1,W,D:W,H:9.5,top:'pk-cr',st:'rc',lid:2.6,ribW:2.2,wins:[[a,a],[b,a],[a,b],[b,b]].map(([x,y])=>({x,y,w:s,d:s,r:'c'})),fill:{src:FILL.cup,x:0,y:0,w:W,h:W},ribs:[{dir:'x',at:W/2},{dir:'y',at:W/2}],seal:5.4})}},
 galletas:{w:600,h:600,k:12.5,rx:56,rz:-32,dy:70,build(fl,k){
  box(fl,k,{x:-13,y:-11.25,W:26,D:22.5,H:7,top:'pk-cr',st:'vc',lid:2.4,wins:[{x:3,y:3,w:20,d:12,r:1.4}],fill:{src:FILL.ck2,x:3,y:3,w:20,h:12}});
  box(fl,k,{x:-10.5,y:-9.5,z:7,W:21,D:18,H:6,top:'pk-ro',side:'pk-vi',lid:2,wins:[{x:2.6,y:2.4,w:12,d:8.6,r:1.2}],fill:{src:FILL.ck1,x:2.6,y:2.4,w:12,h:8.6},ribs:[{dir:'y',at:17.6}],seal:4.6,sealAt:[17.6,13],topHtml:k=>`<img src="${IMG.pm}" alt="" style="position:absolute;left:${px(2.6,k)};top:${px(12.4,k)};width:${px(11.5,k)}">`});}},
 lonchera:{w:600,h:600,k:14,rx:60,rz:-30,dy:80,build(fl,k){gable(fl,k,{x:-13.5,y:-6.25,W:27,D:12.5,H:8,R:11.5,g:.6,hh:5.2})}},
 pan:{w:600,h:600,k:12.5,rx:56,rz:-32,dy:60,build(fl,k){const W=28.5,D=19.5;
  box(fl,k,{x:-14.25,y:-9.75,W,D,H:9.5,top:'pk-cr',st:'rc',lid:2.6,ribW:5.4,wins:[{x:10.5,y:2.6,w:15.4,d:14.3,r:1.4}],fill:{src:FILL.pan,x:10.5,y:2.6,w:15.4,h:14.3},ribs:[{dir:'y',at:5.6}],
   topHtml:k=>`<img src="${IMG.pmc}" alt="" style="position:absolute;left:${px(5.6,k)};top:${px(D/2,k)};width:${px(13,k)};transform:translate(-50%,-50%) rotate(90deg)">`,front:k=>seal(k,5.6,4.6,4.2)})}},
 regalo:{w:600,h:600,k:16,rx:56,rz:-34,dy:50,build(fl,k){box(fl,k,{x:-11,y:-8,W:22,D:16,H:10,top:'pk-kr',side:'pk-kr',lid:2,ribs:[{dir:'x',at:8},{dir:'y',at:11}],seal:6})}},
 abierta:{w:600,h:600,k:10,rx:58,rz:-34,dy:95,build(fl,k){
  const x=-19,y=-6,W=25,D=25,H=9,a=105*Math.PI/180,c=Math.cos(a),s2=Math.sin(a);
  cast(fl,k,x+.8,y+1.3,W,D,1.2,.5);
  face(fl,k,[x,y,.05],[W,0,0],[0,D,0],'pk-vi');
  face(fl,k,[x,y,H],[W,0,0],[0,0,-H],'pk-vi');
  face(fl,k,[x+W,y,H],[0,D,0],[0,0,-H],'pk-vi');
  face(fl,k,[x,y+D,H],[0,-D,0],[0,0,-H],'pk-vi');
  face(fl,k,[x,y+D,H],[W,0,0],[0,0,-H],'pk-cr',`<img src="${IMG.wm}" alt="" style="position:absolute;left:${px(W*.24,k)};top:${px(H*.2,k)};width:${px(W*.52,k)}">`);
  face(fl,k,[x+W,y+D,H],[0,-D,0],[0,0,-H],'pk-cr');
  face(fl,k,[x,y,H],[0,D,0],[0,0,-H],'pk-cr');
  face(fl,k,[x,y+D*c,H+D*s2],[W,0,0],[0,-D*c,-D*s2],'pk-vi',`<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:${px(.8,k)};color:#F7EEDD;text-align:center"><img src="${IMG.heartc}" alt="" style="width:${px(5,k)}"><div style="font:800 ${px(1.5,k)}/1.15 Outfit;letter-spacing:.04em">HECHO CON CARIÑO,<br>PARA COMPARTIR</div><img src="${IMG.pmc}" alt="" style="width:${px(9,k)};margin-top:${px(.6,k)}"></div>`);
  face(fl,k,[x+W,y+D*c,H+D*s2],[-W,0,0],[0,-D*c,-D*s2],'pk-cr');
  // closed box beside
  box(fl,k,{x:x+W+3,y:y+D-15,W:15,D:15,H:8,top:'pk-cr',side:'pk-cr',lid:2,topHtml:k=>`<img src="${IMG.heartv}" alt="" style="position:absolute;left:${px(3.5,k)};top:${px(2.6,k)};width:${px(8,k)}"><img src="${IMG.pm}" alt="" style="position:absolute;left:${px(2.5,k)};top:${px(9.5,k)};width:${px(10,k)}">`});
 }},
};
const stages=[...document.querySelectorAll('.pk-stage')];
for(const st of stages){const c=S[st.dataset.pk];
 const sc=document.createElement('div');sc.className='pk-scene';sc.style.width=c.w+'px';sc.style.height=c.h+'px';
 const fl=document.createElement('div');fl.className='pk-floor';
 fl.style.transform=`translate(${c.w/2}px,${c.h/2+c.dy}px) rotateX(${c.rx}deg) rotateZ(${c.rz}deg)`;
 st.style.setProperty('--ps',(9*c.k)+'px');
 sc.appendChild(fl);st.appendChild(sc);c.build(fl,c.k);c.sc=sc;}
const fit=()=>{for(const st of stages){const c=S[st.dataset.pk];const s=Math.min(st.clientWidth/c.w,st.clientHeight/c.h);c.sc.style.transform=`scale(${s}) translate(${-c.w/2}px,${-c.h/2}px)`}};
const ro=new ResizeObserver(fit);stages.forEach(s=>ro.observe(s));fit();
const rp=document.getElementById('pk-rp'),g=document.getElementById('pk-rtext');
if(rp&&g){let out='';
 for(const [t,at] of [['t',40],['w',215],['t',335],['w',505]]){const p=rp.getPointAtLength(at),q2=rp.getPointAtLength(at+1),ang=Math.atan2(q2.y-p.y,q2.x-p.x)*180/Math.PI;
  out+=t==='w'?`<image href="__PMA__" x="-46" y="-9" width="92" height="17" transform="translate(${p.x} ${p.y}) rotate(${ang})"/>`:`<text font-family="GV" font-size="25" fill="#D9B97A" text-anchor="middle" dominant-baseline="central" transform="translate(${p.x} ${p.y}) rotate(${ang})">Hecho con cariño</text>`}
 for(const at of [128,425]){const p=rp.getPointAtLength(at);out+=`<image href="__HEARTA__" x="${p.x-10}" y="${p.y-7}" width="20" height="14"/>`}
 g.innerHTML=out;}
}

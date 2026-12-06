import re,runpy
# get R (svgs + data uris) from manual builder
ns=runpy.run_path('build_manual.py')
R=ns['R']
h=open('tpl.html').read()
def between(a,b,new):
    global h
    i=h.index(a);j=h.index(b,i);h=h[:i]+new+h[j:]
CSS=r'''
/* ---- added in v4 ---- */
:root{--pist:#A9B77E}
.xfloor{position:relative;width:52em;height:36em;transform-style:preserve-3d;transform:translate(2em,2em) rotateX(57deg) rotateZ(-34deg)}
.trio .scene{font-size:clamp(6.5px,1.05vw,12.5px)}
.cake{--w:17em;--d:17em;--h:15em;left:1em;top:2em}
.cake>i{background:url(__NOISE__),#FBF6EC}
.cake .fr{display:grid;place-items:center}.cake .fr .lg{width:52%}
.cake .band{position:absolute;left:0;right:0;bottom:0;height:16%;background:repeating-linear-gradient(90deg,#7A0A1C 0 1em,#FBF6EC 1em 2em)}
.cake .rt .band{left:auto;top:0;bottom:0;right:0;width:16%;height:auto;background:repeating-linear-gradient(0deg,#7A0A1C 0 1em,#FBF6EC 1em 2em)}
.cake .bt{display:grid;place-items:center}
.cake .bt .win{width:56%;aspect-ratio:1;border-radius:50%;background:radial-gradient(circle at 40% 35%,#fff9,#f2c9c4 55%,#d9a19a);box-shadow:inset 0 0 0 .5em #7A0A1C}
.ck{--w:22em;--d:12em;--h:5em;left:21em;top:20em;transform:rotateZ(10deg)}
.ck>i,.ck .bt{background:url(__NOISE__),#7A0A1C}
.ck .bt{display:grid;place-items:center}.ck .bt img{width:62%}
.ck .fr,.ck .bk{background:url(__NOISE__),repeating-linear-gradient(90deg,#7A0A1C 0 .9em,#F7EEDD .9em 1.8em)}
.ck .rt,.ck .lf{background:url(__NOISE__),repeating-linear-gradient(0deg,#7A0A1C 0 .9em,#F7EEDD .9em 1.8em)}
.mini{--w:9em;--d:9em;--h:9em;left:32em;top:1em}
.mini>i{background:url(__NOISE__),#F2C9C4}
.mini .fr,.mini .bt{display:grid;place-items:center}.mini .fr img{width:54%}.mini .bt img{width:70%}
.trio{background:radial-gradient(120% 90% at 50% 15%,#fbeee0 0,#f0d6c2 60%,#e2bca4 100%)}
/* new business card */
.xc{position:absolute;width:21em;height:12em;border-radius:.5em;box-shadow:.8em 1.4em 2.4em #0009,.1em .2em .3em #0006;overflow:hidden}
.xc::after{content:"";position:absolute;inset:0;background:url(__NOISE__);pointer-events:none}
.xc.f{left:15em;top:1em;transform:translateZ(.3em) rotateZ(8deg);background:#7A0A1C;display:grid;place-items:center}
.xc.f .circ{width:9.6em;aspect-ratio:1;border-radius:50%;border:.18em dotted #F1D9B5;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:.45em}
.xc.f .ic{width:3.6em}.xc.f .w{width:7.6em}
.xc.f .corner{position:absolute;font:600 .55em Outfit;letter-spacing:.2em;color:#F7EEDDaa}
.xc.b{left:1em;top:10em;transform:rotateZ(-6deg);background:#FBF6EC;display:grid;grid-template-columns:1.5fr 1fr;align-items:center;gap:1.2em;padding:1.3em 1.5em 1.9em}
.xc.b .wm{width:100%;margin-bottom:.4em}
.xc.b .row{display:flex;gap:.5em;align-items:center;font:400 .74em/1.3 Outfit;margin:.32em 0;color:#3B1A14}
.xc.b .row svg{width:1.15em;flex:none}
.xc.b .qr{width:100%;mix-blend-mode:multiply}
.xc.b .q small{display:block;text-align:center;font:600 .55em Outfit;color:#7A0A1C;margin-top:.3em}
.xc.b .strip{position:absolute;left:0;right:0;bottom:0;height:.85em;background:repeating-linear-gradient(90deg,#7A0A1C 0 .85em,#FBF6EC .85em 1.7em)}
/* mocks */
.mk svg{width:84%;height:auto}
/* loyalty */
.loyw{display:flex;flex-direction:column;gap:6%;width:76%}
.lc{aspect-ratio:1.75;border-radius:10px;box-shadow:0 14px 30px #0005;position:relative;overflow:hidden;padding:5% 6%}
.lc::after{content:"";position:absolute;inset:0;background:url(__NOISE__);pointer-events:none}
.lc.front{background:#7A0A1C;display:grid;place-items:center;color:#F7EEDD;transform:rotate(-3deg)}
.lc.front .in{display:flex;flex-direction:column;align-items:center;gap:6px}
.lc.front .in img.w{width:62%}
.lc.front .in span{font:600 clamp(8px,1vw,12px) Outfit;letter-spacing:.14em}
.lc.back{background:#FBF6EC;display:flex;flex-direction:column;justify-content:space-between;transform:rotate(2deg)}
.lc.back .tt{font:800 clamp(10px,1.25vw,15px)/1.2 Outfit;color:#7A0A1C}
.lc.back .tt small{display:block;font:400 clamp(7px,.8vw,10px) Outfit;color:#3B1A14;margin-top:2px}
.stamps{display:grid;grid-template-columns:repeat(5,1fr);gap:4%}
.stamps span{aspect-ratio:1;border-radius:50%;border:1.5px dashed #7A0A1C66;display:grid;place-items:center}
.stamps span.on{border:0;background:#7A0A1C}.stamps span.on img{width:62%}
.stamps span.gift{border:1.5px solid #7A0A1C;background:#F2C9C4;font:800 clamp(6px,.7vw,9px)/1 Outfit;color:#7A0A1C}
.lc .strip{position:absolute;left:0;right:0;bottom:0;height:6px;background:repeating-linear-gradient(90deg,#7A0A1C 0 6px,#FBF6EC 6px 12px)}
/* sticker sheet */
.sheet{display:grid;grid-template-columns:repeat(4,1fr);gap:4%;width:84%}
.sheet svg{width:100%}
/* instagram */
.igt{display:grid;grid-template-columns:1fr 1fr;gap:4%;align-items:center;padding:0 6%}
.prof{background:#fff;border-radius:22px;padding:5%;box-shadow:0 20px 40px #0006;color:#222}
.prof .hd{display:flex;align-items:center;gap:6%}
.prof .av{width:28%;aspect-ratio:1;border-radius:50%;padding:3px;background:conic-gradient(#7A0A1C,#F2C9C4,#7A0A1C);flex:none}
.prof .av img{width:100%;height:100%;border-radius:50%;border:3px solid #fff}
.prof .st{display:flex;gap:10%;font:400 clamp(8px,.9vw,11px)/1.2 Outfit;text-align:center}.prof .st b{display:block;font:800 clamp(11px,1.3vw,15px) Outfit}
.prof .bio{font:400 clamp(9px,1vw,12px)/1.45 Outfit;margin:4% 0}.prof .bio b{font-weight:600}
.prof .hl{display:flex;justify-content:space-between}
.prof .hl div{width:15%;text-align:center;font:400 clamp(6px,.75vw,9px) Outfit}
.prof .hl i{display:grid;place-items:center;aspect-ratio:1;border-radius:50%;margin-bottom:4px;box-shadow:0 0 0 2px #fff,0 0 0 3px #ddd}
.prof .hl svg{width:60%}
.feed{display:grid;grid-template-columns:repeat(3,1fr);gap:3px;box-shadow:0 20px 40px #0006}
.feed>*{aspect-ratio:4/5;overflow:hidden;position:relative}
.feed img.ph{width:100%;height:100%;object-fit:cover}
.ft{display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:10%;gap:4px}
.ft .q{font:800 clamp(9px,1.25vw,15px)/1.15 Outfit}
.ft small{font:600 clamp(6px,.65vw,8px) Outfit;letter-spacing:.1em;opacity:.8}
.pst{background:repeating-linear-gradient(90deg,#f6d9d5 0 12px,#FBF6EC 12px 24px)}
/* dont */
.dont{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));width:100%;height:100%}
.dont>div{display:flex;align-items:center;justify-content:center;padding:14%;position:relative;border-right:1px solid #7A0A1C1a}
.dont .bad{position:absolute;right:10%;top:12%;width:28px;height:28px;border-radius:50%;background:#7A0A1C;color:#F7EEDD;display:grid;place-items:center;font:800 15px Outfit}
.dontw{aspect-ratio:3/1}.dont>div{padding:10% 16%}.dont .cp{position:absolute;bottom:7%;left:0;right:0;text-align:center;font:600 12px Outfit;color:#7A0A1C}
@media(max-width:600px){.trio .scene{font-size:1.9vw}.igt{aspect-ratio:auto;grid-template-columns:1fr;padding:56px 8% 32px;gap:20px}.dont{grid-template-columns:repeat(2,1fr)}.dontw{aspect-ratio:1}}
'''
h=h.replace('/* tote */',CSS+'/* tote */')
# palette with 6 colors
between('<section class="t" aria-label="Paleta de color">','<section class="t full pat"','''<section class="t" aria-label="Paleta de color">
 <div class="pal" style="grid-template-rows:repeat(6,1fr)">
  <div style="background:#7A0A1C;color:#F7EEDD"><span>Vino Postresuki</span><small>#7A0A1C</small></div>
  <div style="background:#F7EEDD"><span>Crema merengue</span><small>#F7EEDD</small></div>
  <div style="background:#EBB7B0"><span>Rosa betún</span><small>#EBB7B0</small></div>
  <div style="background:#E8C9A0"><span>Arena galleta</span><small>#E8C9A0</small></div>
  <div style="background:#A9B77E"><span>Pistache · solo un toque</span><small>#A9B77E</small></div>
  <div style="background:#3B1A14;color:#F7EEDD"><span>Cacao</span><small>#3B1A14</small></div>
 </div>
</section>

''')
# new business card
between('<section class="t full desk" aria-label="Tarjeta de presentación">','<section class="t rosa" style="background:linear-gradient(#efc2bb','''<section class="t full desk" aria-label="Tarjeta de presentación">
 <span class="lbl" style="color:var(--crema)">Tarjeta de presentación</span>
 <div class="scene"><div class="floor2" style="transform:rotateX(50deg) rotateZ(-22deg)">
  <div class="xc b">
   <div><img class="wm" src="__WMV__" alt="El Postresuki">
    <div class="row"><svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2z" fill="none" stroke="#7A0A1C" stroke-width="2"/></svg>33 2384 5782</div>
    <div class="row"><svg viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="#7A0A1C" stroke-width="2"/><circle cx="12" cy="12" r="4" fill="none" stroke="#7A0A1C" stroke-width="2"/><circle cx="17.3" cy="6.7" r="1.2" fill="#7A0A1C"/></svg>@el_postresuki</div>
    <div class="row"><svg viewBox="0 0 24 24"><path d="M12 21s-8-5.3-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 5.7-8 11-8 11z" fill="#7A0A1C"/></svg>Pedidos con 1 a 5 días</div>
   </div>
   <div class="q"><img class="qr" src="__QR__" alt="QR a Instagram"><small>Escanéame</small></div>
   <span class="strip"></span>
  </div>
  <div class="xc f"><span class="corner" style="left:1.4em;top:1.2em">EST.</span><span class="corner" style="right:1.4em;top:1.2em">2018</span><div class="circ"><img class="ic" src="__HEARTC__" alt=""><img class="w" src="__WMC__" alt="El Postresuki"></div></div>
 </div></div>
</section>

''')
NEW='''<section class="t full trio" aria-label="Cajas de pastel, galletas y minicake">
 <span class="lbl" style="color:var(--vino);z-index:2">Cajas de pastel, galletas y minicake</span>
 <div class="scene"><div class="xfloor">
  <div class="cast" style="left:1.5em;top:2.5em;width:18em;height:18em;transform:translate(1.6em,1.8em)"></div>
  <div class="cast" style="left:21em;top:20em;width:22em;height:12em;transform:translate(1em,1.4em) rotate(10deg)"></div>
  <div class="cast" style="left:32em;top:1em;width:9.5em;height:9.5em;transform:translate(1em,1.2em)"></div>
  <div class="box cake"><i class="bk"></i><i class="lf"></i><i class="fr"><img class="lg" src="__LOGO__" alt=""><span class="band"></span></i><i class="rt"><span class="band"></span></i><i class="bt"><span class="win"></span></i></div>
  <div class="box ck"><i class="bk"></i><i class="lf"></i><i class="fr"></i><i class="rt"></i><i class="bt"><img src="__PMC__" alt=""></i></div>
  <div class="box mini"><i class="bk"></i><i class="lf"></i><i class="fr"><img src="__HEARTV__" alt=""></i><i class="rt"></i><i class="bt"><img src="__WMV__" alt=""></i></div>
 </div></div>
</section>

<section class="t mk" style="background:#EBB7B0"><span class="lbl">Faja para crookies</span>{{CROOKIE_SVG}}</section>

<section class="t mk" style="background:#efe3d3"><span class="lbl" style="color:var(--vino)">Etiqueta de regalo</span>{{TAG_SVG}}</section>

<section class="t cacao"><span class="lbl">Tarjeta de fidelidad</span>
 <div class="loyw">
  <div class="lc front"><div class="in"><img src="__HEARTC__" alt="" style="width:22%"><img class="w" src="__WMC__" alt="El Postresuki"><span>CLUB DE DULCES</span></div></div>
  <div class="lc back"><div class="tt">Junta 8 corazones y el siguiente postre va por nuestra cuenta<small>Un sello por pedido · Nombre: ______________</small></div><div class="stamps" id="stamps"></div><span class="strip"></span></div>
 </div>
</section>

<section class="t crema"><span class="lbl" style="color:var(--vino)">Stickers</span><div class="sheet" id="sheet"></div></section>

<section class="t full vino igt" aria-label="Instagram">
 <span class="lbl">Instagram</span>
 <div class="prof">
  <div class="hd"><div class="av"><img src="__LOGO__" alt=""></div><div class="st"><div><b>—</b>posts</div><div><b>3,211</b>seguidores</div><div><b>—</b>seguidos</div></div></div>
  <div class="bio"><b>El Postresuki</b><br>Repostería creativa desde 2018 🎂<br>Pasteles, minicakes, galletas y crookies personalizados<br>📲 Pedidos por WhatsApp 33 2384 5782</div>
  <div class="hl" id="hl"></div>
 </div>
 <div class="feed">
  <img class="ph" src="__F1__" alt=""><div class="ft" style="background:#7A0A1C;box-shadow:inset 0 0 0 1px #F7EEDD33"><img src="__WMC__" alt="" style="width:86%"><small style="color:#F7EEDD">UN DETALLITO BIEN DULCE</small></div><img class="ph" src="__CRK__" alt="">
  <div class="ft pst"><div class="q" style="color:#7A0A1C">¿Cómo pedir?</div><small style="color:#3B1A14">MENSAJE · COTIZA · ¡LISTO!</small></div><img class="ph" src="__F2__" alt=""><div class="ft" style="background:#EBB7B0"><img src="__HEARTV__" alt="" style="width:44%"><div class="q" style="color:#7A0A1C">Crookies<br>todo el finde</div></div>
  <img class="ph" src="__F3__" alt=""><div class="ft" style="background:#F7EEDD"><div class="q" style="color:#7A0A1C">Pide con<br>1 a 5 días</div><small style="color:#3B1A14">AGENDA TU FECHA</small></div><img class="ph" src="__F4__" alt="">
 </div>
</section>

<section class="t mk" style="background:#EBB7B0"><span class="lbl">Mandil</span>{{APRON_SVG}}</section>

<section class="t mk vino"><span class="lbl">Stickers de cierre</span>{{STICK_SVG}}</section>

'''
i=h.index('<section class="t vino type">');h=h[:i]+NEW+h[i:]
DONT='''
<section class="t full crema dontw" aria-label="Lo que no se hace con el logo">
 <span class="lbl" style="color:var(--vino);z-index:2">Lo que no se hace</span>
 <div class="dont">
  <div><img src="__LOGO__" alt="" style="transform:scaleX(1.35);width:70%"><span class="bad">✕</span><span class="cp">Estirarlo</span></div>
  <div><img src="__LOGO__" alt="" style="filter:hue-rotate(150deg) saturate(1.6)"><span class="bad">✕</span><span class="cp">Cambiar colores</span></div>
  <div><span style="font:italic 700 clamp(16px,2.2vw,26px) Georgia,serif;color:var(--vino);text-align:center">El Postresuki</span><span class="bad">✕</span><span class="cp">Otra letra</span></div>
  <div style="background:url(__F4__) center/cover"><img src="__HEARTV__" alt="" style="opacity:.75"><span class="bad">✕</span><span class="cp" style="background:#F7EEDDdd;padding:4px 0">Fondo revuelto</span></div>
 </div>
</section>
'''
i=h.index('</main>');h=h[:i]+DONT+h[i:]
JS='''
{
 const H='__HEARTC__';
 const st=document.getElementById('stamps');let sh='';for(let i=0;i<8;i++)sh+=i<3?`<span class="on"><img src="${H}" alt=""></span>`:'<span></span>';st.innerHTML=sh+'<span class="gift">¡GRATIS!</span>';
 const S=%s;document.getElementById('sheet').innerHTML=S.map(s=>s[1]).join('');
 const HI=%s;const hl=[['Pasteles',0,'#EBB7B0'],['Galletas',1,'#F7EEDD'],['Crookies',2,'#A9B77E66'],['Cupcakes',3,'#EBB7B0'],['Pedidos',4,'#F7EEDD'],['Clientes',5,'#EBB7B0']];
 document.getElementById('hl').innerHTML=hl.map(x=>`<div><i style="background:${x[2]}">${HI[x[1]]}</i>${x[0]}</div>`).join('');
}
</script>'''%(R['STICKERS'],R['HLICONS'])
h=h.replace('</script>\n</body>',JS+'\n</body>',1)
for k in ['CROOKIE_SVG','TAG_SVG','STICK_SVG','APRON_SVG']:h=h.replace('{{'+k+'}}',R[k])
open('tpl4.html','w').write(h)
b=open('build.py').read()
b=b.replace("open('tpl.html')","open('tpl4.html')").replace("open('branding.html','w')","open('branding4.html','w')")
b=b.replace("'__QR__'","'__F1__':u('a/f_minicakes3.jpg','image/jpeg'),'__F2__':u('a/f_circo.jpg','image/jpeg'),'__F3__':u('a/f_cupcakes.jpg','image/jpeg'),'__F4__':u('a/f_xmas.jpg','image/jpeg'),'__CRK__':u('a/crookie.jpg','image/jpeg'),'__QR__'",1)
open('build4.py','w').write(b)

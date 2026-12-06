h=open('tpl.html').read()
def between(s,a,b):
    i=h.index(a);j=h.index(b,i)
    return h[:i]+s+h[j:]
CSS='''
/* ---- mockups 3D ---- */
.studio{background:radial-gradient(120% 90% at 50% 20%,#f3e3cf 0,#e2c6a2 60%,#cfae86 100%)}
.scene{font-size:clamp(6px,1.12vw,13.5px);perspective:140em;width:100%;height:100%;display:grid;place-items:center}
.floor{position:relative;width:36em;height:30em;transform-style:preserve-3d;transform:rotateX(57deg) rotateZ(-36deg)}
.box{position:absolute;transform-style:preserve-3d}
.box>i{position:absolute;left:0;top:0;display:block;background-blend-mode:multiply}
.box>i::after{content:"";position:absolute;inset:0;background:var(--sh,transparent)}
.box .bt{width:var(--w);height:var(--d);transform:translateZ(var(--h))}
.box .fr{width:var(--w);height:var(--h);top:calc(var(--d) - var(--h));transform-origin:bottom;transform:rotateX(-90deg);--sh:linear-gradient(#0000,#0002)}
.box .bk{width:var(--w);height:var(--h);transform-origin:top;transform:rotateX(90deg)}
.box .rt{width:var(--h);height:var(--d);left:var(--w);transform-origin:left;transform:rotateY(-90deg);--sh:linear-gradient(90deg,#0004,#0002)}
.box .lf{width:var(--h);height:var(--d);left:calc(-1 * var(--h));transform-origin:right;transform:rotateY(90deg);--sh:#0003}
.cast{position:absolute;border-radius:1em;background:#3b1a14;opacity:.45;filter:blur(1.6em)}
.nz{background-image:url(__NOISE__)}
/* big cake box */
.b1{--w:20em;--d:20em;--h:9em;left:2em;top:4em}
.b1 .fr,.b1 .bk{background:url(__NOISE__),repeating-linear-gradient(90deg,#7A0A1C 0 1.1em,#F7EEDD 1.1em 2.2em)}
.b1 .rt,.b1 .lf{background:url(__NOISE__),repeating-linear-gradient(0deg,#7A0A1C 0 1.1em,#F7EEDD 1.1em 2.2em)}
.b1 .bt{background:url(__NOISE__),linear-gradient(135deg,#fbf4e8,#efe2cc)}
.rib{position:absolute;background:linear-gradient(90deg,#5e0715,#8d1226 45%,#6a0a19);box-shadow:0 0 .4em #0004}
.b1 .seal{position:absolute;left:50%;top:50%;width:7.5em;transform:translate(-50%,-50%) rotate(28deg);border-radius:50%;box-shadow:0 .3em .8em #0005}
/* small box */
.b2{--w:13em;--d:9em;--h:5em;left:21em;top:19em;transform:rotateZ(14deg)}
.b2 .bt{background:url(__NOISE__),radial-gradient(circle,#7A0A1C55 .16em,transparent .2em) 0 0/1.2em 1.2em,#E8C9A0;display:grid;place-items:center}
.b2 .bt img{width:78%;transform:rotate(90deg)}
.b2 .fr,.b2 .bk{background:url(__NOISE__),#d9b78c}
.b2 .rt,.b2 .lf{background:url(__NOISE__),#d9b78c}
.b2 .fr{display:grid;place-items:center}.b2 .fr img{width:30%;transform:rotate(180deg) scaleX(-1)}
/* cards */
.desk{background:radial-gradient(110% 90% at 30% 10%,#5a2a20 0,#3B1A14 55%,#2a1410 100%)}
.floor2{position:relative;width:40em;height:28em;transform-style:preserve-3d;transform:rotateX(52deg) rotateZ(-24deg)}
.bc{position:absolute;width:21em;height:12em;border-radius:.5em;transform-style:preserve-3d;box-shadow:.8em 1.4em 2.4em #0009,.1em .2em .3em #0006}
.bc::before{content:"";position:absolute;inset:0;border-radius:inherit;background:url(__NOISE__);opacity:.9;pointer-events:none}
.bc.f{left:15em;top:2em;transform:translateZ(.35em) rotateZ(8deg);background:linear-gradient(135deg,#8a0f23,#6b0818);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:.7em}
.bc.f .ring{position:absolute;inset:.9em;border-radius:.35em;border:.22em dotted #f1d9b5}
.bc.f .ic{width:4.6em}.bc.f .w{width:12em}.bc.f .sub{width:8.5em;opacity:.9}
.bc.b{left:2em;top:10em;transform:rotateZ(-6deg);background:linear-gradient(135deg,#fbf5ea,#efe3cf);display:grid;grid-template-columns:1.45fr auto 1fr;align-items:center;gap:1.2em;padding:1.4em 1.6em 2em;color:#3B1A14}
.bc.b .wm{width:100%}
.bc.b p{margin:.45em 0 0;font:400 .78em/1.55 Outfit}.bc.b p b{font-weight:600}
.bc.b i{width:1px;height:68%;background:#3B1A14;opacity:.4}
.bc.b .qr{width:100%;mix-blend-mode:multiply}
.bc.b .strip{position:absolute;left:0;right:0;bottom:0;height:.9em;border-radius:0 0 .5em .5em;background:repeating-linear-gradient(90deg,#7A0A1C 0 .9em,#F7EEDD .9em 1.8em)}
.flat{display:flex;gap:4%;width:88%;justify-content:center;margin-top:-6%}
.flat>div{width:46%}
@media(max-width:600px){.scene{font-size:2.3vw}}
'''
h=h.replace('/* tote */',CSS+'/* tote */')
BOX='''<section class="t studio"><span class="lbl" style="color:var(--vino)">Cajas</span>
 <div class="scene"><div class="floor">
  <div class="cast" style="left:3em;top:5em;width:21em;height:21em;transform:translate(1.4em,1.6em)"></div>
  <div class="cast" style="left:21em;top:19em;width:13.5em;height:9.5em;transform:translate(1em,1.2em) rotate(14deg)"></div>
  <div class="box b1"><i class="bk"></i><i class="lf"></i><i class="fr"></i><i class="rt"></i>
   <i class="bt"><span class="rib" style="left:46%;top:0;width:8%;height:100%"></span><span class="rib" style="top:46%;left:0;height:8%;width:100%;background:linear-gradient(#5e0715,#8d1226 45%,#6a0a19)"></span><img class="seal" src="__LOGO__" alt="Caja con listón y sello"></i></div>
  <div class="box b2"><i class="bk"></i><i class="lf"></i><i class="fr"><img src="__HEARTV__" alt=""></i><i class="rt"></i><i class="bt"><img src="__PMV__" alt="Caja chica con el nombre"></i></div>
 </div></div>
</section>

'''
h=between(BOX,'<section class="t vino"><span class="lbl">Cajas</span>','<section class="t"><span class="lbl" style="color:#fff;z-index:2">Sello en producto</span>')
CARD='''<section class="t full desk" aria-label="Tarjeta de presentación">
 <span class="lbl" style="color:var(--crema)">Tarjeta de presentación</span>
 <div class="scene"><div class="floor2">
  <div class="bc b">
   <div><img class="wm" src="__WMV__" alt="El Postresuki">
    <p>Repostería creativa</p>
    <p><b>WhatsApp</b> 33 2384 5782<br><b>Instagram</b> @el_postresuki<br><b>Pedidos</b> de 1 a 5 días antes</p></div>
   <i></i><img class="qr" src="__QR__" alt="Código QR a Instagram"><span class="strip"></span>
  </div>
  <div class="bc f"><span class="ring"></span><img class="ic" src="__HEARTC__" alt=""><img class="w" src="__WMC__" alt="El Postresuki"><img class="sub" src="__SUBA__" alt="Reposteria Creativa"></div>
 </div></div>
</section>

'''
h=between(CARD,'<section class="t full cacao cards"','<section class="t rosa"><span class="lbl">Bolsa</span>')
TOTE='''<section class="t rosa" style="background:linear-gradient(#efc2bb,#e2a79f)"><span class="lbl">Bolsa de tela</span>
 <svg class="tote" viewBox="0 0 300 340" aria-label="Bolsa de tela">
  <defs>
   <linearGradient id="tg" x1="0" x2="1"><stop offset="0" stop-color="#e9dcc6"/><stop offset=".18" stop-color="#f7eedd"/><stop offset=".7" stop-color="#f4e9d6"/><stop offset="1" stop-color="#dccbb0"/></linearGradient>
   <linearGradient id="hg" x1="0" x2="1"><stop offset="0" stop-color="#d9c7aa"/><stop offset=".5" stop-color="#f3e8d4"/><stop offset="1" stop-color="#d4c1a3"/></linearGradient>
   <filter id="fab"><feTurbulence type="fractalNoise" baseFrequency="1.4" numOctaves="2" result="n"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="table" tableValues="0 .12"/></feComponentTransfer><feComposite in2="SourceGraphic" operator="in"/><feBlend in="SourceGraphic" mode="multiply"/></filter>
   <filter id="ds" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="6" dy="14" stdDeviation="10" flood-color="#5a2a20" flood-opacity=".35"/></filter>
  </defs>
  <g filter="url(#ds)">
   <path d="M98 100 C96 30 204 30 202 100" fill="none" stroke="url(#hg)" stroke-width="13" stroke-linecap="round"/>
   <path d="M102 100 C100 44 200 44 198 100" fill="none" stroke="#000" stroke-opacity=".08" stroke-width="2"/>
   <path d="M44 96 Q150 90 256 96 L270 326 Q150 334 30 326 Z" fill="url(#tg)" filter="url(#fab)"/>
  </g>
  <path d="M44 96 Q150 90 256 96 L257 112 Q150 106 43 112Z" fill="#000" opacity=".06"/>
  <path d="M90 140 Q110 230 96 320" stroke="#000" stroke-opacity=".05" stroke-width="10" fill="none"/>
  <path d="M215 120 Q200 220 222 322" stroke="#fff" stroke-opacity=".25" stroke-width="8" fill="none"/>
  <g transform="translate(150 222) rotate(-10)">
   <image href="__PMV__" x="-98" y="-40" width="196" height="35" style="mix-blend-mode:multiply"/>
   <text text-anchor="middle" font-family="Outfit" font-weight="600" font-size="10.5" letter-spacing="2" fill="#7A0A1C" y="20">UN DETALLITO BIEN DULCE</text>
  </g>
 </svg>
</section>

'''
h=between(TOTE,'<section class="t rosa"><span class="lbl">Bolsa</span>','<section class="t crema"><span class="lbl" style="color:var(--vino)">Sello / sticker</span>')
BAG='''<section class="t" style="background:linear-gradient(#f7eedd,#ead8bd)"><span class="lbl" style="color:var(--vino)">Bolsa de papel y sello</span>
 <svg class="badge" viewBox="0 0 300 330" aria-label="Bolsa de papel cerrada con sello" style="width:66%">
  <defs>
   <linearGradient id="pg" x1="0" x2="1"><stop offset="0" stop-color="#7A0A1C"/><stop offset=".08" stop-color="#8f1428"/><stop offset=".85" stop-color="#7f0c1f"/><stop offset="1" stop-color="#5e0715"/></linearGradient>
   <linearGradient id="fg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7eedd"/><stop offset="1" stop-color="#e3d2b6"/></linearGradient>
   <filter id="pap"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="table" tableValues="0 .14"/></feComponentTransfer><feComposite in2="SourceGraphic" operator="in"/><feBlend in="SourceGraphic" mode="multiply"/></filter>
   <filter id="ds2" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="8" dy="16" stdDeviation="11" flood-color="#5a2a20" flood-opacity=".35"/></filter>
   <path id="cir" d="M0 0 m-38 0 a38 38 0 1 1 76 0 a38 38 0 1 1 -76 0"/>
  </defs>
  <g filter="url(#ds2)">
   <path d="M70 70 L230 70 L240 318 L60 318 Z" fill="url(#pg)" filter="url(#pap)"/>
   <path d="M66 52 L234 52 L236 112 L64 112 Z" fill="url(#fg)" filter="url(#pap)"/>
  </g>
  <path d="M64 112 L236 112 L236 118 L64 118Z" fill="#000" opacity=".18"/>
  <path d="M66 52 L234 52 L234 58 L66 58Z" fill="#fff" opacity=".35"/>
  <path d="M84 125 L80 316" stroke="#000" stroke-opacity=".12" stroke-width="2"/><path d="M216 125 L220 316" stroke="#000" stroke-opacity=".12" stroke-width="2"/>
  <image href="__PMC__" x="80" y="214" width="140" height="25"/>
  <image href="__SUBC__" x="104" y="244" width="92" height="12" opacity=".85"/>
  <g transform="translate(150 112)">
   <circle r="48" fill="#3B1A14" opacity=".25" transform="translate(2 4)"/>
   <circle r="48" fill="#7A0A1C" stroke="#F7EEDD" stroke-width="3"/>
   <circle r="43" fill="none" stroke="#F7EEDD" stroke-width="1.2" stroke-dasharray="1.5 4" stroke-linecap="round"/>
   <text font-family="Outfit" font-weight="600" font-size="7.6" letter-spacing="1.6" fill="#F7EEDD"><textPath href="#cir">HECHO A MANO · REPOSTERÍA CREATIVA · DESDE 2018 ·</textPath></text>
   <image href="__HEARTC__" x="-22" y="-16" width="44" height="32"/>
  </g>
 </svg>
</section>

'''
h=between(BAG,'<section class="t crema"><span class="lbl" style="color:var(--vino)">Sello / sticker</span>','<section class="t vino type">')
open('tpl.html','w').write(h)
b=open('build.py').read()
if '__NOISE__' not in b:
    b=b.replace("'__QR__'","'__NOISE__':u('a/noise.png','image/png'),'__SUBA__':u('a/sub_arena.png','image/png'),'__SUBC__':u('a/sub_crema.png','image/png'),'__QR__'")
open('build.py','w').write(b)

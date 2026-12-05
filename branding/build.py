import json
P=json.load(open('paths.json'))
LD,LW,LH=P['logo']['d'],P['logo']['w'],P['logo']['h']
BD,BW,BH=P['B']['d'],P['B']['w'],P['B']['h']
def logo(color,w): return f'<svg viewBox="0 0 {LW} {LH}" style="width:{w}px;display:block" ><path fill="{color}" fill-rule="evenodd" d="{LD}"/></svg>'
def B(color,h): return f'<svg viewBox="0 0 {BW} {BH}" style="height:{h}px;display:block"><path fill="{color}" fill-rule="evenodd" d="{BD}"/></svg>'
def circ(bg,fg,d): return f'<div style="width:{d}px;height:{d}px;border-radius:50%;background:{bg};display:flex;align-items:center;justify-content:center">{logo(fg,int(d*.74))}</div>'
SP='M0,-10C1,-2 2,-1 10,0C2,1 1,2 0,10C-1,2 -2,1 -10,0C-2,-1 -1,-2 0,-10Z'
def spark(c,s): return f'<svg viewBox="-10 -10 20 20" style="width:{s}px;height:{s}px;display:inline-block;vertical-align:middle"><path fill="{c}" d="{SP}"/></svg>'
def seal(bg,fg,d,txt='BELA BEAUTY STUDIO ✦ NAIL ARTIST ✦ GUADALAJARA ✦ '):
    return f'''<svg viewBox="0 0 200 200" style="width:{d}px;height:{d}px;display:block">
<defs><path id="c{d}{bg[1:]}" d="M100,100 m-74,0 a74,74 0 1,1 148,0 a74,74 0 1,1 -148,0"/></defs>
<path fill="{bg}" d="M100,4 {''.join(f'L{100+96*__import__("math").cos(__import__("math").pi*2*i/48-1.5708):.1f},{100+96*__import__("math").sin(__import__("math").pi*2*i/48-1.5708):.1f} L{100+92*__import__("math").cos(__import__("math").pi*2*(i+.5)/48-1.5708):.1f},{100+92*__import__("math").sin(__import__("math").pi*2*(i+.5)/48-1.5708):.1f} ' for i in range(48))}Z"/>
<circle cx="100" cy="100" r="86" fill="none" stroke="{fg}" stroke-width=".8" opacity=".6"/>
<circle cx="100" cy="100" r="60" fill="none" stroke="{fg}" stroke-width=".8" opacity=".6"/>
<text font-family="Montserrat" font-weight="500" font-size="10.5" letter-spacing="3.1" fill="{fg}"><textPath href="#c{d}{bg[1:]}">{txt}</textPath></text>
<svg x="70" y="52" width="60" height="96" viewBox="0 0 {BW} {BH}"><path fill="{fg}" fill-rule="evenodd" d="{BD}"/></svg></svg>'''
ALM='M0.5,0C0.86,0 1,0.32 1,0.56L1,1L0,1L0,0.56C0,0.32 0.14,0 0.5,0Z'
C=dict(salvia='#B7C0A6',olivo='#4A5240',leche='#F6F2EA',nude='#EAD3C8',cereza='#6B1E2B',salviac='#DCE1D1')
def almond(w,h,inner,style=''): return f'<div style="width:{w}px;height:{h}px;clip-path:url(#alm);{style}">{inner}</div>'
def photo(src,w,h,pos='center 65%'): return almond(w,h,f'<img src="img/{src}.jpg" style="width:100%;height:100%;object-fit:cover;object-position:{pos}">')
def label(t,c=C['olivo']): return f'<div class="lab" style="color:{c}">{t}</div>'
head=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="fonts/fonts.css"><style>
*{{box-sizing:border-box;margin:0;padding:0}} body{{background:#ddd;font-family:Montserrat;color:{C['olivo']}}}
.board{{width:1200px;background:{C['leche']};margin:0 auto 40px;overflow:hidden}}
.top{{display:flex;justify-content:space-between;padding:26px 48px;font-size:11px;letter-spacing:4px;font-weight:500}}
.lab{{font-size:11px;letter-spacing:4px;font-weight:500;text-transform:uppercase}}
.ser{{font-family:'Cormorant Garamond'}} .it{{font-family:'Cormorant Garamond';font-style:italic}}
.sec{{padding:56px 48px}} .row{{display:flex}} .ctr{{display:flex;align-items:center;justify-content:center;flex-direction:column}}
.h{{font-family:'Cormorant Garamond';font-size:44px;font-weight:400;line-height:1}}
.h i{{font-style:italic}}
.num{{font-size:11px;letter-spacing:4px;font-weight:500;margin-bottom:14px;opacity:.7}}
</style></head><body><svg width="0" height="0" style="position:absolute"><defs><clipPath id="alm" clipPathUnits="objectBoundingBox"><path d="{ALM}"/></clipPath></defs></svg>'''
def top(t): return f'<div class="top"><span>BELA BEAUTY STUDIO</span><span>{t}</span><span>GUADALAJARA · 2027</span></div>'
# ---------- LÁMINA 1: IDENTIDAD ----------
b1=f'''<div class="board" id="b1">{top('MANUAL DE IDENTIDAD · 01')}
<div style="background:{C['salvia']};height:640px;position:relative" class="ctr">
 <div class="lab" style="color:#fff;position:absolute;top:34px">Logo principal</div>
 {logo('#fff',720)}
 <div class="it" style="color:#fff;font-size:34px;position:absolute;bottom:40px">{spark('#fff',16)}&nbsp; Glow up, girl! &nbsp;{spark('#fff',16)}</div>
</div>
<div class="row" style="height:400px">
 <div class="ctr" style="flex:1;background:{C['leche']};gap:40px">{logo(C['olivo'],300)}{label('Versión lineal')}</div>
 <div class="ctr" style="flex:1;background:{C['cereza']};gap:40px">{logo(C['nude'],300)}{label('Sobre acento',C['nude'])}</div>
 <div class="ctr" style="flex:1;background:{C['olivo']};gap:30px">{circ(C['salvia'],'#fff',230)}{label('Sobre oscuro',C['salviac'])}</div>
</div>
<div class="sec" style="background:{C['nude']}">
 <div class="num">02 — SUBMARCAS</div><div class="h" style="margin-bottom:40px">La <i>B</i> que lo une todo</div>
 <div class="row" style="justify-content:space-between;align-items:flex-end">
  <div class="ctr" style="gap:22px;width:300px">{B(C['cereza'],230)}{label('Monograma')}</div>
  <div class="ctr" style="gap:22px;width:300px">{seal(C['olivo'],C['leche'],250)}{label('Sello')}</div>
  <div class="ctr" style="gap:22px;width:300px"><div style="width:200px;height:200px;border-radius:50%;background:{C['salvia']}" class="ctr">{B('#fff',130)}</div>{label('Foto de perfil')}</div>
 </div>
</div>
<div class="sec">
 <div class="num">03 — PALETA DE COLOR</div><div class="h" style="margin-bottom:40px">Salvia, leche <i>y un toque cereza</i></div>
 <div class="row" style="justify-content:space-between">
 {''.join(f'<div style="width:190px">{almond(190,250,almond(188,248,"",f"background:{h};margin:1px auto 0") if n=="Leche" else "",f"background:{'#D8D0C2' if n=='Leche' else h}")}<div class="ser" style="font-size:26px;margin-top:16px">{n}</div><div class="lab" style="margin-top:6px;opacity:.75">{h.upper()}</div><div style="font-size:12px;margin-top:10px;line-height:1.5;opacity:.85">{u}</div></div>' for n,h,u in [('Salvia',C['salvia'],'Color principal. Es el verde del logo.'),('Olivo',C['olivo'],'Textos y fondos oscuros. Da contraste.'),('Leche',C['leche'],'Fondo base. Aire y limpieza.'),('Nude',C['nude'],'Calidez, piel, feminidad.'),('Cereza',C['cereza'],'Acento. Como sus diseños en vino.')])}
 </div>
 <div class="row" style="margin-top:34px;height:16px;border-radius:8px;overflow:hidden"><div style="flex:40;background:{C['salvia']}"></div><div style="flex:25;background:{C['leche']};box-shadow:inset 0 0 0 1px #0001"></div><div style="flex:15;background:{C['olivo']}"></div><div style="flex:12;background:{C['nude']}"></div><div style="flex:8;background:{C['cereza']}"></div></div>
 <div class="lab" style="margin-top:12px;opacity:.6">Proporción de uso: 40 · 25 · 15 · 12 · 8</div>
</div>
<div class="sec" style="background:{C['salviac']}">
 <div class="num">04 — TIPOGRAFÍA</div>
 <div class="row" style="gap:60px">
  <div style="flex:1"><div class="ser" style="font-size:150px;line-height:1">Aa</div><div class="ser" style="font-size:30px;margin:10px 0 4px">Cormorant Garamond</div><div class="lab" style="opacity:.7">Títulos · usar cursiva para acentos</div><div class="ser" style="font-size:24px;margin-top:18px;line-height:1.3">abcdefghijklmnñopqrstuvwxyz<br><i>abcdefghijklmnñopqrstuvwxyz</i></div></div>
  <div style="flex:1"><div style="font-size:140px;line-height:1.07;font-weight:300">Aa</div><div style="font-size:24px;margin:12px 0 6px;font-weight:500">Montserrat</div><div class="lab" style="opacity:.7">Textos · mayúsculas espaciadas</div><div style="font-size:18px;margin-top:18px;line-height:1.6;font-weight:400">abcdefghijklmnñopqrstuvwxyz<br><span style="letter-spacing:5px;font-weight:500;font-size:15px">ABCDEFGHIJKLMNÑOPQRSTUVWXYZ</span></div></div>
 </div>
 <div style="margin-top:44px;background:{C['leche']};padding:34px 40px;border-radius:4px"><div class="lab" style="opacity:.7">Ejemplo</div><div class="h" style="font-size:48px;margin:12px 0 10px">Uñas que <i>cuentan tu historia</i></div><div style="font-size:15px;line-height:1.6;max-width:640px">Extensión, balance, softgel, dual y pedicure. Cada set está hecho a mano, con calma y al detalle.</div></div>
</div>
<div style="background:{C['olivo']};height:84px;display:flex;align-items:center;gap:44px;padding-left:20px;white-space:nowrap">{''.join(logo(C['salvia'],120)+spark(C['nude'],14) for _ in range(7))}</div>
</div>'''
# ---------- LÁMINA 2: APLICACIONES ----------
def ig_tile(i):
    s=380/1
    T=[('photo','unas-azul-rosa'),('quote',None),('photo','unas-verde'),('menu',None),('photo','unas-talavera'),('cita',None),('photo','unas-vino-carey'),('logo',None),('photo','unas-rojo-oro')]
    k,v=T[i]; w=200
    if k=='photo': return f'<div style="width:{w}px;height:{w}px;background:{C["leche"]}" class="ctr">{photo(v,130,172)}</div>'
    if k=='quote': return f'<div style="width:{w}px;height:{w}px;background:{C["salvia"]};color:#fff" class="ctr">{spark("#fff",14)}<div class="it" style="font-size:34px;margin:10px 0">Glow up,<br>girl!</div>{spark("#fff",14)}</div>'
    if k=='menu': return f'<div style="width:{w}px;height:{w}px;background:{C["cereza"]};color:{C["nude"]};padding:18px" class="ctr"><div class="lab" style="font-size:9px">Menú</div><div class="h" style="font-size:30px;margin:8px 0 12px">Servicios</div>'+''.join(f'<div style="font-size:9.5px;width:100%;display:flex;justify-content:space-between;border-bottom:1px solid #EAD3C855;padding:4px 0;letter-spacing:1px"><span>{s}</span><span>$ —</span></div>' for s in ['EXTENSIÓN','BALANCE','SOFTGEL','DUAL','PEDICURE'])+'</div>'
    if k=='cita': return f'<div style="width:{w}px;height:{w}px;background:{C["nude"]};color:{C["cereza"]}" class="ctr"><div class="h" style="font-size:34px;text-align:center">Agenda<br><i>tu cita</i></div><div style="margin-top:16px;font-size:9px;letter-spacing:3px;border:1px solid {C["cereza"]};padding:7px 12px;border-radius:20px">WHATSAPP</div></div>'
    if k=='logo': return f'<div style="width:{w}px;height:{w}px;background:{C["olivo"]}" class="ctr">{circ(C["salvia"],"#fff",134)}</div>'
ICONS={'Uñas':f'<svg viewBox="0 0 40 40" width="40"><path d="M14,36V18C14,9 17,4 20,4S26,9 26,18V36" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M17,14C17,10 18.5,8 20,8" fill="none" stroke="currentColor" stroke-width="1.2"/></svg>',
'Precios':'<svg viewBox="0 0 40 40" width="40"><rect x="9" y="6" width="22" height="28" rx="2" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M14,14H26M14,20H26M14,26H21" stroke="currentColor" stroke-width="1.4"/></svg>',
'Diseños':f'<svg viewBox="-12 -12 24 24" width="40"><path d="{SP}" fill="none" stroke="currentColor" stroke-width=".9"/></svg>',
'Reseñas':'<svg viewBox="0 0 40 40" width="40"><path d="M20,33C10,26 6,21 6,15A7,7 0 0 1 20,12A7,7 0 0 1 34,15C34,21 30,26 20,33Z" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>',
'Ubicación':'<svg viewBox="0 0 40 40" width="40"><path d="M20,35C13,26 10,21 10,16A10,10 0 0 1 30,16C30,21 27,26 20,35Z" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="20" cy="16" r="3.5" fill="none" stroke="currentColor" stroke-width="1.4"/></svg>'}
b2=f'''<div class="board" id="b2">{top('APLICACIONES · 02')}
<div class="sec" style="background:{C['salvia']};padding-bottom:70px">
 <div class="num" style="color:#fff">01 — TARJETA DE PRESENTACIÓN</div><div class="h" style="color:#fff;margin-bottom:46px">Pequeña, <i>pero memorable</i></div>
 <div class="row" style="justify-content:center;gap:50px;align-items:center">
  <div class="ctr" style="width:460px;height:270px;background:{C['leche']};box-shadow:0 30px 50px -20px #3a4230aa;transform:rotate(-4deg);border-radius:6px">{logo(C['olivo'],260)}</div>
  <div style="width:460px;height:270px;background:{C['olivo']};color:{C['leche']};box-shadow:0 30px 50px -20px #3a4230aa;transform:rotate(3deg);border-radius:6px;padding:38px 40px;position:relative">
   <div class="h" style="font-size:36px">Karla Guzmán</div><div class="lab" style="margin-top:8px;color:{C['salvia']}">Nail artist</div>
   <div style="font-size:12.5px;line-height:1.9;margin-top:30px;letter-spacing:.5px">Río Tizapán 1204, Col. Atlas, GDL<br>WhatsApp 33 1424 8036<br>@belagdl</div>
   <div style="position:absolute;right:34px;bottom:30px">{B(C['salvia'],90)}</div>
  </div>
 </div>
</div>
<div class="sec">
 <div class="row" style="gap:56px;align-items:flex-start">
  <div style="width:400px"><div class="num">02 — INSTAGRAM</div><div class="h" style="margin-bottom:24px">Un feed que <i>respira</i></div>
   <div style="font-size:14px;line-height:1.7">Alternar fotos de trabajo con piezas de marca. Las fotos van dentro del marco <b>almendra</b>, la forma de uña que identifica a Bela, sobre fondo leche.<br><br>Ritmo sugerido: foto · pieza · foto. Cada tercera publicación usa salvia, nude o cereza.</div>
   <div style="margin-top:44px"><div class="num">03 — HISTORIAS DESTACADAS</div>
   <div class="row" style="gap:16px;margin-top:6px">{''.join(f'<div class="ctr" style="gap:10px"><div class="ctr" style="width:66px;height:66px;border-radius:50%;background:{bg};color:{fg};box-shadow:0 0 0 3px {C["leche"]},0 0 0 4px #4A524033">{ic}</div><div style="font-size:10px;letter-spacing:1px">{n}</div></div>' for (n,ic),(bg,fg) in zip(ICONS.items(),[(C['salvia'],'#fff'),(C['nude'],C['cereza']),(C['olivo'],C['salviac']),(C['nude'],C['cereza']),(C['salvia'],'#fff')]))}</div></div>
  </div>
  <div style="background:#111;padding:14px;border-radius:44px;box-shadow:0 30px 60px -25px #0007">
   <div style="background:#fff;border-radius:32px;overflow:hidden;width:604px">
    <div style="padding:20px 24px;display:flex;align-items:center;gap:20px"><div style="width:86px;height:86px;border-radius:50%;background:{C['salvia']}" class="ctr">{B('#fff',58)}</div><div style="font-size:12px;line-height:1.55;color:#222"><b style="font-size:15px">belagdl</b><br><b>Bela Beauty Studio · Uñas GDL</b><br>Nail artist ✦ Extensión · Balance · Softgel · Dual · Pedicure<br>📍 Río Tizapán No. 1204, Col. Atlas, Guadalajara<br>Glow up, girl! ✨</div></div>
    <div style="display:grid;grid-template-columns:repeat(3,200px);gap:2px">{''.join(ig_tile(i) for i in range(9))}</div>
   </div>
  </div>
 </div>
</div>
<div class="row" style="height:520px">
 <div class="sec" style="flex:1.15;background:{C['nude']}">
  <div class="num">04 — TARJETA DE LEALTAD</div>
  <div style="background:{C['leche']};width:470px;height:300px;margin-top:20px;border-radius:6px;padding:28px 32px;box-shadow:0 24px 40px -22px #6b1e2b88;transform:rotate(-2deg)">
   <div class="row" style="justify-content:space-between;align-items:center">{logo(C['olivo'],130)}<div class="lab" style="color:{C['cereza']};font-size:9px;text-align:right">Tu décima<br>visita es regalo</div></div>
   <div class="row" style="gap:14px 16px;margin-top:26px;flex-wrap:wrap;width:420px">{''.join(almond(60,70,(spark(C['leche'],20) if i<3 else ('<div class="it" style="color:'+C['cereza']+';font-size:15px;margin-top:30px;text-align:center">regalo</div>' if i==9 else '')),f"background:{C['salvia'] if i<3 else ('#fff' if i==9 else C['salviac'])};display:flex;align-items:center;justify-content:center") for i in range(10))}</div>
  </div>
 </div>
 <div class="sec ctr" style="flex:.85;background:{C['cereza']};position:relative;overflow:hidden">
  <div style="position:absolute;inset:0;opacity:.18;display:grid;grid-template-columns:repeat(6,1fr);gap:20px;padding:20px;transform:rotate(-12deg) scale(1.3)">{''.join((B(C['nude'],52) if i%2==0 else spark(C['nude'],20)) for i in range(48))}</div>
  <div style="position:relative">{seal(C['salvia'],C['olivo'],250)}</div>
  <div class="lab" style="color:{C['nude']};margin-top:22px;position:relative">05 — Sticker y papel de envoltura</div>
 </div>
</div>
</div>'''
# ---------- LÁMINA 3: GUÍA DE USO ----------
def bad(inner,t,bg=C['leche']): return f'<div style="width:262px"><div class="ctr" style="height:200px;background:{bg};position:relative;overflow:hidden">{inner}<div style="position:absolute;top:10px;right:12px;width:26px;height:26px;border-radius:50%;background:{C["cereza"]};color:#fff;font-size:15px" class="ctr">✕</div></div><div style="font-size:12.5px;margin-top:12px;line-height:1.5">{t}</div></div>'
b3=f'''<div class="board" id="b3">{top('GUÍA DE USO · 03')}
<div class="sec">
 <div class="row" style="gap:60px">
  <div style="flex:1"><div class="num">01 — ÁREA DE RESPETO</div><div class="h" style="margin-bottom:30px">Darle <i>aire</i> al logo</div>
   <div style="background:{C['salviac']};width:500px;height:360px" class="ctr"><div style="border:1.5px dashed {C['cereza']};padding:48px;position:relative"><div style="outline:1px solid {C['olivo']}44">{logo(C['olivo'],300)}</div>
    <div style="position:absolute;left:18px;top:50%;transform:translateY(-50%);font-size:12px;color:{C['cereza']};font-weight:600">B</div><div style="position:absolute;top:16px;left:50%;font-size:12px;color:{C['cereza']};font-weight:600">B</div></div></div>
   <div style="font-size:13.5px;line-height:1.7;margin-top:18px;max-width:500px">Deja alrededor del logo un espacio libre del alto de la panza de la <b>B</b>. Ningún texto ni elemento entra en esa zona.</div></div>
  <div style="flex:.8"><div class="num">02 — TAMAÑO MÍNIMO</div><div class="h" style="margin-bottom:30px">Que siempre <i>se lea</i></div>
   <div class="row" style="align-items:flex-end;gap:40px">
    <div class="ctr" style="gap:12px">{logo(C['olivo'],160)}<div class="lab">Digital · 160 px</div></div>
    <div class="ctr" style="gap:12px">{logo(C['olivo'],100)}<div class="lab">Impreso · 30 mm</div></div>
   </div>
   <div style="font-size:13.5px;line-height:1.7;margin-top:30px">Por debajo de estos tamaños "EAUTY STUDIO" deja de leerse: usa el <b>monograma B</b> o la foto de perfil.</div>
   <div class="row" style="gap:20px;margin-top:22px;align-items:center">{B(C['cereza'],60)}<div style="width:70px;height:70px;border-radius:50%;background:{C['salvia']}" class="ctr">{B('#fff',46)}</div></div>
  </div>
 </div>
</div>
<div class="sec" style="background:{C['nude']}">
 <div class="num">03 — USOS INCORRECTOS</div><div class="h" style="margin-bottom:36px">Lo que <i>nunca</i> hacemos</div>
 <div class="row" style="justify-content:space-between">
  {bad(f'<div style="transform:scaleX(1.6)">{logo(C["olivo"],135)}</div>','Estirar o deformar el logo.')}
  {bad(logo('#E0569B',190),'Cambiar los colores por otros fuera de la paleta.')}
  {bad(f'<div style="position:relative;width:200px;height:120px"><div style="position:absolute;left:0;top:0;clip-path:inset(0 0 26% 0)">{logo(C["olivo"],200)}</div><div style="position:absolute;left:30px;top:20px;clip-path:inset(74% 0 0 0)">{logo(C["olivo"],200)}</div></div>','Separar "EAUTY STUDIO" de la B: la B es de las dos palabras.')}
  {bad(logo('#fff',190),'Usar blanco sobre fondos claros sin contraste.',C['salviac'])}
 </div>
</div>
<div class="sec">
 <div class="num">04 — VOZ DE MARCA</div><div class="h" style="margin-bottom:36px">Cómo <i>habla</i> Bela</div>
 <div class="row" style="gap:28px">
 {''.join(f'<div style="flex:1;border-top:1.5px solid {C["olivo"]};padding-top:20px"><div class="ser" style="font-size:34px">{w}</div><div style="font-size:13.5px;line-height:1.7;margin:12px 0 18px">{d}</div><div class="it" style="font-size:22px;color:{C["cereza"]}">“{e}”</div></div>' for w,d,e in [('Cercana','Habla como una amiga que sabe mucho de uñas. Tutea, usa "girl" y emojis con medida.','¿Lista para tu glow up de diciembre?'),('Detallista','Cuenta el proceso y los materiales. El detalle es lo que la distingue.','Este set lleva 3 horas de pintura a mano.'),('Luminosa','Positiva y ligera. Celebra a la clienta, no solo el diseño.','Tus manos también merecen un descanso bonito.')])}
 </div>
</div>
<div style="background:{C['salvia']};padding:46px 48px" class="row"><div style="flex:1;color:#fff"><div class="lab">Frase de marca</div><div class="it" style="font-size:54px;margin-top:8px">Glow up, girl!</div></div><div class="ctr">{circ(C['leche'],C['olivo'],150)}</div></div>
</div>'''
open('index.html','w').write(head+b1+b2+b3+'</body></html>')

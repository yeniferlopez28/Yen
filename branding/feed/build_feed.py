import json
P=json.load(open('../paths.json'))
LD,LW,LH=P['logo']['d'],P['logo']['w'],P['logo']['h']
BD,BW,BH=P['B']['d'],P['B']['w'],P['B']['h']
C=dict(salvia='#B7C0A6',olivo='#4A5240',leche='#F6F2EA',nude='#EAD3C8',cereza='#6B1E2B',salviac='#DCE1D1')
def logo(c,w): return f'<svg viewBox="0 0 {LW} {LH}" style="width:{w}px;display:block"><path fill="{c}" fill-rule="evenodd" d="{LD}"/></svg>'
def B(c,h): return f'<svg viewBox="0 0 {BW} {BH}" style="height:{h}px;display:block"><path fill="{c}" fill-rule="evenodd" d="{BD}"/></svg>'
SP='M0,-10C1,-2 2,-1 10,0C2,1 1,2 0,10C-1,2 -2,1 -10,0C-2,-1 -1,-2 0,-10Z'
def spark(c,s): return f'<svg viewBox="-10 -10 20 20" style="width:{s}px;height:{s}px;display:inline-block;vertical-align:middle"><path fill="{c}" d="{SP}"/></svg>'
def img(n,pos='center'): return f'<img src="../img/limpias/{n}.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos}">'
# ---- ilustraciones ----
NAIL=f'''<svg viewBox="0 0 600 1100" style="width:560px;display:block">
<defs><linearGradient id="sk" x1="0" x2="1"><stop offset="0" stop-color="#C8977A"/><stop offset=".45" stop-color="#E2B89C"/><stop offset="1" stop-color="#B98466"/></linearGradient>
<linearGradient id="nl" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#F4DCD3"/><stop offset=".6" stop-color="#E8BFB2"/><stop offset="1" stop-color="#D9A796"/></linearGradient>
<radialGradient id="gl" cx=".38" cy=".3" r=".5"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<filter id="bl"><feGaussianBlur stdDeviation="6"/></filter><filter id="sh"><feGaussianBlur stdDeviation="14"/></filter></defs>
<path d="M110,1100 L110,420 C110,250 190,150 300,150 C410,150 490,250 490,420 L490,1100Z" fill="url(#sk)"/>
<path d="M150,700 C150,700 140,330 170,260" stroke="#A9765A" stroke-width="3" fill="none" opacity=".35"/>
<path d="M300,40 C390,40 430,190 430,330 L430,560 C430,640 380,680 300,680 C220,680 170,640 170,560 L170,330 C170,190 210,40 300,40Z" fill="#00000022" filter="url(#sh)" transform="translate(0,14)"/>
<path d="M300,30 C385,30 425,180 425,330 L425,555 C425,635 378,672 300,672 C222,672 175,635 175,555 L175,330 C175,180 215,30 300,30Z" fill="url(#nl)"/>
<path d="M175,555 C175,635 222,672 300,672 C378,672 425,635 425,555" fill="none" stroke="#C99582" stroke-width="5" opacity=".6"/>
<ellipse cx="255" cy="250" rx="34" ry="150" fill="url(#gl)" filter="url(#bl)" transform="rotate(-6 255 250)"/>
<ellipse cx="372" cy="430" rx="10" ry="70" fill="#fff" opacity=".45" filter="url(#bl)"/>
</svg>'''
def cherries(w):
    return f'''<svg viewBox="0 0 400 420" style="width:{w}px;display:block"><defs>
<radialGradient id="ch" cx=".35" cy=".35" r=".75"><stop offset="0" stop-color="#B23A4A"/><stop offset=".55" stop-color="{C['cereza']}"/><stop offset="1" stop-color="#3E0E17"/></radialGradient></defs>
<path d="M150,250 C170,150 210,80 250,40" stroke="#5B5A2E" stroke-width="7" fill="none" stroke-linecap="round"/>
<path d="M285,265 C280,170 265,95 250,40" stroke="#5B5A2E" stroke-width="7" fill="none" stroke-linecap="round"/>
<path d="M250,42 C300,0 365,20 380,55 C330,75 285,70 250,42Z" fill="{C['olivo']}"/><path d="M252,42 C300,45 340,50 378,55" stroke="{C['salvia']}" stroke-width="2.5" fill="none"/>
<circle cx="145" cy="315" r="95" fill="url(#ch)"/><circle cx="290" cy="330" r="88" fill="url(#ch)"/>
<ellipse cx="112" cy="280" rx="20" ry="32" fill="#fff" opacity=".35" transform="rotate(25 112 280)"/><ellipse cx="262" cy="298" rx="17" ry="28" fill="#fff" opacity=".35" transform="rotate(25 262 298)"/>
<path d="M150,222 C145,232 142,236 150,240" stroke="#3E0E17" stroke-width="5" fill="none" opacity=".6"/></svg>'''
def bottle(w):
    return f'''<svg viewBox="0 0 300 520" style="width:{w}px;display:block"><defs>
<linearGradient id="gb" x1="0" x2="1"><stop offset="0" stop-color="#3E0E17"/><stop offset=".35" stop-color="#8A2B3A"/><stop offset=".6" stop-color="{C['cereza']}"/><stop offset="1" stop-color="#2E0A10"/></linearGradient>
<linearGradient id="cp" x1="0" x2="1"><stop offset="0" stop-color="#2E3428"/><stop offset=".4" stop-color="{C['olivo']}"/><stop offset="1" stop-color="#262B21"/></linearGradient></defs>
<rect x="105" y="20" width="90" height="190" rx="8" fill="url(#cp)"/><rect x="118" y="30" width="10" height="170" rx="5" fill="#fff" opacity=".15"/>
<rect x="95" y="205" width="110" height="26" rx="4" fill="#262B21"/>
<path d="M60,240 Q60,228 72,228 L228,228 Q240,228 240,240 L248,480 Q248,505 222,505 L78,505 Q52,505 52,480Z" fill="url(#gb)"/>
<rect x="74" y="250" width="16" height="230" rx="8" fill="#fff" opacity=".22"/>
<text x="150" y="380" text-anchor="middle" font-family="Cormorant Garamond" font-style="italic" font-size="44" fill="{C['nude']}">Bela</text>
<text x="150" y="410" text-anchor="middle" font-family="Montserrat" font-size="11" letter-spacing="5" fill="{C['nude']}">CEREZA · 05</text></svg>'''
def drop(r): return f'<svg viewBox="0 0 100 100" style="width:{r}px;display:block"><defs><radialGradient id="dr{r}" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#A33445"/><stop offset=".6" stop-color="{C["cereza"]}"/><stop offset="1" stop-color="#3E0E17"/></radialGradient></defs><ellipse cx="50" cy="54" rx="46" ry="42" fill="url(#dr{r})"/><ellipse cx="36" cy="38" rx="12" ry="7" fill="#fff" opacity=".55" transform="rotate(-25 36 38)"/></svg>'
# ---- posts 1080x1350 ----
W,H=1080,1350
def post(id,bg,inner,extra=''): return f'<div class="post" id="{id}" style="background:{bg};{extra}">{inner}</div>'
small=lambda t,c:f'<div style="font-size:24px;letter-spacing:3px;font-weight:300;color:{c}">{t}</div>'
posts=[]
# 1 Portada editorial con foto
posts.append(post('p01','#000',img('unas-vino-carey','center 60%')+f'''<div style="position:absolute;inset:0;background:#0006"></div>
<div class="ctr abs" style="color:#fff;text-align:center;text-shadow:0 2px 20px #0008"><div style="font-size:84px;letter-spacing:12px;font-weight:300;line-height:1.25">GLOW UP<br>GIRL</div><div style="font-size:26px;letter-spacing:4px;margin-top:22px;font-weight:300">[by bela]</div></div>
<div style="position:absolute;bottom:80px;width:100%;text-align:center;color:#fff;font-size:24px;letter-spacing:6px;font-weight:300">2027</div>'''))
# 2 Uña ilustrada con texto curvo
posts.append(post('p02',C['salviac'],f'''<div style="position:absolute;left:50%;bottom:-60px;transform:translateX(-50%)">{NAIL}</div>
<svg viewBox="0 0 1080 1350" style="position:absolute;inset:0"><defs><path id="arc" d="M150,560 A390,390 0 0 1 930,560"/></defs><text font-family="Montserrat" font-size="50" letter-spacing="10" fill="{C['olivo']}" font-weight="400"><textPath href="#arc" startOffset="50%" text-anchor="middle">NUESTROS TRABAJOS</textPath></text></svg>'''))
# 3 Servicio en mayúsculas espaciadas
posts.append(post('p03',C['leche'],f'''<div class="ctr abs"><div style="font-size:64px;letter-spacing:44px;font-weight:500;color:{C['olivo']};margin-right:-44px">BALANCE</div></div>
<div style="position:absolute;bottom:90px;width:100%" class="ctr">{spark(C['salvia'],26)}</div>'''))
# 4 Sólido salvia "IDEAS DE UÑAS"
posts.append(post('p04',C['salvia'],f'''<div style="position:absolute;top:90px;width:100%;text-align:center">{small('bela beauty studio','#fff')}</div>
<div class="ctr abs"><div style="font-size:84px;letter-spacing:8px;font-weight:300;color:#fff">IDEAS DE UÑAS</div></div>
<div style="position:absolute;bottom:90px;width:100%;text-align:center">{small('bela beauty studio','#fff')}</div>'''))
# 5 Foto enmarcada sobre patrón de cerezas
pat=''.join(f'<div style="position:absolute;left:{(i%4)*290-60+(145 if (i//4)%2 else 0)}px;top:{(i//4)*260-80}px;transform:rotate({(i*37)%60-30}deg)">{cherries(230)}</div>' for i in range(28))
posts.append(post('p05',C['nude'],f'''<div style="position:absolute;inset:0;overflow:hidden">{pat}</div>
<div style="position:absolute;left:250px;top:250px;width:580px;height:780px;background:#fff;padding:22px 22px 70px;box-shadow:0 30px 60px -20px #0006"><div style="position:relative;width:100%;height:100%;overflow:hidden">{img('unas-verde','center 70%')}</div><div style="font-size:20px;margin-top:20px;letter-spacing:1px;color:#333">@belagdl</div></div>'''))
# 6 Sólido cereza reseñas
posts.append(post('p06',C['cereza'],f'''<div style="position:absolute;left:90px;top:520px;color:{C['nude']}"><div style="font-size:92px;letter-spacing:6px;font-weight:300;line-height:1.2">SUS RESEÑAS<br>DE BELA</div></div>
<div style="position:absolute;left:90px;bottom:110px;color:{C['nude']};font-size:30px;font-weight:300;letter-spacing:1px;word-spacing:14px;line-height:1.5">gracias por elegirnos<br>una y otra vez</div>'''))
# 7 Periódico
posts.append(post('p07',C['leche'],f'''<div style="position:absolute;inset:60px;color:#1d1d1b">
<div style="display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #1d1d1b;padding-bottom:18px">
 <div style="font-family:'Cormorant Garamond';font-style:italic;font-size:22px;line-height:1.2;width:200px">«Noticias del mundo<br>de las uñas»</div>
 <div class="ctr"><div style="font-family:'Cormorant Garamond';font-size:96px;line-height:.9"><i>B</i>ELA TIMES</div><div style="font-size:16px;letter-spacing:8px;margin-top:6px">BEAUTY STUDIO</div></div>
 <div style="font-family:'Cormorant Garamond';font-size:22px;line-height:1.2;width:200px;text-align:right"><b>EDICIÓN<br>ESPECIAL</b><br>Glow up, girl</div></div>
<div style="display:flex;justify-content:space-between;font-family:'Cormorant Garamond';font-size:22px;border-bottom:1px solid #1d1d1b;padding:10px 0;margin-bottom:30px"><span>VOL. I · NO. 12</span><span>GUADALAJARA, VIERNES 5 DE DICIEMBRE</span><span>$ 0.00</span></div>
<div style="font-family:'Cormorant Garamond';font-weight:600;font-size:56px">ÚLTIMA HORA:</div>
<div style="font-family:'Cormorant Garamond';font-style:italic;font-size:46px;line-height:1.15;margin:8px 0 34px">Tus manos también cuentan tu historia.<br>Bela está aquí para que brillen.</div>
<div style="position:relative;height:640px;overflow:hidden;filter:grayscale(1) contrast(1.1)">{img('unas-talavera','center 60%')}</div></div>'''))
# 8 Color de la semana
posts.append(post('p08',C['leche'],f'''<div style="position:absolute;inset:60px">
<div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1.5px solid {C['olivo']};padding-bottom:20px">{B(C['olivo'],60)}<div class="ser" style="font-size:66px;color:{C['olivo']};letter-spacing:2px">COLOR CEREZA</div>{B(C['olivo'],60)}</div>
<div style="margin-top:34px;color:{C['olivo']};font-size:24px;line-height:1.5"><b style="letter-spacing:3px">COLOR DE LA SEMANA</b><br>Cereza · Gel semipermanente<br><span class="it" style="font-size:30px">un rojo vino profundo y brillante</span></div>
<div style="position:absolute;left:30px;top:380px">{drop(120)}</div><div style="position:absolute;left:170px;top:470px">{drop(70)}</div><div style="position:absolute;left:90px;top:540px">{drop(46)}</div>
<div style="position:absolute;right:70px;top:240px">{bottle(300)}</div>
<div style="position:absolute;left:10px;bottom:120px">{cherries(380)}</div>
<div style="position:absolute;bottom:0;width:100%;border-top:1px solid {C['olivo']};padding-top:20px;display:flex;justify-content:space-between;font-size:20px;color:{C['olivo']};letter-spacing:2px"><span>ACABADO BRILLANTE</span><span>DURACIÓN 3 SEMANAS</span></div></div>'''))
# 9 Foto con listones
rib=lambda rot,top:f'<div style="position:absolute;left:-200px;right:-200px;top:{top}px;transform:rotate({rot}deg);background:{C["salvia"]};color:#fff;font-size:24px;letter-spacing:5px;padding:16px 0;white-space:nowrap;overflow:hidden">'+'GLOW UP, GIRL ✦ MANOS SUAVES ✦ AGENDA TU CITA ✦ UÑAS BONITAS ✦ '*4+'</div>'
posts.append(post('p09','#000',img('unas-rojo-oro','center 55%')+rib(-12,90)+rib(-12,1150)))
# 10 Cómo funciona
step=lambda n,t,d:f'<div style="padding:40px 30px;text-align:center;color:{C["leche"]}"><div style="font-size:44px;font-weight:300">{n}</div><div style="font-size:20px;letter-spacing:4px;margin:6px 0 18px">{t}</div><div style="font-size:21px;line-height:1.5;opacity:.85">{d}</div></div>'
posts.append(post('p10',C['olivo'],f'''<div style="position:absolute;top:110px;width:100%;text-align:center;color:{C['leche']};font-size:40px;letter-spacing:10px;font-weight:300">CÓMO FUNCIONA</div>
<div style="position:absolute;left:110px;right:110px;top:290px;display:grid;grid-template-columns:1fr 1fr;border:0">
<div style="border-right:1px solid #F6F2EA66;border-bottom:1px solid #F6F2EA66">{step('01','ELIGE','Mira nuestros diseños y escoge el servicio que va contigo.')}</div>
<div style="border-bottom:1px solid #F6F2EA66">{step('02','AGENDA','Escríbenos por WhatsApp y aparta tu lugar.')}</div>
<div style="border-right:1px solid #F6F2EA66">{step('03','DISFRUTA','Una cita tranquila, a mano y al detalle.')}</div>
<div>{step('04','REPITE','Tu décima visita es regalo.')}</div></div>
<div style="position:absolute;bottom:90px;width:100%" class="ctr">{logo(C['salvia'],200)}</div>'''))
# 11 Lista de precios tipo libreta
rings=''.join(f'<div style="position:absolute;left:-30px;top:{150+i*240}px;width:70px;height:26px;border:5px solid #9a9a92;border-radius:14px;border-left-color:transparent"></div>' for i in range(5))
items=[('EXTENSIÓN','Gel o acrílico, forma y largo a tu gusto'),('BALANCE','Mantenimiento de tu set actual'),('SOFTGEL','Tips de gel suave, ligeros y naturales'),('DUAL','Sistema dual para una curva perfecta'),('PEDICURE','Limpieza, exfoliación y esmaltado')]
posts.append(post('p11',C['salvia'],f'''<div style="position:absolute;left:110px;top:70px;right:70px;bottom:70px;background:{C['leche']};box-shadow:0 20px 40px -20px #0005;padding:70px 80px 50px">{rings}
<div class="ser" style="font-size:96px;color:{C['olivo']};line-height:1">Lista de <i>precios</i></div>
<div style="text-align:center;font-size:24px;letter-spacing:6px;color:{C['olivo']};margin:40px 0 34px">UÑAS</div>'''+''.join(f'<div style="display:flex;justify-content:space-between;margin-bottom:34px;color:{C["olivo"]}"><div><div style="font-size:24px;letter-spacing:3px;font-weight:500">{a}</div><div class="ser" style="font-size:24px;margin-top:4px">{b}</div></div><div style="font-size:26px">$ —</div></div>' for a,b in items)+f'''
<div style="position:absolute;bottom:40px;left:0;right:0" class="ctr">{logo(C['olivo'],150)}</div></div>'''))
# 12 Foto con logo encima
posts.append(post('p12','#000',img('unas-azul-rosa','center 60%')+f'<div style="position:absolute;inset:0;background:#0003"></div><div class="ctr abs">{logo("#fff",640)}</div>'))
CSS=f'''<link rel="stylesheet" href="../fonts/fonts.css"><style>*{{margin:0;padding:0;box-sizing:border-box}}body{{font-family:Montserrat;background:#ccc}}
.post{{width:{W}px;height:{H}px;position:relative;overflow:hidden;margin:20px}}.ctr{{display:flex;flex-direction:column;align-items:center;justify-content:center}}.abs{{position:absolute;inset:0}}
.ser{{font-family:'Cormorant Garamond'}}.it{{font-family:'Cormorant Garamond';font-style:italic}}</style>'''
open('posts.html','w').write('<!DOCTYPE html><html><head><meta charset="utf-8">'+CSS+'</head><body>'+''.join(posts)+'</body></html>')
# ---- portadas de destacadas 1080x1080 ----
def hl(id,bg,inner): return f'<div class="post" id="{id}" style="width:1080px;height:1080px;background:{bg}"><div class="ctr abs">{inner}</div></div>'
ser=lambda a,b,c,s=330:f'<div class="ser" style="color:{c};font-size:{s}px;line-height:.82;text-align:center">{a}<br><i>{b}</i></div>'
covers=[hl('h1',C['salvia'],ser('PRE','cios',C['leche'])),
 hl('h2','#000',img('unas-puntos','center 40%')),
 hl('h3',C['leche'],ser('SER','vicios',C['olivo'],300)),
 hl('h4',C['nude'],ser('TRA','bajos',C['cereza'],300)+f'<div style="font-size:48px;letter-spacing:10px;color:{C["cereza"]};margin-top:40px">ANTES / DESPUÉS</div>'),
 hl('h5',C['olivo'],ser('AGEN','da',C['salvia'],300)),
 hl('h6','#000',img('unas-vino-carey','center 45%'))]
open('covers.html','w').write('<!DOCTYPE html><html><head><meta charset="utf-8">'+CSS+'</head><body>'+''.join(covers)+'</body></html>')

import math
def d(cls,x,y,t,e='',w=None):return f'<div class="{cls}" style="left:{x}px;top:{y}px;{f"width:{w}px;" if w else ""}{e}">{t}</div>'
def im(s,x,y,w,e=''):return f'<img src="{s}" style="left:{x}px;top:{y}px;width:{w}px;{e}">'
def dest(x,y,w,c,r=0,n=9,k=.45):
    p=' '.join(f'{50+48*(1 if i%2==0 else k)*math.sin(i*math.pi/n):.1f},{50-48*(1 if i%2==0 else k)*math.cos(i*math.pi/n):.1f}' for i in range(2*n))
    return f'<svg viewBox="0 0 100 100" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg)"><polygon points="{p}" fill="{c}"/></svg>'
C='<div class="c" style="top:%dpx">%s</div>'
arr='<b class="a">@byensitamkt</b>'
W='#4b1527'
def sv(p,x,y,w,r=0,vb='0 0 100 100',z=4):return f'<svg viewBox="{vb}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg);z-index:{z};overflow:visible;filter:drop-shadow(0 4px 6px rgba(75,21,39,.1))">{p}</svg>'
def moneda(x,y,w,r=0):return sv(f'<circle cx="50" cy="50" r="48" fill="#fff"/><circle cx="50" cy="50" r="41" fill="#f7e6a6"/><circle cx="50" cy="50" r="31" fill="none" stroke="#dcc06a" stroke-width="3"/><text x="50" y="66" text-anchor="middle" font-family="Gloock" font-size="46" fill="#b8974a">$</text>',x,y,w,r)
def corazon(x,y,w,c,r=0):return sv(f'<path d="M50 88C6 58 8 20 32 18C43 17 49 28 50 33C51 28 57 17 68 18C92 20 94 58 50 88Z" fill="{c}" stroke="#fff" stroke-width="7"/>',x,y,w,r)
def corona(x,y,w,r=0):return sv('<path d="M12 80L8 30L32 52L50 16L68 52L92 30L88 80Z" fill="#f7e6a6" stroke="#fff" stroke-width="7" stroke-linejoin="round"/>',x,y,w,r)
def globo(x,y,w,r=0):return sv('<path d="M20 12H80Q94 12 94 26V56Q94 70 80 70H46L26 88V70H20Q6 70 6 56V26Q6 12 20 12Z" fill="#fff"/><g fill="#dc9fd2"><circle cx="32" cy="41" r="6"/><circle cx="50" cy="41" r="6"/><circle cx="68" cy="41" r="6"/></g>',x,y,w,r)
def tape(x,y,w,c,r=0):return f'<div style="left:{x}px;top:{y}px;width:{w}px;height:38px;background:{c};opacity:.85;transform:rotate({r}deg);z-index:5"></div>'
def flecha(p,x,y,w,h,vb):return f'<svg viewBox="{vb}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;overflow:visible;z-index:5"><path d="{p}" fill="none" stroke="{W}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
L=[]
L.append(('manteca rayas',C%(72,'<p class="t">¿el marketing es</p>')+C%(204,'<span class="caja" style="font-size:148px;transform:rotate(-3deg)">mentir?</span>')
 +im('el/lupita.png',-108,326,1296,'filter:saturate(.72) brightness(1.04) drop-shadow(0 8px 14px rgba(60,40,20,.16))')+dest(70,830,96,'#e6b3dc',10)+dest(902,900,92,'#e6b3dc',-8)
 +'<div class="pie">lo que Lupita Villalobos nos enseñó al ganar 2 millones</div>'))
g=''.join(f'<img src="el/caja.png" style="left:{152+(i%4)*200}px;top:{512+(i//4)*140}px;width:178px;filter:{"saturate(.72)" if i==6 else "grayscale(1) opacity(.42)"};transform:{"scale(1.22) rotate(-5deg)" if i==6 else "none"};z-index:{3 if i==6 else 1}">' for i in range(12))
L.append(('azul',C%(120,'<p class="t">12 cajas iguales</p>')+C%(250,'<span class="caja" style="font-size:100px;transform:rotate(-2deg)">una con 2 millones</span>')+g
 +C%(1000,'<p class="x">Por fuera nadie notaba la diferencia.<br>A tus clientes les pasa igual.</p>')+C%(1118,'<p class="x"><b>¿Tienes una cafetería? No digas «café rico»:<br>cuenta de dónde viene.</b></p>')))
f=lambda n,t,y,o:f'<div class="fila" style="top:{y}px;opacity:{o}"><i>{n}</i><span>{t}</span></div>'
L.append(('vino',d('it',100,112,'no fue la primera')+d('se',96,178,'en tener el dinero','font-size:104px')+f(1,'Paolita',392,.45)+f(2,'Gusgri',546,.45)+f(3,'Lupita',700,1)
 +dest(842,716,120,'#f3e3a0',8)+d('x',100,948,'Llegar después te deja aprender<br>de quien ya lo intentó.','',800)+d('x',100,1078,'<b>¿Vas a abrir una estética? Lee las reseñas de las que ya existen: ahí te dicen qué falta.</b>','',850)))
L.append(('rosa',C%(108,'<p class="t">ella eligió</p>')+C%(234,'<span class="caja" style="font-size:112px;transform:rotate(-2deg);color:#4b1527">de qué se hablaba</span>')
 +'<div class="foto" style="left:112px;top:450px;width:396px;transform:rotate(-3deg)"><img src="../hm/img/netflix.jpg"></div><div class="foto" style="left:536px;top:470px;width:432px;transform:rotate(3deg)"><img src="../hm/img/miguel-lentes.jpg" style="height:454px;object-fit:cover;object-position:46% 50%"></div>'
 
 +C%(1006,'<p class="x">Desde el inicio, Lupita insistió en Miguel.<br>Quien pone el tema, guía la plática.</p>')+C%(1118,'<p class="x"><b>Cuenta tu historia antes de que alguien más<br>la cuente por ti.</b></p>')+'<div class="cr">post: @netflixlat</div>'))
L.append(('manteca',C%(120,'<p class="t">en la final,</p>')+C%(250,'<span class="caja" style="font-size:122px;transform:rotate(-2deg)">no movió su caja</span>')
 +im('el/caja.png',240,490,600,'filter:saturate(.72);transform:rotate(-3deg)')+dest(816,470,116,'#e6b3dc',10)
 +C%(950,'<p class="x">Miguel le pasó la caja del Vikingo.<br>Al abrirlas, el dinero estaba con ella.</p>')+C%(1070,'<p class="x"><b>Suerte aparte: si tu competencia baja precios,<br>no siempre te toca bajarlos a ti.</b></p>')))
L.append(('cafe','<img src="../hm/img/sonrisa.jpg" style="left:0;top:0;width:1080px;height:1350px;object-fit:cover;object-position:50% 20%;filter:grayscale(1) contrast(.95)"><div class="vel"></div>'
 +d('it',84,750,'lo dijo así:','color:#fff')+d('sans',78,808,'mentí y traicioné','font-size:122px;color:#f0dc8c')+'<div class="cinta" style="left:84px;top:962px">en un reality de mentiras</div>'
 +d('x',84,1058,'No lo negó. <b>¿Te dejaron una mala reseña?</b> Primero acepta lo que pasó y después explica.<br>Al revés suena a pretexto.','color:#fff',890)))
L.append(('partida','<div class="mit"></div>'+C%(104,'<span class="it" style="position:static;color:#4b1527">en un reality, mentir</span>')+C%(166,'<span class="se" style="position:static;font-size:236px;color:#4b1527">gana</span>')
 +C%(560,'<span class="it" style="position:static">en tu negocio, mentir</span>')+C%(622,'<span class="se" style="position:static;font-size:236px">cuesta</span>')
 
 +C%(958,'<p class="x">En el juego se gana una vez y se acaba.<br>En un negocio necesitas que regresen.</p>')+C%(1078,'<p class="x"><b>Y nadie vuelve con quien le mintió.<br>Eso es confianza de marca.</b></p>')))
L.append(('azul',C%(116,'<p class="t" style="font-size:62px">entonces, ¿el marketing es mentir?</p>')+C%(228,'<span class="caja" style="font-size:114px;transform:rotate(-2deg)">no: es que te crean</span>')
 +im('el/vestido.png',225,476,640,'filter:saturate(.72) drop-shadow(0 8px 14px rgba(40,40,70,.14))')+dest(150,600,96,'#e6b3dc',10)
 +'<div class="banda"><p>¿jugada maestra o traición?</p><span>te leo en los comentarios · guárdalo para tu negocio</span></div>'))
css='''*{margin:0;box-sizing:border-box}section{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:Figtree;color:#2c2a2e}section>*{position:absolute}
.manteca{background:#f6ebb9}.manteca{background:#f6ebb9}.rayas{background:repeating-linear-gradient(90deg,#f6ebb9 0 54px,#f2e4a8 54px 108px)}.durazno{background:#fde8dc}.menta{background:#e2f1e6}.mn{font:italic 44px 'Instrument Serif';color:#4b1527}.res{left:100px;top:620px;width:420px;background:#fff;padding:22px 26px;font-size:32px;font-weight:600;letter-spacing:-.03em;box-shadow:0 6px 16px rgba(60,40,60,.09);transform:rotate(-2deg)}.res b{display:block;font-size:42px;line-height:1.1;color:#e9c95f;letter-spacing:3px}.res i{font-style:normal;color:#ebe6ea}.azul{background:#e9effb}.rosa{background:#f8e4ed}.vino{background:#3d1421;color:#f8e4ed}.cafe{background:#2a1a17;color:#fff}.partida{background:#3d1421;color:#f8e4ed}.mit{left:0;top:0;width:1080px;height:490px;background:#f8e4ed}
.c{left:0;width:1080px;text-align:center}.t,.sans{font-weight:700;letter-spacing:-.055em;line-height:1.05}.t{font-size:104px}.caja{display:inline-block;background:#fff;color:#dc9fd2;font-weight:800;letter-spacing:-.06em;line-height:1;padding:.06em .18em .15em;box-shadow:0 5px 14px rgba(60,40,60,.1);white-space:nowrap}
.x{font-size:38px;line-height:1.32;letter-spacing:-.02em;font-weight:500}.x b{font-weight:700}.it{font:italic 66px/1 "Instrument Serif";letter-spacing:-.01em}.se{font-family:Gloock;line-height:1.05;letter-spacing:-.035em;white-space:nowrap}
.fila{left:100px;width:880px;height:154px;border-top:2px solid rgba(248,228,237,.28);display:flex;align-items:center;gap:52px}.fila i{font:italic 72px "Instrument Serif";width:44px}.fila span{font:400 96px Gloock;letter-spacing:-.03em}
.foto{background:#fff;padding:14px;box-shadow:0 8px 20px rgba(75,21,39,.14)}.foto img{width:100%;display:block}.cr{left:0;width:1080px;text-align:center;top:964px;font-size:24px;opacity:.6}
.pie{left:0;bottom:0;width:1080px;height:146px;background:#fff;display:flex;align-items:center;justify-content:center;padding-bottom:40px;font-size:37px;font-weight:600;letter-spacing:-.03em}
.vel{inset:0;background:linear-gradient(180deg,rgba(42,26,23,0) 38%,rgba(42,26,23,.9) 68%,#2a1a17 88%)}.sans{white-space:nowrap}.cinta{background:#a9353c;color:#fff;font-size:42px;font-weight:700;letter-spacing:-.035em;padding:6px 18px 9px;transform:rotate(-1.5deg)}
.banda{left:0;bottom:0;width:1080px;height:316px;z-index:4;background:#3d1421;color:#f8e4ed;text-align:center;padding-top:56px}.banda p{font:400 74px/1 Gloock;letter-spacing:-.03em}.banda span{display:block;margin-top:26px;font-size:34px;font-weight:500;letter-spacing:-.02em}
.a{left:0;width:1080px;text-align:center;bottom:52px;font-size:25px;font-weight:600;opacity:.65;z-index:5}.pie~.a{bottom:26px}.banda~.a{color:#f8e4ed}'''
open('carrusel.html','w').write('<!doctype html><html lang="es"><meta charset="utf-8"><title>¿El marketing es mentir? · byensita</title><link rel="stylesheet" href="fonts.css"><style>'+css+'</style><body style="margin:0">'+''.join(f'<section class="s {b}" id="s{i}">{c}{arr}</section>' for i,(b,c) in enumerate(L,1)))

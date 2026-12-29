K,F,Y,Z,P='#4a1f2b','#e23a74','#ffde6e','#bedef3','#ffc4da'
def im(n,x,y,w,r=0,z=2,e=''):return f'<img src="el/{n}.png" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg);z-index:{z};{e}">'
def st(p,x,y,w,r=0,z=6,vb='0 0 100 100'):return f'<svg class="st" viewBox="{vb}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg);z-index:{z}"><g stroke="#fffdf8" stroke-width="15" stroke-linejoin="round" stroke-linecap="round" fill="#fffdf8">{p}</g>{p.replace("§","")}</svg>'
ast=lambda c:'<g stroke="%s" stroke-width="8" stroke-linecap="round" fill="none"><path d="M50 14Q52 50 49 86M17 32Q48 50 84 67M82 30Q50 52 19 71"/></g>'%c
flor=lambda c,d:''.join(f'<ellipse cx="50" cy="27" rx="13" ry="18" fill="{c}" transform="rotate({a} 50 50)"/>' for a in range(0,360,60))+f'<circle cx="50" cy="50" r="11" fill="{d}"/>'
corona=f'<path d="M14 78L10 32L32 52L50 20L68 52L90 32L86 78Z" fill="{Y}"/><path d="M15 70H85" stroke="{F}" stroke-width="6"/><circle cx="50" cy="60" r="5" fill="{F}"/>'
estre=lambda c:f'<path d="M50 10L61 38L91 40L68 59L76 89L50 72L24 89L32 59L9 40L39 38Z" fill="{c}"/>'
coraz=lambda c:f'<path d="M50 86C10 58 10 22 32 20C43 19 49 29 50 34C51 29 57 19 68 20C90 22 90 58 50 86Z" fill="{c}"/>'
rayo=lambda c:f'<path d="M58 8L22 56H46L38 93L80 40H54Z" fill="{c}"/>'
mon=f'<circle cx="50" cy="50" r="38" fill="{Y}"/><circle cx="50" cy="50" r="28" fill="none" stroke="#e0a526" stroke-width="4"/><text x="50" y="66" text-anchor="middle" font-family="Bagel Fat One" font-size="44" fill="#b97e10">$</text>'
equis=f'<path d="M22 24Q50 48 78 78M78 22Q52 50 24 78" stroke="{F}" stroke-width="13" stroke-linecap="round" fill="none"/>'
def moneda(x,y,w,r=0,z=6):
    return f'<svg class="st" viewBox="0 0 100 100" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg);z-index:{z}"><circle cx="50" cy="50" r="46" fill="#fffdf8"/>{mon}</svg>'
def tag(t,x,y,r=-3,c=Y,s=44,z=8,k=K):return f'<div class="tag" style="left:{x}px;top:{y}px;transform:rotate({r}deg);background:{c};font-size:{s}px;z-index:{z};color:{k}">{t}</div>'
def big(t,x,y,s,r=0,z=9,c=K,e=''):return f'<div class="big" style="left:{x}px;top:{y}px;font-size:{s}px;transform:rotate({r}deg);z-index:{z};color:{c};-webkit-text-stroke-width:{max(18,s*.17):.0f}px;{e}">{t}</div>'
def tx(t,x,y,w,s=36,e=''):return f'<div class="tx" style="left:{x}px;top:{y}px;width:{w}px;font-size:{s}px;{e}">{t}</div>'
def mano(t,x,y,s=48,r=-4,c=F):return f'<div class="mano" style="left:{x}px;top:{y}px;font-size:{s}px;transform:rotate({r}deg);color:{c}">{t}</div>'
def cinta(x,y,w=150,r=-8,c='rgba(255,222,110,.82)',z=7):return f'<div class="cinta" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg);background-color:{c};z-index:{z}"></div>'
def flecha(d,x,y,w,h,z=8):return f'<svg class="fl" viewBox="0 0 {w} {h}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z}"><defs><marker id="p" markerWidth="5" markerHeight="5" refX="3" refY="2.5" orient="auto"><path d="M.6 .6L3.6 2.5L.6 4.4" fill="none" stroke="{F}" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"/></marker></defs><path d="{d}" marker-end="url(#p)"/></svg>'
MONO=f'<path d="M60 40C36 6 8 8 12 40C8 72 36 74 60 40C84 6 112 8 108 40C112 72 84 74 60 40Z" fill="{F}"/><circle cx="60" cy="40" r="11" fill="#b8245a"/>'
L=[]
# 1 portada
L.append(('tela-puntos',im('esq1',-60,-60,470,0,1)+im('peri1',735,345,440,9,1)+im('peri2',-70,520,430,-12,1)
 +'<img src="el/lupita.png" style="left:0;top:0;width:1080px;z-index:3;filter:drop-shadow(4px 12px 12px rgba(74,31,43,.35))">'
 +tag('¿el marketing es',128,610,-5,Y,56,10)+big('mentir?',118,650,236,-3)
 +im('mitad',-80,1086,1240,0,7)+tx('Lupita ganó 2 millones así, y tu negocio puede aprender de su jugada',110,1196,860,40,'color:#fff;font-weight:600;text-align:center')
 +st(corona,418,-6,170,-6,6)+st(ast(F),44,880,170,10,8)+st(flor(P,Y),880,560,150,0,8)+moneda(38,1030,120,-14,9)+moneda(944,1010,100,12,9)))
# 2 cajas
cj=''
for i in range(12):
    r,c=divmod(i,4);x=76+c*234;y=440+r*158
    if i!=6:cj+=im('caja',x,y,222,[-3,2,-1,3,2,-2,0,-3,-2,3,1,-2][i],3)
L.append(('rayas-cielo',tag('12 cajas iguales,',100,120,-3,Y,48)+big('una con<br>2 millones',94,186,112,0)
 +im('fram',500,540,320,6,2)+cj+im('caja',508,566,292,-5,5)+moneda(486,530,96,-14)+moneda(752,652,88,12)+st(rayo('#ffb21a'),738,494,110,14)
 +im('nota2',60,930,960,-1,4,'height:408px')+tx('Por fuera nadie notaba la diferencia. A tus clientes les pasa igual.<br><br><b>Si tienes una cafetería,</b> no digas «café rico»: <b>cuenta de dónde viene.</b>',172,1012,740,35,'z-index:8')
 +cinta(450,948,180,-3)+st(ast(F),900,120,150,8)+st(estre(P),838,250,96,-14)))
# 3 no fue la primera
def ficha(n,t,x,y,r,c,ex=''):
    return f'<div class="ficha" style="left:{x}px;top:{y}px;transform:rotate({r}deg);background:{c}"><i>{n}</i><b>{t}</b></div>'+cinta(x+66,y-20,130,r-5)+ex
L.append(('cuadros-rosa',tag('no fue la primera',98,120,-3,F,48,8,'#fff')+big('en tener<br>el dinero',94,184,122)
 +im('peri3',420,420,660,5,1)+ficha(1,'Paolita',84,570,-6,Z)+ficha(2,'Gusgri',400,520,4,P)+ficha(3,'Lupita',716,560,-3,Y)
 +st(equis,266,570,100,0,9)+st(equis,580,540,100,10,9)+st(corona,762,440,180,5,9)
 +flecha('M10 60Q70 -10 128 44',306,480,150,80,9)+flecha('M10 44Q70 -14 128 54',632,476,150,80,9)
 +im('nota2',60,900,960,1,4,'height:408px')+tx('Llegar después te deja <b>aprender de quien ya lo intentó.</b><br><br><b>¿Vas a abrir una estética?</b> Lee las reseñas de las que ya existen: ahí te dicen qué falta.',172,986,740,35,'z-index:8')
 +st(flor(F,Y),880,130,150,12)+st(ast('#5aa9dc'),900,1190,120,0,8)))
# 4 encuadre
marco=f'''<svg class="st" viewBox="-20 -20 560 670" style="left:500px;top:360px;width:520px;z-index:4;transform:rotate(5deg)"><defs><clipPath id="ov"><ellipse cx="260" cy="315" rx="196" ry="250"/></clipPath><linearGradient id="mg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff8fb6"/><stop offset=".5" stop-color="{F}"/><stop offset="1" stop-color="#b8245a"/></linearGradient></defs>
<ellipse cx="260" cy="315" rx="222" ry="277" fill="none" stroke="url(#mg)" stroke-width="52"/><ellipse cx="260" cy="315" rx="238" ry="293" fill="none" stroke="#ffc1d6" stroke-width="4" opacity=".8"/><ellipse cx="260" cy="315" rx="214" ry="269" fill="none" stroke="#a01e4d" stroke-width="3" opacity=".55"/>
<g clip-path="url(#ov)"><image href="../hm/img/miguel-lentes.jpg" x="-110" y="40" width="726" height="550" preserveAspectRatio="xMidYMid slice"/></g><ellipse cx="260" cy="315" rx="197" ry="251" fill="none" stroke="{Y}" stroke-width="8"/><ellipse cx="260" cy="315" rx="250" ry="305" fill="none" stroke="{Y}" stroke-width="22" stroke-linecap="round" stroke-dasharray="0 34.9"/></svg>'''
L.append(('puntos-crema',tag('ella eligió',98,112,-3,F,48,8,'#fff')+big('de qué se<br>hablaba',94,176,122)+im('peri1',520,420,560,8,1)
 +f'<div class="pola" style="left:84px;top:500px;transform:rotate(-5deg)"><img src="../hm/img/netflix.jpg"><span>post: @netflixlat</span></div>'+cinta(206,478,160,-9,'rgba(190,222,243,.88)')+marco+st(MONO,672,318,210,5,7,'0 0 120 80')
 +im('nota2',60,950,960,-1,6,'height:408px')+tx('<b>Quien pone el tema, guía la plática.</b> Desde el inicio, Lupita insistió en Miguel.<br><br><b>En tu negocio:</b> cuenta tu historia antes de que alguien más la cuente por ti.',172,1030,740,35,'z-index:8')
 +st(coraz(F),452,850,120,-12,8)+st(ast('#5aa9dc'),876,120,150,10)+st(estre('#ffb21a'),800,250,100,12)))
# 5 no movió
L.append(('rayas-rosa',tag('en la final,',98,120,-3,Y,48)+big('no movió<br>su caja',94,184,128)
 +im('cielo',34,480,460,-4,2)+im('amar',586,480,460,4,2)+im('caja',94,574,336,-3,4)+im('caja',648,574,336,3,4)
 +mano('la del Vikingo',130,788,50,-3,K)+mano('la de Lupita',700,790,50,3,K)+moneda(936,726,100,14)+moneda(904,508,88,8)+st(corona,730,456,150,4,7)
 +flecha('M150 60Q84 -10 14 52',462,650,160,90,9)+st(equis,488,622,104,0,10)
 +im('nota2',60,900,960,1,4,'height:408px')+tx('Miguel le pasó la caja del Vikingo. Al abrirlas, <b>el dinero estaba con ella.</b><br><br><b>Suerte aparte:</b> si tu competencia baja precios, no siempre te toca bajarlos a ti.',172,986,740,35,'z-index:8')
 +st(flor('#ffb21a',F),860,150,160,0)+st(ast(F),60,1180,120,8,8)))
# 6 mentí
L.append(('tela-puntos',im('esq2',470,980,680,0,1)+im('peri2',560,120,480,8,1)+im('foto-sonrisa',500,120,540,4,3)+cinta(700,120,170,-4)
 +tag('su respuesta:',84,136,-4,Y,44)+big('«mentí y<br>traicioné',70,214,112,-2)+tag('en un reality de mentiras»',74,486,-2,F,38,10,'#fff')
 +f'<div class="res" style="left:92px;top:640px;transform:rotate(-4deg)"><b>★<i>★★★★</i></b><span>«no era lo que<br>esperaba»</span></div>'+cinta(206,620,150,-12,'rgba(190,222,243,.9)')
 +im('nota2',60,890,960,-1,5,'height:408px')+tx('Así respondió a las críticas: <b>no lo negó.</b><br><br><b>¿Te dejaron una mala reseña?</b> Primero acepta lo que pasó y después explica. Al revés suena a pretexto.',172,974,740,35,'z-index:8')
 +st(coraz(F),900,742,130,12,8)+st(ast('#5aa9dc'),60,1200,120,0,8)))
# 7 gana / cuesta
L.append(('cuadros-rosa',im('amar',10,90,740,-4,2,'height:470px')+im('cielo',330,480,740,3,3,'height:470px')
 +tag('en un reality, mentir',116,176,-4,'#fffdf8',42)+big('gana',130,232,184,-4)+tag('en tu negocio, mentir',452,580,3,F,42,9,'#fff')+big('cuesta',446,632,174,3)
 +moneda(610,150,150,10)+moneda(700,262,104,-14)+moneda(566,292,84,8)+st(corona,770,120,190,10)+st(rayo(F),120,600,190,-10,6)+st(ast(F),250,760,130,8,6)
 +im('nota2',60,920,960,-1,5,'height:408px')+tx('En el juego se gana una vez y se acaba. En un negocio necesitas que regresen, y <b>nadie vuelve con quien le mintió.</b><br><br>Eso es <b>confianza de marca.</b>',172,1006,740,35,'z-index:8')+st(coraz(F),850,1140,120,10,9)))
# 8 cierre
L.append(('rayas-cielo',im('esq1',-60,-60,520,0,1)+im('esq2',430,1010,720,0,1)+im('peri3',420,40,680,7,1)
 +tag('entonces, ¿el marketing es mentir?',110,190,-3,Y,46,10)+big('no: es que<br>te crean',96,264,156,-2)
 +f'<img src="el/vestido.png" style="left:470px;top:520px;width:640px;z-index:4">'
 +im('nota',30,650,560,-4,5,'height:290px')+tx('<b>Guarda este post</b> para cuando lo necesite tu negocio',104,734,410,37,'z-index:8;transform:rotate(-3deg)')
 +im('mitad',-80,994,1240,0,6)+tx('Cuéntame en los comentarios:',90,1112,900,37,'color:#fff;text-align:center')+big('¿jugada maestra o traición?',0,1178,66,-1,9,K,'width:1080px;text-align:center')
 +st(corona,770,480,150,8,7)+st(ast(F),60,920,130,8,8)+st(flor(P,'#ffb21a'),910,70,150,0,8)))
css='''*{margin:0;box-sizing:border-box}body{width:1080px}section.s{position:relative;width:1080px;height:1350px;overflow:hidden;background-size:cover;font-family:Poppins;color:#4a1f2b}
.s>*{position:absolute}.st{overflow:visible;filter:drop-shadow(2px 6px 5px rgba(74,31,43,.28))}
.st>g:first-child,.st>g:first-child *{stroke:#fffdf8!important}.st>g:first-child>*{stroke-width:18!important}.st>g:first-child g *{stroke-width:22!important}
svg.st[viewBox^="-20"]>g:first-child *{stroke:initial!important}
.big{font-family:"Bagel Fat One";line-height:1.0;letter-spacing:-.01em;-webkit-text-stroke-color:#fffdf8;paint-order:stroke fill;stroke-linejoin:round;filter:drop-shadow(3px 9px 6px rgba(74,31,43,.28));white-space:nowrap}
.tag{padding:.14em .5em .16em;font-weight:700;letter-spacing:-.035em;white-space:nowrap;box-shadow:2px 6px 9px rgba(74,31,43,.2)}
.tx{line-height:1.36;letter-spacing:-.02em;z-index:9}.tx b{font-weight:700}.mano{font-family:"Caveat Brush";z-index:8;white-space:nowrap;line-height:1}
.cinta{height:44px;opacity:.95;background-image:repeating-linear-gradient(90deg,rgba(255,255,255,.28) 0 9px,transparent 9px 18px);clip-path:polygon(0 0,3% 18%,0 36%,3% 54%,0 72%,3% 88%,0 100%,100% 100%,97% 86%,100% 70%,97% 52%,100% 34%,97% 16%,100% 0)}
.fl{overflow:visible}.fl>path{fill:none;stroke:#e23a74;stroke-width:9;stroke-linecap:round}
.ficha{width:262px;height:300px;z-index:5;padding:26px;text-align:center;border:12px solid #fffdf8;box-shadow:4px 12px 16px rgba(74,31,43,.28)}.ficha i{display:block;font:normal 150px/1 "Bagel Fat One";color:#fffdf8;-webkit-text-stroke:0;text-shadow:0 4px 0 rgba(74,31,43,.2)}.ficha b{display:block;font:400 58px/1 "Caveat Brush";margin-top:10px}
.pola{z-index:5;width:384px;background:#fffdf8;padding:18px 18px 14px;box-shadow:4px 12px 16px rgba(74,31,43,.3)}.pola img{width:100%;display:block}.pola span{display:block;font:500 24px Poppins;text-align:center;padding-top:8px}
.res{z-index:6;width:370px;background:#fffdf8;padding:22px 26px;border-radius:18px;box-shadow:4px 12px 16px rgba(74,31,43,.28)}.res b{font-size:46px;line-height:1;color:#ffb21a;letter-spacing:4px}.res i{font-style:normal;color:#ead9dc}.res span{display:block;font:400 42px/1.05 "Caveat Brush";margin-top:8px}'''
h='<!doctype html><html lang="es"><meta charset="utf-8"><title>¿El marketing es mentir?</title><link rel="stylesheet" href="fonts.css"><style>'+css+'</style><body>'
for i,(b,c) in enumerate(L,1):h+=f'<section class="s" id="s{i}" style="background-image:url(el/{b}.jpg)">{c}</section>'
open('carrusel.html','w').write(h)

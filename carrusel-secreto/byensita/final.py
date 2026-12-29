import re
V,R,B,C,G,N='#451222','#c92c55','#f3dfa0','#f8f3ea','#1f4a3f','#1d1719'
def caja(w,c,ab=False,l=B):
    t=f'<path d="M8 46 24 4h92l16 42Z" fill="{N}"/><g fill="{B}" stroke="{N}" stroke-width="3"><rect x="28" y="22" width="40" height="34" transform="rotate(-8 48 40)"/><rect x="72" y="20" width="40" height="34" transform="rotate(7 92 38)"/><rect x="50" y="14" width="40" height="40"/></g><path d="M70 22v24M76 27c-3-4-12-3-12 2s12 4 12 9-10 6-13 1" fill="none" stroke="{N}" stroke-width="3"/>' if ab else f'<rect x="4" y="16" width="132" height="34" rx="5" fill="{c}"/><rect x="4" y="44" width="132" height="6" fill="#0003"/>'
    return f'<svg width="{w}" viewBox="0 0 140 130" style="display:block;overflow:visible">{t}<rect x="8" y="48" width="124" height="78" rx="4" fill="{c}"/><path d="M70 70a11 11 0 0 1 6 20l5 20H59l5-20a11 11 0 0 1 6-20Z" fill="{l}"/></svg>'
P=lambda x,y,w,t,e='':f'<p class="ab" style="left:{x}px;top:{y}px;width:{w}px;{e}">{t}</p>'
def H(a,b,c,hl,s=108):return f'<h2 style="color:{c};font-size:{s}px">{a}<br><i style="background:linear-gradient(transparent 14%,{hl} 14% 92%,transparent 92%)">{b}</i></h2>'
def M(t,x,bg,c,tb='#f7e08a'):return f'<div class="mk" style="background:{bg};color:{c}"><span class="ci" style="background:{tb}">{t}</span>{x}</div>'
def foto(s,x,y,w,h,r,e=''):return f'<div class="fo" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({r}deg)"><img src="{s}" style="{e}"></div>'
I='../hm/img/'
L=[]
gr=''.join(f'<div>{caja("100%",R if i==8 else V,i==8)}</div>' for i in range(12))
L.append((C,N,H('12 cajas','iguales por fuera',V,'#f7cbd8')+P(84,344,880,'Cada famoso recibió una. Once estaban vacías y una guardaba los 2 millones.')
 +f'<div class="ab gr">{gr}</div>'+M('propuesta de valor','Tu cliente también ve muchas cajas iguales. <b>Si no le dices qué hay en la tuya, elige por precio.</b>',V,C)))
fi=''.join(f'<div class="fi"><div style="width:104px">{caja(104,R if i==2 else "#3f7a69",i==2)}</div><div><b style="color:{B if i==2 else C}">{n}</b>{t}</div></div>' for i,(n,t) in enumerate((('Paolita Suárez','La primera millonaria.'),('Gusgri','El segundo. Lo eliminaron con el dinero.'),('Lupita','La tercera. Y la que ganó.'))))
L.append((G,C,H('No fue la primera','en tener el dinero',B,'#2f6254',104)+f'<div class="ab" style="left:84px;top:366px;width:912px">{fi}</div>'
 +M('ventaja del segundo','Llegar después te deja ver qué delató a los demás. <b>No necesitas ser la primera marca, sino la que mejor aprendió.</b>',B,N,'#f7cbd8')))
L.append((V,C,H('Puso a otro','en la mira',B,'#6d2338',112)+P(84,352,900,'Desde los primeros episodios insistió en que el millonario era Miguel Martínez.')
 +foto(I+'netflix.jpg',128,500,340,390,-4,'object-position:50% 50%')+foto(I+'miguel-lentes.jpg',500,506,450,372,3,'object-position:46% 30%')+P(560,884,400,'post: @netflixlat','font-size:24px;opacity:.65;text-align:right')
 +M('encuadre','<b>Quien pone el tema decide de qué se habla.</b> Si tú no cuentas tu historia, alguien más la cuenta por ti.','#f7cbd8',N)))
vo=''.join(f'<div class="vo" style="left:{x}px;top:{y}px;transform:rotate({r}deg)">Susana</div>' for x,y,r in ((70,40,-6),(230,12,4),(388,45,-3),(546,8,5),(704,42,-4),(860,14,5)))
L.append(('#f3c3d0',V,H('Susana era su aliada.','Salió con 6 votos',V,'#fbe6ec',100)+f'<div class="ab" style="left:0;top:404px;width:1080px">{vo}</div>'
 +P(84,740,900,'Lupita la señaló cuando ya escondía el dinero. Se salvó, pero en redes no se lo perdonaron.')
 +M('confianza de marca','Engañar te puede dar una venta. <b>Recuperar al cliente que se sintió usado cuesta mucho más.</b>',V,C)))
fn=''.join(f'<div class="ab" style="left:{x}px;top:130px;width:216px;text-align:center">{caja(216,c,n=="Lupita")}<div style="font:400 50px Gloock;margin-top:10px">{n}</div></div>' for n,x,c in (('Vikingo',0,G),('Miguel',348,G),('Lupita',696,R)))
fn+=f'<svg class="ab" style="left:0;top:0;overflow:visible" width="912" height="140"><path d="M111 125C190-10 620-20 770 92" fill="none" stroke="{N}" stroke-width="7" stroke-linecap="round" stroke-dasharray="2 18"/><path d="M738 92l36 6 0-38" fill="none" stroke="{N}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>'
L.append((B,N,H('En la final,','no movió su caja',V,'#fbf1cf',112)+P(84,352,900,'Miguel le pasó la del Vikingo. Al abrirlas, el dinero estaba con ella.')
 +f'<div class="ab" style="left:84px;top:476px;width:912px">{fn}</div>'+M('consistencia','También hubo suerte, claro. Pero <b>no todo cambio de tu competencia merece que tú cambies de estrategia.</b>',V,C,'#f7cbd8')))
L.append((G,C,H('«Mentí y traicioné','en un reality<br>de mentiras»',B,'#2f6254',108)+P(84,520,410,'Así les contestó a las críticas: lo aceptó y recordó de qué trataba el juego.','font-size:42px')
 +foto(I+'sonrisa.jpg',540,478,410,404,4,'object-position:50% 0;transform:scale(1.5);transform-origin:52% 12%;filter:grayscale(1) contrast(1.08)')+M('manejo de crisis','<b>Primero acepta lo que pasó y luego da contexto.</b> Al revés suena a pretexto.',C,N)))
li=''.join(f'<li>{t}</li>' for t in ('Decir qué te hace diferente','Aprender de quien fue antes','Contar tu propia historia','No cambiar por presión','Dar la cara en una crisis'))
L.append((V,C,H('Mentir gana realities.','No gana clientes',B,'#6d2338',100)+P(84,372,700,'Lo que sí le copiaría:','font:400 52px Gloock')+f'<ul class="ab">{li}</ul>'
 +foto(I+'ganadora.jpg',640,440,350,440,4,'object-position:50% 0;filter:saturate(.85)')+f'<div class="ab" style="left:84px;top:980px;width:912px;background:#f7e08a;color:{N};border:3px solid {N};padding:26px 34px 32px;text-align:center;transform:rotate(-1.5deg);font:400 66px/1.08 Gloock;letter-spacing:-.025em">¿Jugada maestra o traición?<span style="display:block;font:600 36px Figtree;letter-spacing:-.02em;margin-top:12px">Te leo en los comentarios</span></div>'))
css=f'''@font-face{{font-family:DMI;src:url(fonts/dmserif-i.ttf)}}*{{box-sizing:border-box;margin:0}}section{{position:relative;width:1080px;height:1350px;overflow:hidden;font:500 39px/1.34 Figtree;letter-spacing:-.015em;padding:88px 84px}}
h2{{font-family:Gloock;font-weight:400;line-height:1.06;letter-spacing:-.025em;white-space:nowrap}}h2 i{{font-family:DMI;font-size:.98em;padding:0 .1em 0 .04em;margin-left:-.04em}}b{{font-weight:800}}.ab{{position:absolute}}
.mk{{text-wrap:balance;position:absolute;left:84px;right:84px;bottom:128px;min-height:264px;padding:66px 42px 40px;font-size:41px;line-height:1.28;letter-spacing:-.025em}}.ci{{position:absolute;left:32px;top:-38px;color:{N};border:3px solid {N};font-size:46px;font-weight:800;letter-spacing:-.045em;line-height:1.1;padding:8px 20px 13px;transform:rotate(-2deg)}}
.gr{{left:84px;top:520px;width:912px;display:grid;grid-template-columns:repeat(6,1fr);gap:44px 22px}}.fi{{display:flex;gap:34px;align-items:center;padding:20px 0;border-top:2px solid #ffffff3a}}.fi b{{display:block;font:400 62px/1.1 Gloock}}
.fo{{position:absolute;background:#fff;padding:12px;box-shadow:0 8px 18px #0003}}.fo{{overflow:hidden;border:12px solid #fff;padding:0!important}}.fo img{{width:100%;height:100%;object-fit:cover;display:block}}
.vo{{position:absolute;width:148px;height:225px;background:{C};transform-origin:center;box-shadow:0 8px 16px #45122230;display:grid;place-items:center;color:{V};font:400 38px Gloock}}
ul{{left:84px;top:458px;width:520px;padding:0;list-style:none;font-size:41px;line-height:1.2;font-weight:600}}li{{padding:19px 0;border-bottom:2px solid #ffffff33}}.us{{position:absolute;left:84px;bottom:54px;font-size:27px;font-weight:500;letter-spacing:.01em}}.tx{{position:absolute;left:0;top:0;width:1080px;mix-blend-mode:multiply;pointer-events:none}}'''
h=''.join(f'<section class="s" id="s{i}" style="background:{b};color:{c}">{x}<div class="us">@<b>BYENSITA</b>MKT</div><img class="tx" src="el/textura.png"></section>' for i,(b,c,x) in enumerate(L,1))
open('final.html','w').write(f'<!doctype html><html lang="es"><meta charset="utf-8"><link rel="stylesheet" href="fonts.css"><style>{css}</style><body style="margin:0">{h}')

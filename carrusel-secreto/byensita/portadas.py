import re
src=open('gen.py').read();exec(src[src.index("css='''"):src.index("\nopen(")])
exec(src[:src.index("L=[]")])
ar='<b class="a">@byensitamkt</b>'
fl=lambda p,x,y,w,h:f'<svg viewBox="0 0 {w} {h}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;overflow:visible;z-index:6"><path d="{p}" fill="none" stroke="#4b1527" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
A=('rosa','<div class="marco"><p class="se" style="font-size:98px;text-align:center;color:#4b1527;line-height:1">mintió y traicionó</p><div class="fo"><img src="../hm/img/ganadora.jpg"></div><p class="it2" style="font-size:78px;text-align:center;color:#4b1527;line-height:1">¿y si es buen marketing?</p></div>'+ar)
B=('vino','<div class="c" style="top:92px;z-index:5"><span class="cinta" style="display:inline-block;font-size:46px">Lupita Villalobos ganó 2 millones</span></div><p class="c g" style="top:186px;font-size:62px;z-index:5;color:#fff">y nos dejó una duda: ¿vender es</p>'
 +'<p class="c g" style="top:262px;font-size:292px;letter-spacing:-.07em;color:#f0dc8c;line-height:1;left:0">mentir?</p>'
 +'<img src="el/lupita.png" style="left:-80px;top:436px;width:1240px;z-index:3;filter:grayscale(1) contrast(1.06)"><div style="left:0;bottom:0;width:1080px;height:150px;background:linear-gradient(rgba(61,20,33,0),#3d1421 60%);z-index:4"></div>'+ar)
et=lambda t,x,y,r,s,bg,c:f'<span class="caja" style="left:{x}px;top:{y}px;font-size:{s}px;transform:rotate({r}deg);background:{bg};color:{c};z-index:5">{t}</span>'
C=('azul','<div class="c" style="top:88px"><p class="it2" style="font-size:78px;color:#4b1527">el marketing según</p><p class="g" style="font-size:118px;margin-top:4px">Lupita Villalobos</p></div>'
 +'<img src="el/vestido.png" style="left:20px;top:396px;width:1040px;z-index:3;filter:saturate(.72) drop-shadow(0 8px 14px rgba(40,40,70,.14))">'
 +et('mintió',88,470,-6,96,'#fff','#dc9fd2')+et('traicionó',76,650,4,84,'#fff','#4b1527')+et('ganó 2 millones',282,1096,-3,88,'#f6ebb9','#4b1527')
 +'<div style="left:0;bottom:0;width:1080px;height:122px;background:#3d1421;z-index:4"></div><b class="a" style="color:#f8e4ed;bottom:44px">@byensitamkt</b>')
css+='''.marco{left:90px;top:84px;width:900px;height:1150px;background:#fff;padding:44px 48px;box-shadow:0 10px 26px rgba(75,21,39,.12)}.fo{height:838px;margin:30px 0 32px;overflow:hidden}.fo img{width:100%;height:100%;object-fit:cover;object-position:50% 0;filter:saturate(.82)}p.c{position:absolute}'''
open('portadas.html','w').write('<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="fonts.css"><style>'+css+'</style><body style="margin:0">'+''.join(f'<section class="s {b}" id="s{i}">{c}</section>' for i,(b,c) in enumerate((A,B,C),1)))

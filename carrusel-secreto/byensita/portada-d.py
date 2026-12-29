import math
R='#c92c55'
def burst():
    k=[(1,.42),(.7,.4),(.95,.36),(.62,.4),(1,.44),(.72,.38),(.9,.4),(.66,.42),(.98,.4),(.7,.4)];p=[]
    for i,(o,n) in enumerate(k):
        for r,a in((o,2*i),(n,2*i+1)): t=a*math.pi/len(k);p.append(f'{50+50*r*math.sin(t):.1f},{50-50*r*math.cos(t):.1f}')
    return ' '.join(p)
ic=['<path d="M4 20Q20 4 36 20Q20 36 4 20Z"/><circle cx="20" cy="20" r="5"/>','<path d="M20 34C2 22 4 8 13 8Q18 8 20 14Q22 8 27 8C36 8 38 22 20 34Z"/>','<rect x="5" y="14" width="30" height="20" rx="2"/><path d="M5 14L10 6H30L35 14M20 14V20"/>','<circle cx="20" cy="20" r="15"/><path d="M25 14Q20 10 16 14T20 20T24 26Q20 30 15 26M20 8V32"/>','<path d="M8 25L20 13L32 25"/>']
icons=''.join(f'<svg viewBox="0 0 40 40" style="position:absolute;left:88px;top:{888+i*62}px;width:36px" fill="none" stroke="{R}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{d}</svg>' for i,d in enumerate(ic))
h=f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="fonts.css"><style>@font-face{{font-family:DMI;src:url(fonts/dmserif-i.ttf)}}*{{margin:0;box-sizing:border-box}}
section{{position:relative;width:1080px;height:1350px;overflow:hidden;background:#f8f3ea;font-family:Figtree;color:#1d1719;text-align:center}}section>*{{position:absolute}}p{{left:0;width:1080px;white-space:nowrap}}</style><body style="margin:0"><section class="s" id="s1">
<p style="top:62px;font-size:29px;letter-spacing:.01em">@<b>BYENSITA</b>MKT</p>
<p style="top:134px;font-size:54px;letter-spacing:-.035em"><b>Lupita te enseña</b> a hacer</p>
<p style="top:178px;font-size:172px;font-weight:800;letter-spacing:-.055em;color:{R};line-height:1.05">MARKETING</p>
<p style="top:348px;font:118px/1.02 DMI;letter-spacing:-.03em"><span style="background:linear-gradient(transparent 17%,#f7cbd8 17% 88%,transparent 88%);padding:0 .06em 0 .02em">¡mintiendo,</span> amiga!</p>
<svg viewBox="0 0 100 100" style="left:520px;top:560px;width:640px;transform:rotate(-4deg)"><polygon points="{burst()}" fill="{R}"/></svg>
<img src="el/caja.png" style="left:724px;top:536px;width:330px;transform:rotate(10deg);filter:saturate(.75) contrast(1.05)">
<img src="../hm/img/miguel-lentes.jpg" style="left:112px;top:530px;width:262px;height:270px;object-fit:cover;object-position:47% 0;transform:rotate(-5deg);filter:grayscale(1) contrast(1.15)">
<img src="el/lupita-centro.png" style="left:74px;top:494px;width:990px">
{icons}
<div style="left:140px;top:1112px;background:#f7e08a;border:3px solid #1d1719;padding:12px 24px 16px;font-size:49px;letter-spacing:-.04em;line-height:1.1;white-space:nowrap;transform:rotate(-2deg)">traicionó a su aliada y ganó <b>2 millones…</b></div>
<img src="el/textura.png" style="left:0;top:0;width:1080px;mix-blend-mode:multiply">
</section>'''
open('portada-d.html','w').write(h)

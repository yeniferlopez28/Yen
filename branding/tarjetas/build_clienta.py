import segno, io
exec(open('build_cards.py').read().split('# Página')[0])
s=open('build_cards.py').read(); exec(s[s.index("css=f'''"):s.index("</style>'''")+len("</style>'''")])
INK=C['olivo']
ICON={
'ig':f'<rect x="-5" y="-5" width="10" height="10" rx="3" fill="none" stroke="{INK}" stroke-width="1.1"/><circle r="2.3" fill="none" stroke="{INK}" stroke-width="1.1"/><circle cx="2.9" cy="-2.9" r=".7" fill="{INK}"/>',
'wa':f'<path d="M0,-5A5,5 0 1 1 -4.2,2.6L-5,5L-2.5,4.3A5,5 0 0 0 0,5" fill="none" stroke="{INK}" stroke-width="1.1" stroke-linejoin="round"/><path d="M-1.9,-2C-2.3,-0.4 -0.6,2.2 1.6,2.3C2.3,2.3 2.5,1.5 2.3,1.2L1.2,0.6L0.6,1.2C-0.3,0.8 -0.8,0.2 -1.1,-0.6L-0.5,-1.2L-1,-2.4C-1.3,-2.6 -1.7,-2.4 -1.9,-2Z" fill="{INK}"/>',
'map':f'<path d="M0,5.4C-3,1.6 -4.2,-0.6 -4.2,-1.8A4.2,4.2 0 0 1 4.2,-1.8C4.2,-0.6 3,1.6 0,5.4Z" fill="none" stroke="{INK}" stroke-width="1.1"/><circle cy="-1.8" r="1.5" fill="{INK}"/>'}
def qr(data,icon,size_mm):
    q=segno.make(data,error='h',micro=False); n=q.symbol_size(border=0)[0]
    d=''.join(f'M{x},{y}h1v1h-1z' for y,row in enumerate(q.matrix) for x,v in enumerate(row) if v)
    c=n/2; r=n*0.15
    return f'<svg viewBox="0 0 {n} {n}" style="width:{size_mm}mm;height:{size_mm}mm;display:block" shape-rendering="crispEdges"><path d="{d}" fill="{INK}"/><circle cx="{c}" cy="{c}" r="{r}" fill="#fff" shape-rendering="geometricPrecision"/><g transform="translate({c},{c}) scale({r/7.2})" shape-rendering="geometricPrecision">{ICON[icon]}</g></svg>'
QRS=[('https://instagram.com/belagdl','ig'),('https://wa.me/523314248036','wa'),('https://maps.google.com/?q=Rio+Tizapan+1204,+Col.+Atlas,+Guadalajara,+Jalisco','map')]
GIFT=f'<svg viewBox="0 0 20 20" style="width:4.2mm;display:block"><rect x="3" y="8" width="14" height="10" fill="{C["cereza"]}"/><rect x="2" y="5.5" width="16" height="3.5" fill="{C["cereza"]}"/><rect x="9.2" y="5.5" width="1.6" height="12.5" fill="#fff"/><path d="M10,5.5C7,1 3.5,3 5.5,5.5ZM10,5.5C13,1 16.5,3 14.5,5.5Z" fill="none" stroke="{C["cereza"]}" stroke-width="1.4"/></svg>'
def cell(i):
    t={0:'10%',5:'20%',9:'100%'}.get(i); g=i in (2,7)
    inner=GIFT if g else (f'<span style="font-size:{4.6 if t=="100%" else 5.2}pt;font-weight:600;color:{INK}">{t}</span>' if t else '')
    return f'<div style="width:8.6mm;height:8.6mm;border-radius:50%;border:.28mm solid {INK};display:flex;align-items:center;justify-content:center">{inner}</div>'
# Frente: salvia con patrón tonal de B y destellos
import random
def pattern(col):
    random.seed(7); out=''
    for gy in range(6):
        for gx in range(9):
            x=gx*11.5-3+(5.7 if gy%2 else 0)+random.uniform(-1.5,1.5); y=gy*10.5-3+random.uniform(-1.2,1.2)
            if (gx+gy)%3==0: out+=f'<div style="position:absolute;left:{x+2}mm;top:{y+2}mm">{spark(col,2.4)}</div>'
            else: out+=f'<div style="position:absolute;left:{x}mm;top:{y}mm;transform:rotate({random.uniform(-18,18)}deg)">{B(col,7)}</div>'
    return out
front=f'<div style="position:absolute;inset:0">{pattern("#AFB99F")}</div><div class="c">{logo(C["leche"],46)}</div>'
front_c=f'<div style="position:absolute;inset:0">{pattern("#621B27")}</div><div class="c">{logo(C["nude"],46)}</div>'
back=f'''<div style="position:absolute;left:9.5mm;top:8mm;display:flex;flex-direction:column;gap:1.6mm">{''.join(qr(d,i,11.6) for d,i in QRS)}</div>
<div style="position:absolute;left:24.6mm;top:8mm;bottom:8mm;border-left:.3mm solid {INK}"></div>
<div style="position:absolute;left:29mm;right:9mm;top:8.6mm;color:{INK}">
 <div style="font-size:6.4pt;font-weight:600;letter-spacing:.4pt;text-align:center">TARJETA DE CLIENTA FAVORITA</div>
 <div style="display:flex;align-items:flex-end;gap:2mm;margin:2.4mm 0 0 3mm;font-size:5.6pt"><span>Pertenece a</span><span style="flex:1;border-bottom:.25mm solid {INK};margin-bottom:.5mm"></span></div>
 <div style="display:grid;grid-template-columns:repeat(5,8.6mm);justify-content:space-between;row-gap:2.6mm;margin-top:3.4mm">{''.join(cell(i) for i in range(10))}</div>
 <div style="display:flex;justify-content:space-between;align-items:center;margin-top:3mm;font-size:5.2pt"><span>tel. 33 1424 8036</span><span class="it" style="font-size:8pt">Glow up, girl!</span></div></div>'''
for n,bg,inner in [('clienta-frente',C['salvia'],front),('clienta-frente-cereza',C['cereza'],front_c),('clienta-reverso','#FFFFFF',back)]:
    open(f'{n}.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8">{css}</head><body><div class="pg" id="pg" style="background:{bg}">{inner}</div></body></html>')
open('clienta.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8">{css}</head><body><div class="pg" style="background:{C["salvia"]}">{front}</div><div class="pg" style="background:#fff">{back}</div></body></html>')

open('clienta-cereza.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8">{css}</head><body><div class="pg" style="background:{C["cereza"]}">{front_c}</div><div class="pg" style="background:#fff">{back}</div></body></html>')

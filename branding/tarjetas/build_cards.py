import json
P=json.load(open('../paths.json'))
LD,LW,LH=P['logo']['d'],P['logo']['w'],P['logo']['h']
BD,BW,BH=P['B']['d'],P['B']['w'],P['B']['h']
C=dict(salvia='#B7C0A6',olivo='#4A5240',leche='#F6F2EA',nude='#EAD3C8',cereza='#6B1E2B',salviac='#DCE1D1')
def logo(c,w): return f'<svg viewBox="0 0 {LW} {LH}" style="width:{w}mm;display:block"><path fill="{c}" fill-rule="evenodd" d="{LD}"/></svg>'
def B(c,h): return f'<svg viewBox="0 0 {BW} {BH}" style="height:{h}mm;display:block"><path fill="{c}" fill-rule="evenodd" d="{BD}"/></svg>'
SP='M0,-10C1,-2 2,-1 10,0C2,1 1,2 0,10C-1,2 -2,1 -10,0C-2,-1 -1,-2 0,-10Z'
def spark(c,s): return f'<svg viewBox="-10 -10 20 20" style="width:{s}mm;height:{s}mm;display:inline-block;vertical-align:middle"><path fill="{c}" d="{SP}"/></svg>'
def almond(w,h,stroke,fill='none',inner=''):
    return f'<div style="position:relative;width:{w}mm;height:{h}mm"><svg viewBox="0 0 100 120" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%"><path d="M50,2C84,2 98,38 98,66L98,118L2,118L2,66C2,38 16,2 50,2Z" fill="{fill}" stroke="{stroke}" stroke-width="2.2" vector-effect="non-scaling-stroke"/></svg><div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;padding-top:1.5mm">{inner}</div></div>'
# Página = 96 x 56 mm (9 x 5 cm + 3 mm de rebase por lado). Zona segura: 4 mm dentro del corte = 7 mm del borde.
pages={}
pages['presentacion-frente']=(C['leche'],f'<div class="c">{logo(C["olivo"],46)}</div>')
pages['presentacion-reverso']=(C['olivo'],f'''<div style="position:absolute;left:10mm;top:10mm;color:{C['leche']}">
<div class="ser" style="font-size:17pt;line-height:1">Karla Guzmán</div>
<div class="cap" style="color:{C['salvia']};margin-top:1.6mm">Nail artist</div>
<div style="font-size:6.6pt;line-height:1.75;margin-top:6mm;letter-spacing:.15pt">Río Tizapán 1204, Col. Atlas<br>Guadalajara, Jalisco<br>WhatsApp 33 1424 8036<br>@belagdl</div></div>
<div style="position:absolute;right:10mm;bottom:9mm">{B(C['salvia'],17)}</div>''')
pages['visitas-frente']=(C['salvia'],f'''<div class="c" style="gap:3.6mm">{logo('#fff',40)}<div class="cap" style="color:#fff">{spark('#fff',2)}&nbsp; Tarjeta de visitas &nbsp;{spark('#fff',2)}</div></div>''')
slots=''.join(almond(9.2,10.6,C['olivo'],'#fff' if i==9 else 'none',(f'<span class="it" style="font-size:6pt;color:{C["cereza"]}">regalo</span>' if i==9 else f'<span style="font-size:5pt;color:{C["olivo"]};opacity:.55">{i+1}</span>')) for i in range(10))
pages['visitas-reverso']=(C['leche'],f'''<div style="position:absolute;left:10mm;right:10mm;top:8.5mm;color:{C['olivo']}">
<div style="display:flex;justify-content:space-between;align-items:flex-end"><div class="ser" style="font-size:12pt;line-height:1">Tus visitas <i>a Bela</i></div><div class="cap" style="font-size:4.6pt;color:{C['cereza']};text-align:right;line-height:1.5">Tu décima visita<br>es regalo</div></div>
<div style="display:grid;grid-template-columns:repeat(5,9.2mm);justify-content:space-between;row-gap:2.6mm;margin-top:3.6mm">{slots}</div>
<div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:3.4mm;font-size:5.6pt"><div>Nombre <span style="display:inline-block;width:30mm;border-bottom:.25mm solid {C['olivo']}"></span></div><div style="opacity:.8">WhatsApp 33 1424 8036</div></div></div>''')
css=f'''<link rel="stylesheet" href="../fonts/fonts.css"><style>@page{{size:96mm 56mm;margin:0}}*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:Montserrat;-webkit-print-color-adjust:exact;print-color-adjust:exact}}.pg{{width:96mm;height:56mm;position:relative;overflow:hidden;page-break-after:always}}
.c{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center}}.ser{{font-family:'Cormorant Garamond'}}.it{{font-family:'Cormorant Garamond';font-style:italic}}
.cap{{font-size:5.4pt;letter-spacing:1.6pt;text-transform:uppercase;font-weight:500}}</style>'''
for n,(bg,inner) in pages.items():
    open(f'{n}.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8">{css}</head><body><div class="pg" id="pg" style="background:{bg}">{inner}</div></body></html>')
for card in ['presentacion','visitas']:
    body=''.join(f'<div class="pg" style="background:{pages[f"{card}-{s}"][0]}">{pages[f"{card}-{s}"][1]}</div>' for s in ['frente','reverso'])
    open(f'{card}.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8">{css}</head><body>{body}</body></html>')

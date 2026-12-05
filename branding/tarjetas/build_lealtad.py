exec(open('build_cards.py').read().split('# Página')[0])
exec('css=f\'\'\'<link rel="stylesheet" href="../fonts/fonts.css"><style>@page{{size:96mm 56mm;margin:0}}*{{margin:0;padding:0;box-sizing:border-box}}\nbody{{font-family:Montserrat;-webkit-print-color-adjust:exact;print-color-adjust:exact}}.pg{{width:96mm;height:56mm;position:relative;overflow:hidden;page-break-after:always}}\n.c{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center}}.ser{{font-family:\'Cormorant Garamond\'}}.it{{font-family:\'Cormorant Garamond\';font-style:italic}}\n.cap{{font-size:5.4pt;letter-spacing:1.6pt;text-transform:uppercase;font-weight:500}}</style>\'\'\'')
BG=C['olivo']; FG=C['leche']
front=f'''<div class="c">{logo(FG,44)}<div class="cap" style="color:{FG};font-size:4.4pt;letter-spacing:1.4pt;margin-top:3mm;font-weight:600">By Karla Guzmán · Guadalajara</div></div>'''
circ=lambda inner,bg: f'<div style="width:8.8mm;height:8.8mm;border-radius:50%;background:{bg};display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1">{inner}</div>'
circles=''.join(circ('',FG) for _ in range(4))+circ(f'<div style="font-size:6.2pt;font-weight:600;color:{BG}">20%</div><div style="font-size:4pt;font-weight:600;letter-spacing:.5pt;color:{BG};margin-top:.4mm">DESC.</div>',C['salvia'])
back=f'''<div style="position:absolute;left:0;right:0;top:7.2mm;text-align:center;color:{FG}">
 <div style="font-family:'Instrument Serif';font-size:23pt;line-height:.9;letter-spacing:.3pt">TU LEALTAD</div>
 <div style="font-family:'Mrs Saint Delafield';font-size:23pt;line-height:.6;color:{FG};margin:-1.6mm 0 0 10mm">tiene premio</div>
 <div style="font-size:3.9pt;letter-spacing:.35pt;line-height:1.55;width:72mm;margin:2.6mm auto 0;text-transform:uppercase">Gracias por elegirnos como parte de tu rutina de cuidado. Recibe un sello en cada cita y, al completar tu tarjeta, disfruta un 20% de descuento en tu siguiente servicio.</div>
 <div style="display:flex;justify-content:center;gap:3.4mm;margin-top:2.8mm">{circles}</div></div>
<div style="position:absolute;left:9mm;right:9mm;bottom:7.2mm;display:flex;justify-content:space-between;align-items:center;color:{FG};font-size:3.8pt;letter-spacing:.9pt;font-weight:500">
 <span>@BELAGDL</span><span>33 1424 8036</span>{B(FG,5.4)}<span>RÍO TIZAPÁN 1204, COL. ATLAS, GDL</span></div>'''
for n,inner in [('lealtad-frente',front),('lealtad-reverso',back)]:
    open(f'{n}.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8">{css}</head><body><div class="pg" id="pg" style="background:{BG}">{inner}</div></body></html>')
open('lealtad.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8">{css}</head><body><div class="pg" style="background:{BG}">{front}</div><div class="pg" style="background:{BG}">{back}</div></body></html>')

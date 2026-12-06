import base64,json,re
F='/tmp/claude-0/s/715290482093/scratchpad/fonts/'
def u(p,mt=None):
    mt=mt or ('image/png' if p.endswith('.png') else 'image/jpeg' if p.endswith('.jpg') else 'image/svg+xml' if p.endswith('.svg') else 'font/woff2')
    return f'data:{mt};base64,'+base64.b64encode(open(p,'rb').read()).decode()
V,CR,RO,AR,CA,PI='#7A0A1C','#FBF6EC','#F2C9C4','#E8C9A0','#3B1A14','#A9B77E'
def sticker(body,vb='0 0 100 100'):
    # body uses {s} for stroke color; produce white outline layer + normal
    out=re.sub(r'fill="[^"]*"',f'fill="{CR}"',body).replace('{sw}','13').replace('{s}',CR)
    inner=body.replace('{sw}','3.4').replace('{s}',V)
    return f'<svg viewBox="{vb}" style="overflow:visible;filter:drop-shadow(0 4px 6px #3b1a1433)"><g stroke-linejoin="round" stroke-linecap="round">{out}</g><g stroke-linejoin="round" stroke-linecap="round">{inner}</g></svg>'
ICONS={
'Cupcake':f'<path d="M30 56 L70 56 L64 88 L36 88Z" fill="{RO}" stroke="{{s}}" stroke-width="{{sw}}"/><path d="M42 58 L44 86 M50 58 L50 86 M58 58 L56 86" fill="none" stroke="{{s}}" stroke-width="{{sw}}"/><path d="M24 57 C17 47 28 38 35 41 C34 27 66 27 65 41 C72 38 83 47 76 57Z" fill="{CR}" stroke="{{s}}" stroke-width="{{sw}}"/><circle cx="50" cy="24" r="7" fill="{V}" stroke="{{s}}" stroke-width="{{sw}}"/><path d="M50 17 C52 11 56 9 59 9" fill="none" stroke="{{s}}" stroke-width="{{sw}}"/>',
'Galleta':f'<circle cx="50" cy="52" r="34" fill="{AR}" stroke="{{s}}" stroke-width="{{sw}}"/><ellipse cx="38" cy="40" rx="5" ry="4" fill="{CA}"/><ellipse cx="60" cy="38" rx="4" ry="3.5" fill="{CA}"/><ellipse cx="64" cy="60" rx="5" ry="4" fill="{CA}"/><ellipse cx="42" cy="64" rx="4.5" ry="3.5" fill="{CA}"/><ellipse cx="52" cy="52" rx="3" ry="2.5" fill="{CA}"/>',
'Crookie':f'<path d="M10 64 C16 40 36 28 50 28 C64 28 84 40 90 64 C80 58 68 68 50 68 C32 68 20 58 10 64Z" fill="{AR}" stroke="{{s}}" stroke-width="{{sw}}"/><path d="M30 38 C34 50 34 58 32 66 M50 30 L50 68 M70 38 C66 50 66 58 68 66" fill="none" stroke="{{s}}" stroke-width="{{sw}}"/><path d="M22 50 L32 42 L40 54 L50 40 L60 54 L68 42 L78 50" fill="none" stroke="{PI}" stroke-width="5"/>',
'Fresa':f'<path d="M50 90 C28 78 20 56 30 44 C38 35 62 35 70 44 C80 56 72 78 50 90Z" fill="{V}" stroke="{{s}}" stroke-width="{{sw}}"/><path d="M34 40 L42 28 L50 38 L58 28 L66 40 C58 44 42 44 34 40Z" fill="{PI}" stroke="{{s}}" stroke-width="{{sw}}"/><g fill="{CR}"><circle cx="42" cy="54" r="2.2"/><circle cx="58" cy="54" r="2.2"/><circle cx="50" cy="64" r="2.2"/><circle cx="40" cy="70" r="2.2"/><circle cx="60" cy="70" r="2.2"/><circle cx="50" cy="78" r="2.2"/></g>',
'Manga pastelera':f'<path d="M26 18 L74 18 L56 76 L44 76Z" fill="{RO}" stroke="{{s}}" stroke-width="{{sw}}"/><path d="M44 76 L56 76 L53 88 L47 88Z" fill="{V}" stroke="{{s}}" stroke-width="{{sw}}"/><path d="M30 18 C40 26 60 26 70 18" fill="none" stroke="{{s}}" stroke-width="{{sw}}"/>',
'Batidor':f'<path d="M46 56 L46 90 L54 90 L54 56Z" fill="{V}" stroke="{{s}}" stroke-width="{{sw}}"/><path d="M50 56 C30 40 34 10 50 10 C66 10 70 40 50 56Z" fill="none" stroke="{{s}}" stroke-width="{{sw}}"/><path d="M50 56 C40 40 42 12 50 10 C58 12 60 40 50 56Z" fill="none" stroke="{{s}}" stroke-width="{{sw}}"/>',
'Moño':f'<path d="M50 46 C36 30 18 32 20 46 C22 58 38 56 50 46Z" fill="{RO}" stroke="{{s}}" stroke-width="{{sw}}"/><path d="M50 46 C64 30 82 32 80 46 C78 58 62 56 50 46Z" fill="{RO}" stroke="{{s}}" stroke-width="{{sw}}"/><path d="M46 50 L36 80 M54 50 L64 80" fill="none" stroke="{{s}}" stroke-width="{{sw}}"/><circle cx="50" cy="47" r="6" fill="{V}" stroke="{{s}}" stroke-width="{{sw}}"/>',
'Velita':f'<path d="M42 40 L58 40 L58 86 L42 86Z" fill="{RO}" stroke="{{s}}" stroke-width="{{sw}}"/><path d="M42 52 L58 46 M42 64 L58 58 M42 76 L58 70" fill="none" stroke="{V}" stroke-width="3"/><path d="M50 12 C58 22 58 32 50 34 C42 32 42 22 50 12Z" fill="{AR}" stroke="{{s}}" stroke-width="{{sw}}"/>',
}
STK=[[k,sticker(v)] for k,v in ICONS.items()]
def ico(body):
    return f'<svg viewBox="0 0 100 100"><g stroke-linejoin="round" stroke-linecap="round">{body.replace("{sw}","5").replace("{s}",V)}</g></svg>'
HL=[f'<svg viewBox="0 0 100 100"><path d="M50 82 C20 62 12 44 22 32 C32 20 46 26 50 36 C54 26 68 20 78 32 C88 44 80 62 50 82Z" fill="{V}"/></svg>',
 ico(ICONS['Galleta']),ico(ICONS['Crookie']),ico(ICONS['Cupcake']),
 f'<svg viewBox="0 0 100 100"><path d="M18 24 H82 V68 H44 L28 82 V68 H18Z" fill="none" stroke="{V}" stroke-width="6" stroke-linejoin="round"/><path d="M50 58 C38 50 36 44 40 40 C44 36 48 38 50 42 C52 38 56 36 60 40 C64 44 62 50 50 58Z" fill="{V}"/></svg>',
 f'<svg viewBox="0 0 100 100"><path d="M50 14 L60 38 L86 40 L66 57 L72 82 L50 68 L28 82 L34 57 L14 40 L40 38Z" fill="{V}"/></svg>']
A='a/'
R={'O4':u(F+'outfit/package/files/outfit-latin-400-normal.woff2'),'O6':u(F+'outfit/package/files/outfit-latin-600-normal.woff2'),'O8':u(F+'outfit/package/files/outfit-latin-800-normal.woff2'),
 'NOISE':u(A+'noise.png'),'LOGO':u(A+'logo.png'),'HEARTC':u(A+'heart_crema.png'),'HEARTV':u(A+'heart_vino.png'),
 'WMV':u(A+'wm_vino.png'),'WMC':u(A+'wm_crema.png'),'WMA':u(A+'wm_arena.png'),'PMC':u(A+'pm_crema.png'),'PMV':u(A+'pm_vino.png'),'QR':u(A+'qr.svg'),'CROOKIE':u(A+'crookie.jpg'),
 'SUBV':u(A+'sub_vino.png')}
for f in ['minicakes3','cupcakes','circo','xmas']:R['F_'+f]=u(A+'f_'+f+'.jpg')
R['CROOKIE_SVG']=f'''<svg viewBox="26 44 248 212" role="img" aria-label="Caja transparente con faja de marca">
<defs><linearGradient id="cl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".5" stop-color="#fff" stop-opacity=".15"/><stop offset="1" stop-color="#fff" stop-opacity=".45"/></linearGradient>
<clipPath id="bx"><rect x="38" y="78" width="224" height="150" rx="16"/></clipPath>
<filter id="sd" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="6" dy="14" stdDeviation="10" flood-color="#7a0a1c" flood-opacity=".28"/></filter></defs>
<g filter="url(#sd)"><rect x="38" y="78" width="224" height="150" rx="16" fill="#fff" fill-opacity=".35"/></g>
<image href="{R['CROOKIE']}" x="38" y="60" width="224" height="186" preserveAspectRatio="xMidYMid slice" clip-path="url(#bx)"/>
<rect x="38" y="78" width="224" height="150" rx="16" fill="url(#cl)" stroke="#fff" stroke-opacity=".9" stroke-width="2.5"/>
<path d="M50 90 H250 M50 216 H250" stroke="#fff" stroke-opacity=".6" stroke-width="1.5"/>
<rect x="38" y="128" width="224" height="52" fill="{V}"/>
<rect x="38" y="128" width="224" height="52" fill="url(#nzp)" opacity="0"/>
<path d="M38 128 H262 M38 180 H262" stroke="#5e0715" stroke-width="2"/>
<image href="{R['PMC']}" x="60" y="140" width="130" height="23"/>
<text x="62" y="174" font-family="Outfit" font-weight="600" font-size="8" letter-spacing="2" fill="#F7EEDD">CROOKIE · HECHO A MANO</text>
<circle cx="226" cy="154" r="30" fill="#F7EEDD" stroke="{V}" stroke-width="2"/><image href="{R['LOGO']}" x="198" y="126" width="56" height="56"/>
</svg>'''
R['TAG_SVG']=f'''<svg viewBox="0 0 300 300" role="img" aria-label="Etiqueta de regalo">
<defs><filter id="sd2" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="5" dy="12" stdDeviation="9" flood-color="#3b1a14" flood-opacity=".28"/></filter></defs>
<path d="M150 20 C120 60 170 70 150 96" fill="none" stroke="{V}" stroke-width="3"/>
<g transform="rotate(-8 150 170)" filter="url(#sd2)">
<path d="M90 90 L210 90 L210 260 L90 260 L90 90Z" fill="#FBF6EC"/>
<path d="M90 90 L210 90 L210 112 L90 112Z" fill="{V}"/>
<circle cx="150" cy="101" r="6" fill="#efe3d3" stroke="#F7EEDD" stroke-width="2"/>
<image href="{R['HEARTV']}" x="122" y="124" width="56" height="40"/>
<text x="150" y="186" text-anchor="middle" font-family="Outfit" font-weight="800" font-size="13" fill="{V}">Hecho con cariño</text>
<text x="150" y="202" text-anchor="middle" font-family="Outfit" font-weight="400" font-size="11" fill="{CA}">para</text>
<path d="M108 226 H192" stroke="{V}" stroke-width="1.2" stroke-dasharray="3 3"/>
<image href="{R['PMV']}" x="118" y="236" width="64" height="11"/>
<rect x="90" y="252" width="120" height="8" fill="url(#rp)"/>
</g>
<defs><pattern id="rp" width="12" height="8" patternUnits="userSpaceOnUse"><rect width="6" height="8" fill="{V}"/><rect x="6" width="6" height="8" fill="#FBF6EC"/></pattern></defs>
</svg>'''
R['STICK_SVG']=f'''<svg viewBox="0 0 300 300" role="img" aria-label="Stickers de cierre">
<defs><path id="cr" d="M0 0 m-52 0 a52 52 0 1 1 104 0 a52 52 0 1 1 -104 0"/><filter id="sd3"><feDropShadow dx="3" dy="8" stdDeviation="6" flood-color="#000" flood-opacity=".35"/></filter></defs>
<g transform="translate(108 112) rotate(-10)" filter="url(#sd3)"><circle r="74" fill="#FBF6EC"/><circle r="66" fill="{V}"/><circle r="60" fill="none" stroke="#F7EEDD" stroke-width="1.4" stroke-dasharray="1.5 5" stroke-linecap="round"/>
<text font-family="Outfit" font-weight="600" font-size="9.5" letter-spacing="2.3" fill="#F7EEDD"><textPath href="#cr">HECHO A MANO · REPOSTERÍA CREATIVA · DESDE 2018 ·</textPath></text>
<image href="{R['HEARTC']}" x="-28" y="-20" width="56" height="40"/></g>
<g transform="translate(206 206) rotate(12)" filter="url(#sd3)"><path d="M0 62 C-52 30 -66 0 -50 -22 C-34 -42 -10 -32 0 -14 C10 -32 34 -42 50 -22 C66 0 52 30 0 62Z" fill="#FBF6EC"/><path d="M0 52 C-44 24 -56 0 -42 -18 C-30 -34 -10 -26 0 -10 C10 -26 30 -34 42 -18 C56 0 44 24 0 52Z" fill="{RO}"/>
<image href="{R['PMV']}" x="-40" y="0" width="80" height="14"/><text y="26" text-anchor="middle" font-family="Outfit" font-weight="600" font-size="7" letter-spacing="1.4" fill="{V}">¡GRACIAS!</text></g>
</svg>'''
R['APRON_SVG']=f'''<svg viewBox="0 0 300 300" role="img" aria-label="Mandil vino con el nombre">
<defs><linearGradient id="ap" x1="0" x2="1"><stop offset="0" stop-color="#5e0715"/><stop offset=".25" stop-color="#7A0A1C"/><stop offset=".7" stop-color="#82101f"/><stop offset="1" stop-color="#5e0715"/></linearGradient>
<filter id="fb"><feTurbulence type="fractalNoise" baseFrequency="1.2" numOctaves="2"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="table" tableValues="0 .16"/></feComponentTransfer><feComposite in2="SourceGraphic" operator="in"/><feBlend in="SourceGraphic" mode="multiply"/></filter>
<filter id="sd4" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="6" dy="12" stdDeviation="9" flood-color="#7a0a1c" flood-opacity=".3"/></filter>
<clipPath id="apc"><path d="M112 40 L188 40 L192 92 C212 98 226 112 230 132 L238 284 L62 284 L70 132 C74 112 88 98 108 92 Z"/></clipPath></defs>
<path d="M114 44 C110 6 190 6 186 44" fill="none" stroke="#FBF6EC" stroke-width="7"/>
<path d="M72 136 C50 140 34 150 22 168 M228 136 C250 140 266 150 278 168" fill="none" stroke="#FBF6EC" stroke-width="6" stroke-linecap="round"/>
<g filter="url(#sd4)"><path d="M112 40 L188 40 L192 92 C212 98 226 112 230 132 L238 284 L62 284 L70 132 C74 112 88 98 108 92 Z" fill="url(#ap)" filter="url(#fb)"/></g>
<g clip-path="url(#apc)">
<path d="M120 60 C118 140 126 220 116 290" stroke="#000" stroke-opacity=".12" stroke-width="10" fill="none"/>
<path d="M190 120 C186 190 194 240 186 290" stroke="#fff" stroke-opacity=".06" stroke-width="12" fill="none"/>
<g opacity=".95">{''.join(f'<image href="{R["HEARTC"]}" x="{x}" y="{y}" width="20" height="14" transform="rotate({r} {x+10} {y+7})"/>' for (x,y,r) in [(70,258,-10),(100,250,10),(130,258,-8),(160,250,12),(190,258,-10),(220,250,8),(85,236,8),(145,236,-10),(205,236,10)])}</g>
</g>
<image href="{R['WMC']}" x="86" y="112" width="128" height="18"/>
<image href="{R['SUBV']}" x="0" y="0" width="0" height="0"/>
<rect x="160" y="150" width="54" height="56" rx="4" fill="{RO}" stroke="#d9a19a" stroke-width="1.5"/>
<path d="M160 150 H214" stroke="#fff" stroke-opacity=".5" stroke-width="2"/>
<image href="{R['HEARTV']}" x="170" y="163" width="34" height="25"/>
<path d="M164 154 H210 V202 H164Z" fill="none" stroke="{V}" stroke-opacity=".5" stroke-width="1" stroke-dasharray="2.5 2.5"/>
</svg>'''
R['STICKERS']=json.dumps(STK,ensure_ascii=False)
R['HLICONS']=json.dumps(HL)
h=open('manual.html').read()
for k in sorted(R,key=len,reverse=True):h=h.replace('{{'+k+'}}',R[k])
left=re.findall(r'\{\{[A-Za-z_0-9]+\}\}',h);print('left',left)
open('manual_out.html','w').write(h)

import base64
F='/tmp/claude-0/s/715290482093/scratchpad/fonts/'
def u(p,mt):return f'data:{mt};base64,'+base64.b64encode(open(p,'rb').read()).decode()
r={'__MQ__':u(F+'mystery-quest/package/files/mystery-quest-latin-400-normal.woff2','font/woff2'),
 '__O4__':u(F+'outfit/package/files/outfit-latin-400-normal.woff2','font/woff2'),
 '__O6__':u(F+'outfit/package/files/outfit-latin-600-normal.woff2','font/woff2'),
 '__O8__':u(F+'outfit/package/files/outfit-latin-800-normal.woff2','font/woff2'),
 '__LOGO__':u('a/logo.png','image/png'),'__HEARTC__':u('a/heart_crema.png','image/png'),'__HEARTV__':u('a/heart_vino.png','image/png'),'__HEARTA__':u('a/heart_arena.png','image/png'),
 '__FOTO1__':u('a/foto1.jpg','image/jpeg'),'__FOTO2__':u('a/foto2.jpg','image/jpeg'),'__TEX__':u('a/textura.jpg','image/jpeg'),'__PMV__':u('a/pm_vino.png','image/png'),'__PMC__':u('a/pm_crema.png','image/png'),'__PMK__':u('a/pm_cacao.png','image/png'),'__WMV__':u('a/wm_vino.png','image/png'),'__WMC__':u('a/wm_crema.png','image/png'),'__WMA__':u('a/wm_arena.png','image/png'),'__NOISE__':u('a/noise.png','image/png'),'__SUBA__':u('a/sub_arena.png','image/png'),'__SUBC__':u('a/sub_crema.png','image/png'),'__F1__':u('a/f_minicakes3.jpg','image/jpeg'),'__F2__':u('a/f_circo.jpg','image/jpeg'),'__F3__':u('a/f_cupcakes.jpg','image/jpeg'),'__F4__':u('a/f_xmas.jpg','image/jpeg'),'__CRK__':u('a/crookie.jpg','image/jpeg'),'__QR__':u('a/qr.svg','image/svg+xml')}
h=open('tpl4.html').read()
for k,v in r.items():h=h.replace(k,v)
open('branding4.html','w').write(h)

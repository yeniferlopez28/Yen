import base64,sys
sys.path.insert(0,'.')
import pat
F='/tmp/claude-0/s/715290482093/scratchpad/fonts/';A='../a/'
def u(p,mt):return f'data:{mt};base64,'+base64.b64encode(open(p,'rb').read()).decode()
def s(svg):return 'data:image/svg+xml;base64,'+base64.b64encode(svg.encode()).decode()
R={'__O4__':u(F+'outfit/package/files/outfit-latin-400-normal.woff2','font/woff2'),'__O6__':u(F+'outfit/package/files/outfit-latin-600-normal.woff2','font/woff2'),'__O8__':u(F+'outfit/package/files/outfit-latin-800-normal.woff2','font/woff2'),
'__GV__':u(F+'gv/package/files/great-vibes-latin-400-normal.woff2','font/woff2'),'__NOISE__':u(A+'noise.png','image/png'),'__NAV__':s(pat.day_tile()),'__KRAFT__':s(pat.kraft_day()),
'__WMV__':u(A+'wm_vino.png','image/png'),'__PMV__':u(A+'pm_vino.png','image/png'),'__PMC__':u(A+'pm_crema.png','image/png'),'__PMA__':u(A+'pm_arena.png','image/png'),'__LOGO__':u(A+'logo.png','image/png'),'__HEARTV__':u(A+'heart_vino.png','image/png'),'__HEARTA__':u(A+'heart_arena.png','image/png')}
h=open('tpl_dia.html').read()
for k,v in R.items():h=h.replace(k,v)
open('empaques_dia.html','w').write(h)

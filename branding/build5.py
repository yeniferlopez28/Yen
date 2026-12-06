import base64,sys,runpy
sys.path.insert(0,'nav');sys.path.insert(0,'pk')
import pat,fills
F='/tmp/claude-0/s/715290482093/scratchpad/fonts/'
def u(p,mt):return f'data:{mt};base64,'+base64.b64encode(open(p,'rb').read()).decode()
def s(svg):return 'data:image/svg+xml;base64,'+base64.b64encode(svg.encode()).decode()
t=open('tpl4.html').read().split('\n')
# lines are 1-indexed: studio tile 227..235 ; trio 330..340
def block(start):
    i=start-1;j=i
    while t[j].strip()!='</section>':j+=1
    return i,j
a0,a1=block(227);b0,b1=block(330)
assert t[a0].startswith('<section class="t studio">') and t[b0].startswith('<section class="t full trio"')
H=open('pk/html.html').read().split('@@SPLIT@@')
t=t[:a0]+[H[0]]+t[a1+1:b0]+[H[1]]+t[b1+1:]
h='\n'.join(t)
old_sec=h[h.index('<section class="t full pat" id="pat"'):]
old_sec=old_sec[:old_sec.index('</section>')+10]
h=h.replace(old_sec,'<section class="t full pat pkw" id="pat" aria-label="Papel de envoltura vino con pastelito-corazón, Postresuki, Hecho a mano y Desde 2018" style="background:url(__WRAP__) 0 0/var(--wz) auto repeat,#6E0412">\n <span class="lbl" style="z-index:2;background:var(--vino);padding:6px 10px;margin:-6px -10px;opacity:1;color:var(--crema)">Papel de envoltura</span>\n</section>')
h=h.replace("pat.insertAdjacentHTML('afterbegin',items.join(''));","if(!pat.classList.contains('pkw'))pat.insertAdjacentHTML('afterbegin',items.join(''));")
h=h.replace('</style>','.pkw{--wz:42%}@media(max-width:600px){.pkw{--wz:72%}}</style>',1)
h=h.replace('</style>',open('pk/css.css').read()+'</style>',1)
h=h.replace('</body>','<script>\n'+open('pk/js.js').read()+'\n</script>\n</body>')
h=h.replace('<title>El Postresuki · Branding</title>','<title>El Postresuki · Manual de marca</title>')
h=h.replace('<section class="t full crema versw"',open('pk/ex.html').read()+'\n<section class="t full crema versw"',1)
h=h.replace('</style>',open('pk/ex.css').read()+'</style>',1)
h=h.replace('</body>','<script>\n'+open('pk/ex.js').read()+'\n</script>\n</body>',1)
h=h.replace('<section class="t full ex-stw"','<section class="t full" style="background:#A9786A" aria-label="Pantallas y tarjetas con stickers de pastelito" data-m="tar">\n <span class="lbl" style="color:var(--crema);z-index:2">Tarjetas y pantallas</span>\n'+open('cards/wide.svg').read().replace('<svg ','<svg class="pc-d" ',1)+open('cards/post.svg').read().replace('<svg ','<svg class="pc-m" style="position:absolute;inset:0;width:100%;height:100%" ',1).replace(' width="1200" height="1500"','',1).replace('pc-sd','pcm-sd').replace('id="c2"','id="pcm-c2"').replace('url(#c2)','url(#pcm-c2)')+'\n</section>\n<section class="t full ex-stw"',1)
open('tpl5.html','w').write(h)
R={'__WRAP__':u('a/envoltura_tile.jpg','image/jpeg'),'__GV__':u(F+'gv/package/files/great-vibes-latin-400-normal.woff2','font/woff2'),'__KRAFTD__':s(pat.kraft_day()),'__DAYT__':s(pat.day_tile()),
 '__PMA__':u('a/pm_arena.png','image/png'),
 '__FCAKE__':s(fills.cake()),'__FCUP__':s(fills.cupcakes()),'__FCK1__':s(fills.cookies(12,8.6)),'__FCK2__':s(fills.cookies(20,12)),'__FMINI__':s(fills.minicake()),'__FPAN__':s(fills.conchas(15.4,14.3,2,2))}
h2=open('build4.py').read().replace("open('tpl4.html')","open('tpl5.html')").replace("open('branding4.html','w')","open('branding5.html','w')")
src=open('tpl5.html').read()
for k,v in R.items():src=src.replace(k,v)
open('tpl5.html','w').write(src)
exec(h2)

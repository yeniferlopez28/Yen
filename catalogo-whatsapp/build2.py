import base64,json,os,sys
img={f[:-4]:('data:image/png;base64,' if f.endswith('.png') else 'data:image/jpeg;base64,')+base64.b64encode(open('img/'+f,'rb').read()).decode() for f in os.listdir('img')}
cat=json.load(open('catalogo_despues.json'))
P=cat['productos'];C=cat['colecciones']
used={f for p in P for f in p['photos']}|{'portada','avatar','mapa','portada_catalogo'}
img={k:v for k,v in img.items() if k in used}
html=open('tpl2.html').read().replace('__IMG__',json.dumps(img)).replace('__P__',json.dumps(P,ensure_ascii=False)).replace('__C__',json.dumps(C,ensure_ascii=False)).replace('__G__',json.dumps(cat['grid']))
open('despues.html','w').write(html)

import base64,json,os
def build(js,out,title,note,foot,maxshow,cover='portada',avatar='avatar',cathead='<img class="catcover" data-img="portada_catalogo" alt="">'):
    img={f[:-4]:('data:image/png;base64,' if f.endswith('.png') else 'data:image/jpeg;base64,')+base64.b64encode(open('img/'+f,'rb').read()).decode() for f in os.listdir('img')}
    cat=json.load(open(js));P=cat['productos'];C=cat['colecciones']
    used={f for p in P for f in p['photos']}|{cover,avatar,'mapa','portada_catalogo'}
    img={k:v for k,v in img.items() if k in used}
    h=open('tpl2.html').read()
    for a,b in [('__IMG__',json.dumps(img)),('__P__',json.dumps(P,ensure_ascii=False)),('__C__',json.dumps(C,ensure_ascii=False)),('__G__',json.dumps(cat['grid'])),('__TITLE__',title),('__NOTE__',note),('__FOOTNAME__',foot),('__MAX__',str(maxshow)),('__CATHEADER__',cathead),('__COVER__',cover),('__AVATAR__',avatar)]:
        h=h.replace(a,b)
    open(out,'w').write(h)
build('catalogo_despues.json','despues.html','El Postresuki · Catálogo de WhatsApp (propuesta nueva)','Réplica navegable del catálogo de WhatsApp Business de <b>El Postresuki</b>: <b>propuesta nueva (después)</b>. Toca un producto para ver su galería de fotos.','El Postresuki',4,cover='portada2',avatar='avatar_logo',cathead='<div class="cathead" id="cathead"><span>Postres personalizados 🍰🧁🤍<br>Cotizaciones realizadas con un tiempo aproximado de 1 a 5 días</span></div>')
build('catalogo_antes.json','antes.html','El Postresuki · Catálogo de WhatsApp (así se ve hoy)','Réplica navegable del perfil y catálogo de WhatsApp Business de <b>El Postresuki</b>, tal como se ve hoy (hecha a partir de capturas). Toca un producto para ver su galería de fotos.','',99)

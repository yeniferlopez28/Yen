# Genera los elementos del collage (papel rasgado, telas, periódico, recortes tipo sticker)
import numpy as np,sys
from PIL import Image,ImageDraw,ImageFilter,ImageFont,ImageChops
S=sys.argv[1]
def ruido(w,h,esc,seed,oct=4):
    r=np.random.default_rng(seed);o=np.zeros((h,w));a=1;t=0
    for k in range(oct):
        s=max(1,int(esc/2**k));g=r.random((h//s+3,w//s+3)).astype(np.float32)
        o+=a*np.asarray(Image.fromarray(g).resize((w+2*s,h+2*s),Image.BICUBIC))[s:s+h,s:s+w];t+=a;a*=.55
    return o/t
def papel(w,h,col,seed,f=1):
    n=ruido(w,h,26,seed);g=np.random.default_rng(seed).normal(0,1,(h,w))
    gx=np.gradient(ruido(w,h,9,seed+5,3),axis=1)
    L=1+f*((n-.5)*.10+g*.012+gx*.55)
    return np.clip(np.array(col)[None,None]*L[...,None],0,255)
def papel1(w,h,seed):
    return 1+(papel(w,h,(100,100,100),seed,1.4)/100-1)
def rasgado(w,h,arr,seed,am=16,rim=9,lados='tblr'):
    """arr h*w*3; bordes rasgados con fibra blanca"""
    y,x=np.mgrid[0:h,0:w];D=np.full((h,w),1e9)
    r=lambda k:(ruido(max(w,h),1,60,seed+k,5)[0]-.5)*am*2.4+(ruido(max(w,h),1,7,seed+k+9,2)[0]-.5)*am*.7
    if 't' in lados:D=np.minimum(D,y-(am+4+r(1)[x]))
    if 'b' in lados:D=np.minimum(D,(h-1-y)-(am+4+r(2)[x]))
    if 'l' in lados:D=np.minimum(D,x-(am+4+r(3)[y]))
    if 'r' in lados:D=np.minimum(D,(w-1-x)-(am+4+r(4)[y]))
    a=np.clip(D+.5,0,1);rr=rim*(.35+1.5*ruido(w,h,22,seed+7,3));k=np.clip((D-rr)/1.6,0,1)[...,None]
    fib=papel(w,h,(250,248,242),seed+3,1.8);im=arr*k+fib*(1-k)
    return Image.fromarray(np.dstack([np.clip(im,0,255),a*255]).astype(np.uint8),'RGBA')
def sombra(im,d=16,op=.32,off=(4,12)):
    p=d*2;c=Image.new('RGBA',(im.width+2*p,im.height+2*p));al=Image.new('L',c.size);al.paste(im.getchannel('A'),(p+off[0],p+off[1]))
    al=al.filter(ImageFilter.GaussianBlur(d*.6)).point(lambda v:int(v*op));c.paste((35,40,20,255),(0,0,*c.size));c.putalpha(al)
    c.alpha_composite(im,(p,p));return c
W,H=1080,1350
K=(74,31,43);C=(255,240,236);P=(255,196,218);F=(226,58,116);Y=(255,222,110);Z=(190,221,243)
def tejido(base,seed):
    y,x=np.mgrid[0:H,0:W];t=1+.028*np.sin(x*2*np.pi/5)+.028*np.sin(y*2*np.pi/5)+(ruido(W,H,5,seed,2)-.5)*.10
    return np.clip(base*t[...,None],0,255)
def guardar(a,n):Image.fromarray(a.astype(np.uint8)).save(f'el/{n}.jpg',quality=92)
# telas
def puntos(bg,pt,paso,r,seed,ext):
    m=Image.new('L',(W*2,H*2));d=ImageDraw.Draw(m)
    for j in range(-1,H//(paso//2)+2):
        for i in range(-1,W//paso+2):
            X=(i*paso+(paso//2 if j%2 else 0))*2;Y=j*(paso//2)*2;d.ellipse([X-r*2,Y-r*2,X+r*2,Y+r*2],fill=255)
    m=np.asarray(m.resize((W,H),Image.LANCZOS))/255.
    m=np.clip((m-.5+(ruido(W,H,6,seed+2,2)-.5)*ext)*3+.5,0,1)[...,None]
    return np.array(bg)*(1-m)+np.array(pt)*m
guardar(tejido(puntos((255,214,226),F,120,12,1,.7),1),'tela-puntos')
guardar(np.clip(papel1(W,H,3)*puntos((255,240,190),(255,205,120),136,11,4,.1),0,255),'puntos-crema')
def rayas(a,b,an,seed):
    x=np.arange(W)[None]+(ruido(W,H,40,seed,3)-.5)*6;m=np.clip((np.abs((x%(2*an))-an)-an/2)*.5+.5,0,1)[...,None]
    return np.clip((np.array(a)*(1-m)+np.array(b)*m)*papel1(W,H,seed),0,255)
guardar(rayas(C,(255,190,214),108,6),'rayas-rosa');guardar(rayas((246,250,253),Z,108,8),'rayas-cielo')
y,x=np.mgrid[0:H,0:W];c=(((x//60)%2)*.5+((y//60)%2)*.5)[...,None]
guardar(tejido(np.array(C)*(1-c*.85)+np.array(P)*(c*.85),9),'cuadros-rosa')
def pap(n,w,h,col,seed,**k):sombra(rasgado(w,h,papel(w,h,col,seed),seed,**k)).save(f'el/{n}.png')
pap('nota',620,230,(253,251,247),21);pap('nota2',860,420,(253,251,247),22);pap('fram',560,500,F,25);pap('amar',560,500,Y,26);pap('cielo',560,500,Z,23)
pap('mitad',1240,780,F,27,am=26,rim=20,lados='t');pap('esq1',520,380,F,28,am=24,rim=18,lados='br');pap('esq2',760,440,Y,29,am=26,rim=18,lados='tl')
f=Image.open('../hm/img/sonrisa.jpg').convert('RGB').crop((150,40,850,860)).resize((640,750),Image.LANCZOS)
sombra(rasgado(640,750,np.asarray(f).astype(float),41,am=14,rim=12)).save('el/foto-sonrisa.png')
# periódico
tx=("toda marca tiene una historia que contar y casi nadie la cuenta igual. el cliente compara precios, lee reseñas, pregunta a una amiga y vuelve. "
"la confianza se gana despacio y se pierde en un comentario. quien pone el tema guía la plática. una caja cerrada no dice nada por fuera. ")*14
def peri(n,w,h,seed,tit):
    im=Image.new('RGB',(w,h),(226,223,212));d=ImageDraw.Draw(im);f=ImageFont.truetype(S+'/old0.ttf',25);F=ImageFont.truetype(S+'/old1.ttf',78)
    d.text((26,20),tit,font=F,fill=(45,43,38));pal=tx.split();k=seed*7%60;cw=(w-70)//2
    for cx in (28,28+cw+18):
        yy=124
        while yy<h-10:
            l=''
            while d.textlength(l+pal[k%len(pal)],font=f)<cw-6:l+=pal[k%len(pal)]+' ';k+=1
            d.text((cx,yy),l,font=f,fill=(62,60,54));yy+=30
    a=np.asarray(im.filter(ImageFilter.GaussianBlur(.5))).astype(float)*papel1(w,h,seed)
    sombra(rasgado(w,h,a,seed,am=22,rim=8)).save(f'el/{n}.png')
peri('peri1',560,460,31,'¿mentir vende?');peri('peri2',480,420,32,'la verdad');peri('peri3',640,380,33,'secretos y cajas')
# recortes
def sticker(im,n,borde=11):
    im=im.crop(im.getbbox());p=borde+4;c=Image.new('RGBA',(im.width+2*p,im.height+2*p));c.paste(im,(p,p))
    a=c.getchannel('A').point(lambda v:255 if v>110 else 0)
    m=a.filter(ImageFilter.GaussianBlur(borde*.55)).point(lambda v:0 if v<18 else min(255,(v-18)*14))
    w=Image.new('RGBA',c.size,(253,251,246,255));w.putalpha(m);w.alpha_composite(c);sombra(w,12,.3).save(f'el/{n}.png');print(n,w.size)
if len(sys.argv)>2:
    from rembg import remove,new_session
    ss=new_session('isnet-general-use')
    for f,n in (('ganadora','lupita'),('miguel-lentes','miguel'),('sonrisa','sonrisa')):
        remove(Image.open(f'../hm/img/{f}.jpg').convert('RGB'),session=ss).save(f'{S}/r-{n}.png')
    pass
    g=Image.open(f'{S}/r-lupita.png');A=np.asarray(g).astype(float).copy();h,w=A.shape[:2]
    u=w/1080;br=[(690,410),(750,356),(800,298),(850,224),(882,188),(899,152),(912,118),(932,95),(962,62),(986,32),(1012,-5),(1085,-5),(1085,55),(1060,92),(1020,140),(985,172),(950,212),(935,242),(915,290),(895,335),(858,394),(840,440),(817,488),(785,526),(757,557),(737,583),(727,603),(716,632),(712,655),(712,690),(560,690),(600,560),(655,470)]
    Mk=Image.new('L',(w,h));ImageDraw.Draw(Mk).polygon([(x*u,y*u) for x,y in br],fill=255);A[...,3]=np.maximum(np.clip((A[...,3]-50)*1.7,0,255),np.asarray(Mk.filter(ImageFilter.GaussianBlur(1.2))))
    A[...,:3]=np.asarray(Image.open('../hm/img/ganadora.jpg').convert('RGB'));g=Image.fromarray(A.astype(np.uint8),'RGBA')
    k=1080/w;g=g.resize((1080,int(h*k)),Image.LANCZOS);al=g.getchannel('A').point(lambda v:255 if v>120 else 0)
    big=Image.new('L',(1120,g.height+40));big.paste(al,(20,20));big.paste(al.crop((0,0,1080,1)).resize((1080,20)),(20,0));m=big.filter(ImageFilter.GaussianBlur(7)).point(lambda v:0 if v<14 else min(255,(v-14)*14)).crop((20,20,1100,20+g.height))
    q=Image.new('RGBA',g.size,(253,251,246,255));q.putalpha(m);q.alpha_composite(g);q.save('el/lupita.png')
    b=Image.open('../hm/img/ganadora.jpg').convert('RGB');c=b.crop((482,980,1001,1306)).convert('RGBA');sticker(c,'caja',10)
    v=Image.open('../cut/vestido.png').convert('RGBA');v=v.crop((0,0,int(v.width*.893),int(v.height*.74)));sticker(v,'vestido',14)

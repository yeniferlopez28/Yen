import math,base64,sys
A='../a/'
def u(p):return 'data:image/png;base64,'+base64.b64encode(open(A+p,'rb').read()).decode()
V='#7A0A1C';V2='#5E0715';C='#FBF6EC';R='#F2C9C4';R2='#EBB7B0';AR='#E8C9A0';K='#3B1A14'
def heartpts(cx,cy,s,n=240):
    pts=[]
    for i in range(n):
        t=2*math.pi*i/n
        x=16*math.sin(t)**3;y=13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)
        pts.append((cx+x*s,cy-y*s))
    return pts
def poly(p):return 'M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in p)+'Z'
def scallop_heart(cx,cy,s,fill_out,fill_in,bump):
    p=heartpts(cx,cy,s,600);L=[0]
    for i in range(1,len(p)):L.append(L[-1]+math.dist(p[i],p[i-1]))
    tot=L[-1]+math.dist(p[0],p[-1]);n=int(tot/(bump*1.55));o=''
    j=0
    for k in range(n):
        d=k*tot/n
        while j<len(L)-1 and L[j+1]<d:j+=1
        x,y=p[j];o+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{bump}" fill="{fill_out}"/>'
    o+=f'<path d="{poly(p)}" fill="{fill_out}"/>'
    o+=f'<path d="{poly(heartpts(cx,cy-s*.3,s*.86))}" fill="{fill_in}"/>'
    return o
def scallop(cx,cy,r,fill,n=11,a=.07,stroke=None):
    pts=[(cx+r*(1+a*math.cos(n*t))*math.cos(t),cy+r*(1+a*math.cos(n*t))*math.sin(t)) for t in [2*math.pi*i/300 for i in range(300)]]
    st=f' stroke="{stroke}" stroke-width="3"' if stroke else ''
    return f'<path d="{poly(pts)}" fill="{fill}"{st}/>'
def sticker_heartcake(x,y,s):
    g=f'<g transform="translate({x} {y}) scale({s})">'
    g+=scallop_heart(0,0,2.95,'#fff','#fff',10)
    g+=scallop_heart(0,0,2.75,V,V,7.2)
    g+=scallop_heart(0,0,2.75,C,R2,5.6)
    g+=f'<path d="{poly(heartpts(0,-6,1.95))}" fill="{R}" stroke="{V}" stroke-width="2"/>'
    for (px,py) in [(-14,-14),(14,-14),(0,10)]:
        g+=f'<circle cx="{px}" cy="{py}" r="5" fill="{V}"/><circle cx="{px-1.6}" cy="{py-1.8}" r="1.5" fill="#fff" opacity=".75"/>'
    for (px,py) in [(-24,-6),(24,-6),(-8,0),(8,0),(-16,8),(16,8),(0,-18),(-26,-20),(26,-20)]:
        g+=f'<circle cx="{px}" cy="{py}" r="2.6" fill="{C}" stroke="{V}" stroke-width="1.2"/>'
    return g+'</g>'
def sticker_slice(x,y,s,rot=-8):
    g=f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
    out='M-62 -6 L52 -46 L62 -18 L62 40 L-62 40Z'
    g+=f'<path d="{out}" fill="#fff" stroke="#fff" stroke-width="20" stroke-linejoin="round" filter="url(#pc-sd)"/>'
    g+=f'<path d="M-62 -6 L52 -46 L62 -18 L-62 -6Z" fill="{C}" stroke="{V}" stroke-width="3" stroke-linejoin="round"/>'
    g+=f'<path d="M-62 -6 L62 -18 L62 40 L-62 40Z" fill="{AR}" stroke="{V}" stroke-width="3" stroke-linejoin="round"/>'
    g+=f'<rect x="-62" y="8" width="124" height="14" fill="{V}" opacity=".85"/>'
    for i in range(4):g+=f'<path transform="translate({-40+i*26} 15) scale(.35)" d="M0 9 C-12 0 -12 -10 -6 -11 C-3 -11.5 0 -9 0 -6 C0 -9 3 -11.5 6 -11 C12 -10 12 0 0 9Z" fill="{R}"/>'
    g+=f'<path d="M-62 40 q7 -9 14 0 t14 0 t14 0 t14 0 t14 0 t14 0 t14 0 t14 0 t14 0" fill="{R}" stroke="{V}" stroke-width="2.5"/>'
    for i in range(4):g+=f'<circle cx="{30+i*7}" cy="{-36+i*7}" r="7" fill="{R2}" stroke="{V}" stroke-width="2.5"/>'
    g+=f'<path d="M14 -40 q2 -26 16 -34" stroke="{V}" stroke-width="3" fill="none"/><circle cx="14" cy="-34" r="9" fill="{V}"/><circle cx="11" cy="-37" r="2.5" fill="#fff" opacity=".7"/>'
    return g+'</g>'
def text_block(x,y,w,lines,color,size=15,lh=1.5,anchor='middle'):
    o=f'<text font-family="Outfit" font-size="{size}" fill="{color}" text-anchor="{anchor}">'
    for i,l in enumerate(lines):o+=f'<tspan x="{x}" y="{y+i*size*lh:.1f}">{l}</tspan>'
    return o+'</text>'
def card1(x,y,w,h):
    cx=x+w/2
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="44" fill="{V}" filter="url(#pc-sd)"/>'
    o+=f'<g transform="translate({x+w-80} {y+92}) rotate(-8)">{scallop(0,0,44,R)}<image href="{u("heart_vino.png")}" x="-30" y="-22" width="60" height="43"/></g>'
    ww=w*.74;o+=f'<image href="{u("wm_crema.png")}" x="{cx-ww/2}" y="{y+h*.29}" width="{ww}" height="{ww*191/1400:.1f}"/>'
    sw=w*.5;o+=f'<image href="{u("sub_crema.png")}" x="{cx-sw/2}" y="{y+h*.29+ww*191/1400+18:.1f}" width="{sw}" height="{sw*145/1400:.1f}" opacity=".85"/>'
    o+=text_block(cx,y+h*.5,w,['Pasteles personalizados que se sienten tan bonitos','como los momentos para los que son. De cumpleaños','a celebraciones especiales, cada pastel se hace','con cariño, detalle y un toque dulce.'],C,15)
    for i in (-1,0,1):o+=sticker_heartcake(cx+i*w*.24,y+h*.78,.95)
    return o
def card2(x,y,w,h,cid):
    cx=x+w/2
    o=f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="44"/></clipPath>'
    o+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="44" fill="{C}" filter="url(#pc-sd)"/>'
    o+=f'<g clip-path="url(#{cid})">'+''.join(f'<rect x="{x+i*40}" y="{y}" width="20" height="{h}" fill="{R}"/>' for i in range(int(w/40)+1))+'</g>'
    o+=scallop_heart(cx,y+h*.40,10.6,V,R,14)
    ww=w*.5;o+=f'<image href="{u("wm_vino.png")}" x="{cx-ww/2}" y="{y+h*.345}" width="{ww}" height="{ww*191/1400:.1f}"/>'
    o+=f'<image href="{u("heart_vino.png")}" x="{cx-22}" y="{y+h*.345+ww*191/1400+14:.1f}" width="52" height="38"/>'
    o+=f'<rect x="{cx-180}" y="{y+h*.665-24}" width="360" height="62" rx="12" fill="{C}" opacity=".88"/>'
    o+=text_block(cx,y+h*.665,w,['El Postresuki hace pasteles personalizados para que','tus momentos especiales sean aún más especiales.'],K,14.5)
    o+=f'<rect x="{cx-92}" y="{y+h*.76}" width="184" height="54" rx="16" fill="{V}"/><text x="{cx}" y="{y+h*.76+34}" text-anchor="middle" font-family="Outfit" font-weight="800" font-size="19" fill="{C}">Haz tu pedido</text>'
    return o
def card3(x,y,w,h):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="44" fill="#F3D9C3" filter="url(#pc-sd)"/>'
    o+=f'<g transform="translate({x+70} {y+92}) rotate(8)">{scallop(0,0,44,V)}<image href="{u("heart_crema.png")}" x="-30" y="-22" width="60" height="43"/></g>'
    ww=w*.74;o+=f'<image href="{u("wm_vino.png")}" x="{x+50}" y="{y+h*.33}" width="{ww}" height="{ww*191/1400:.1f}"/>'
    o+=text_block(x+50,y+h*.47,w,['Repostería creativa desde 2018.','Pasteles, mini cakes, cupcakes,','galletas y crookies por pedido.','','Pide con 1 a 5 días de anticipación','por WhatsApp: 33 2384 5782'],K,15,anchor='start')
    return o
def big_badge(cx,cy,r,rot=-10):
    return f'<g transform="translate({cx} {cy}) rotate({rot})">{scallop(0,0,r,"#F3D9C3",stroke=V)}<image href="{u("logo.png")}" x="{-r*.72}" y="{-r*.72}" width="{r*1.44}" height="{r*1.44}"/></g>'
DEFS='<defs><filter id="pc-sd" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="#3b1a14" flood-opacity=".25"/></filter></defs>'
def post():  # 1200x1500, like the reference
    o=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1500" width="1200" height="1500">{DEFS}<rect width="1200" height="1500" fill="#A9786A"/>'
    o+=card3(1102,398,480,795)+card1(92,395,480,802)+card2(600,393,474,797,'c2')
    o+=sticker_slice(200,378,1.15)+big_badge(965,1182,80)
    return o+'</svg>'
def wide(): # 1200x600 for the manual tile: three cards fully visible
    o=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 800" style="position:absolute;inset:0;width:100%;height:100%">{DEFS}<rect width="1600" height="800" fill="#A9786A"/>'
    o+=f'<g transform="translate(60 50) scale(.84)">'+card1(92,40,480,802)+card2(620,40,474,797,'c2w')+card3(1145,40,480,795)+sticker_slice(190,40,1.0)+big_badge(1050,770,74)+''.join(sticker_heartcake(1145+90+i*120,40+690,.75) for i in range(3))+'</g>'
    return o+'</svg>'
if __name__=='__main__':
    open('post.svg','w').write(post());open('wide.svg','w').write(wide())

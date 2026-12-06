# SVG "contents" seen through the windows (units = cm of the box top)
import math,random
V='#7A0A1C';C='#F7EEDD';R='#EBB7B0';R2='#F2C9C4';A='#E8C9A0';K='#3B1A14';O='#C9A063'
def wrap(W,D,body,bg='#e9dcc4'):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {D}" width="{W*40}" height="{D*40}"><defs><radialGradient id="in" cx=".5" cy=".5" r=".7"><stop offset=".55" stop-color="{bg}"/><stop offset="1" stop-color="#bfa47c"/></radialGradient><radialGradient id="fr" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#fff" stop-opacity=".35"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient><filter id="s" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx=".15" dy=".25" stdDeviation=".25" flood-color="#3b1a14" flood-opacity=".35"/></filter></defs><rect width="{W}" height="{D}" fill="url(#in)"/>{body}</svg>'
def rosette(x,y,r,c,c2):
    s=f'<g filter="url(#s)"><circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
    for i in range(6):
        a=i*math.pi/3
        s+=f'<path d="M{x} {y} q{r*.9*math.cos(a+.6):.2f} {r*.9*math.sin(a+.6):.2f} {r*.95*math.cos(a):.2f} {r*.95*math.sin(a):.2f}" stroke="{c2}" stroke-width="{r*.16:.2f}" fill="none" stroke-linecap="round"/>'
    return s+f'<circle cx="{x}" cy="{y}" r="{r*.18:.2f}" fill="{c2}"/></g>'
def heart(x,y,s,c):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0 .9 C-1.2 0 -1.2 -1 -.6 -1.1 C-.3 -1.15 0 -.9 0 -.6 C0 -.9 .3 -1.15 .6 -1.1 C1.2 -1 1.2 0 0 .9Z" fill="{c}"/>'
def cake(W=25,D=25,r=10.6,top=R2,piping=C,mid=V):
    cx,cy=W/2,D/2
    b=f'<circle cx="{cx}" cy="{cy}" r="{r+1.3}" fill="{O}" filter="url(#s)"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="{top}" filter="url(#s)"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#fr)"/>'
    n=int(2*math.pi*(r-.9)/1.55)
    for i in range(n):
        a=2*math.pi*i/n;b+=rosette(cx+(r-.9)*math.cos(a),cy+(r-.9)*math.sin(a),.82,piping,'#fff')
    random.seed(3)
    for i in range(70):
        a=random.random()*6.283;d=random.random()*(r-3.2)
        if d<3.6: continue
        b+=f'<rect x="{cx+d*math.cos(a):.2f}" y="{cy+d*math.sin(a):.2f}" width=".55" height=".16" rx=".08" fill="{random.choice([V,C,O])}" transform="rotate({random.randint(0,180)} {cx+d*math.cos(a):.2f} {cy+d*math.sin(a):.2f})"/>'
    b+=heart(cx,cy,3.1,mid)+f'<path d="M{cx-1.4} {cy-1.6} q.6 -.7 1.2 -.4" stroke="#fff" stroke-opacity=".45" stroke-width=".35" fill="none" stroke-linecap="round"/>'
    return wrap(W,D,b)
def cupcakes(W=19.5,D=19.5,pts=None,cols=None):
    pts=pts or [(W/4,D/4),(3*W/4,D/4),(W/4,3*D/4),(3*W/4,3*D/4)]
    cols=cols or [(R2,V),(C,R),(V,R2),(A,V)]
    b=''
    for i,(x,y) in enumerate(pts):
        c,c2=cols[i%len(cols)]
        b+=f'<circle cx="{x}" cy="{y}" r="3.6" fill="#a87a4e" filter="url(#s)"/>'
        for j,rr in enumerate([3.1,2.4,1.7,1.0]):
            b+=f'<circle cx="{x+.15*j}" cy="{y-.12*j}" r="{rr}" fill="{c}" stroke="#00000018" stroke-width=".12" filter="url(#s)"/>'
        b+=f'<circle cx="{x+.4}" cy="{y-.5}" r=".55" fill="{c2}"/><circle cx="{x-.7}" cy="{y-.9}" r=".9" fill="#fff" opacity=".25"/>'
    return wrap(W,D,b,'#d9c6a6')
def cookies(W,D,n=None):
    random.seed(7);b='';cols=[(R2,V),(C,V),(V,C),(A,V)]
    xs=[2.6+i*4.4 for i in range(int((W-1.5)/4.4))];ys=[2.6+j*4.4 for j in range(int((D-1.5)/4.4))]
    k=0
    for y in ys:
        for x in xs:
            c,c2=cols[k%4];k+=1;x2=x+(W-xs[-1]-2.6)/2;y2=y+(D-ys[-1]-2.6)/2
            if k%3==0:
                b+=f'<g filter="url(#s)">'+heart(x2,y2,2.2,'#d4ab78')+heart(x2,y2-.05,1.85,c)+'</g>'+heart(x2+.1,y2-.2,.5,c2)
            else:
                b+=f'<circle cx="{x2}" cy="{y2}" r="2" fill="#d4ab78" filter="url(#s)"/><circle cx="{x2}" cy="{y2}" r="1.65" fill="{c}"/><circle cx="{x2}" cy="{y2}" r="1.65" fill="none" stroke="{c2}" stroke-width=".18" stroke-dasharray=".25 .35"/>'+heart(x2,y2,.55,c2)
    return wrap(W,D,b,'#efe2c8')
def conchas(W,D,cols=3,rows=2):
    b='';dx=W/cols;dy=D/rows;tops=[R2,C,'#7b4a33',A,R2,C]
    for j in range(rows):
        for i in range(cols):
            x=dx*(i+.5);y=dy*(j+.5);r=min(dx,dy)*.42;t=tops[(i+j*cols)%6]
            b+=f'<g filter="url(#s)"><circle cx="{x}" cy="{y}" r="{r}" fill="#c98b4e"/><circle cx="{x}" cy="{y}" r="{r*.86}" fill="{t}"/></g>'
            for a in range(-3,4):
                b+=f'<path d="M{x} {y} m{a*r*.24} {-r*.8} q{-a*r*.05} {r*.8} 0 {r*1.6}" stroke="#00000025" stroke-width=".18" fill="none"/>'
            b+=f'<path d="M{x-r*.8} {y} h{r*1.6}" stroke="#00000020" stroke-width=".18"/><circle cx="{x-r*.3}" cy="{y-r*.35}" r="{r*.3}" fill="#fff" opacity=".22"/>'
    return wrap(W,D,b,'#e6d3b3')
def minicake(W=16,D=16):
    return cake(W,D,r=6.4,top=V,piping=R2,mid=C)

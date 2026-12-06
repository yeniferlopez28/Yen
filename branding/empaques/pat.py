V='#7A0A1C';V2='#5E0715';CR='#FBF6EC';RO='#E9AFA8';AR='#E8C9A0';GO='#C9A063';PI='#4E6B45';CA='#3B1A14';GB='#C98B55'
def g(x,y,r,s,b): return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{b}</g>'
HEART=(f'<path d="M0 18 C-17 8 -19 -3 -12 -8.5 C-6 -12.5 -1 -9 0 -5 C1 -9 6 -12.5 12 -8.5 C19 -3 17 8 0 18Z" fill="{V2}"/>'
       f'<path d="M0 13 C-17 3 -19 -8 -12 -13.5 C-6 -17.5 -1 -14 0 -10 C1 -14 6 -17.5 12 -13.5 C19 -8 17 3 0 13Z" fill="{RO}"/>'
       f'<path d="M-16.5 2 q3.5 3.4 7 0 t7 0 t7 0 t7 0" fill="none" stroke="{V}" stroke-width="2.2" stroke-linecap="round"/>')
CANE=(f'<path d="M5 17 V-5 a7 7 0 0 0 -14 0" fill="none" stroke="{V2}" stroke-width="7.4" stroke-linecap="round"/>'
      f'<path d="M5 17 V-5 a7 7 0 0 0 -14 0" fill="none" stroke="{CR}" stroke-width="5" stroke-linecap="round"/>'
      f'<path d="M5 17 V-5 a7 7 0 0 0 -14 0" fill="none" stroke="{V}" stroke-width="5" stroke-dasharray="3.2 3.2"/>')
def ORN(c): return (f'<path d="M-2 -14 a2 2.6 0 1 1 4 0" fill="none" stroke="{GO}" stroke-width="1.3"/><rect x="-3.6" y="-13.5" width="7.2" height="4.2" rx="1" fill="{GO}"/>'
       f'<circle r="10.5" fill="{c}"/><path d="M-10 -1.5 q10 4.5 20 0" stroke="{CR}" stroke-width="1.5" fill="none"/><path d="M-9.6 3 q9.6 4 19.2 0" stroke="{GO}" stroke-width="1" fill="none" stroke-dasharray="1 2" stroke-linecap="round"/>'
       f'<path d="M-6.5 -6 a7.5 7.5 0 0 1 5 -2.8" stroke="#fff" stroke-opacity=".75" stroke-width="2" fill="none" stroke-linecap="round"/>')
GING=(f'<g stroke="{GB}" stroke-linecap="round"><line x1="-9" y1="-2" x2="9" y2="-2" stroke-width="6.2"/><line x1="-3" y1="3" x2="-7" y2="13" stroke-width="6.2"/><line x1="3" y1="3" x2="7" y2="13" stroke-width="6.2"/></g>'
      f'<circle cy="1" r="6.6" fill="{GB}"/><circle cy="-10" r="5.6" fill="{GB}"/>'
      f'<g fill="none" stroke="{CR}" stroke-width="1.1" stroke-linecap="round"><path d="M-10.6 -4 l1.2 2 l1.2 -2 l1.2 2"/><path d="M7.6 -4 l1.2 2 l1.2 -2"/><path d="M-8 11 l1.4 1.8 l1.4 -1.8"/><path d="M5.2 11 l1.4 1.8 l1.4 -1.8"/><path d="M-2.4 -8 q2.4 2 4.8 0"/></g>'
      f'<circle cx="-2" cy="-11.4" r=".9" fill="{CA}"/><circle cx="2" cy="-11.4" r=".9" fill="{CA}"/><circle cy="-.5" r="1.3" fill="{V}"/><circle cy="3.6" r="1.3" fill="{V}"/>')
BOW=(f'<path d="M-1 1 L-6 13 M1 1 L6 13" stroke="{V}" stroke-width="3.2" stroke-linecap="round"/>'
     f'<path d="M0 0 C-6 -9 -17 -9 -15 0 C-13 6 -5 4 0 0Z M0 0 C6 -9 17 -9 15 0 C13 6 5 4 0 0Z" fill="{V}"/>'
     f'<path d="M-3 -1 C-6 -5 -11 -6 -12 -2 M3 -1 C6 -5 11 -6 12 -2" stroke="{V2}" stroke-width="1.2" fill="none"/><circle r="3" fill="{V2}"/>')
def STAR(c=GO):
    import math
    pts=' '.join(f'{(9 if i%2==0 else 3.9)*math.sin(i*math.pi/5):.2f},{-(9 if i%2==0 else 3.9)*math.cos(i*math.pi/5):.2f}' for i in range(10))
    return f'<polygon points="{pts}" fill="{c}" stroke="{c}" stroke-width="1.4" stroke-linejoin="round"/>'
def SNOW(c,w=1.5):
    s=''.join(f'<g transform="rotate({a})"><path d="M0 0 V-9 M0 -5.5 l-2.6 -2.4 M0 -5.5 l2.6 -2.4"/></g>' for a in range(0,360,60))
    return f'<g fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round">{s}</g>'
HOLLY=(f'<path d="M0 0 C-4 -6 -12 -8 -16 -4 C-13 -3 -12 0 -14 2 C-9 2 -4 2 0 0Z" fill="{PI}"/><path d="M0 0 C4 -6 12 -8 16 -4 C13 -3 12 0 14 2 C9 2 4 2 0 0Z" fill="#5F7F55"/>'
       f'<circle cx="-2.6" cy="-2" r="3" fill="{V}"/><circle cx="2.6" cy="-2" r="3" fill="{V}"/><circle cy="2.2" r="3" fill="#9B1428"/>')
SPRIG=(f'<path d="M-14 6 Q0 0 14 -6" stroke="{PI}" stroke-width="1.6" fill="none"/>'+''.join(f'<path d="M{x} {-x*0.43} l{-3} {-4} M{x} {-x*0.43} l{3} {4}" stroke="{PI}" stroke-width="1.6" stroke-linecap="round"/>' for x in range(-10,13,4)))
def nav_tile():
    E=[(42,40,-10,1.05,HEART),(122,34,18,.95,CANE),(202,46,0,.92,ORN(V)),(84,98,-8,1.0,GING),(166,104,12,1.0,BOW),(30,158,0,.95,STAR()),
       (122,160,-6,.95,ORN(PI)),(208,160,14,.9,HEART),(62,214,-15,1.0,HOLLY),(150,216,-24,.9,CANE),(216,222,0,1,SNOW(GO)),(18+10,104,0,.8,SNOW(RO)),
       (160,58,0,.7,SNOW(RO,1.7)),(100,130,0,.6,STAR(RO)),(222,104,30,.9,SPRIG),(96,186,0,.6,SNOW(GO))]
    dots=''.join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="{c}"/>' for x,y,c in [(80,20,GO),(150,82,V),(40,120,PI),(188,190,GO),(110,236,RO),(20,226,V),(232,74,RO),(130,120,GO)])
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 240 240"><rect width="240" height="240" fill="{CR}"/>{dots}'+''.join(g(*e) for e in E)+'</svg>'
W='#FFFDF8'
def kraft_tile():
    big=''.join(f'<g transform="rotate({a})"><path d="M0 0 V-34 M0 -12 l-7 -7 M0 -12 l7 -7 M0 -22 l-6 -6 M0 -22 l6 -6 M0 -30 l-3.5 -3.5 M0 -30 l3.5 -3.5"/></g>' for a in range(0,360,60))
    hc=(f'<path d="M0 13 C-17 3 -19 -8 -12 -13.5 C-6 -17.5 -1 -14 0 -10 C1 -14 6 -17.5 12 -13.5 C19 -8 17 3 0 13Z"/><path d="M-15.5 -1 C-17 4 -10 12 0 18 C10 12 17 4 15.5 -1"/><path d="M-16 5 q3.4 3 6.8 0 t6.8 0 t6.8 0 t6.8 0"/>')
    br=('<path d="M-30 10 Q0 0 30 -12"/>'+''.join(f'<path d="M{x} {-x*0.35-0.5} l-4 -7 M{x} {-x*0.35-0.5} l4 6"/>' for x in range(-26,28,5)))
    def sm(x,y,s): return g(x,y,0,s,''.join(f'<g transform="rotate({a})"><path d="M0 0 V-9 M0 -5 l-2.5 -2.5 M0 -5 l2.5 -2.5"/></g>' for a in range(0,360,60)))
    dots=''.join(f'<circle cx="{x}" cy="{y}" r="1.7" fill="{W}" stroke="none"/>' for x,y in [(20,20),(110,30),(200,120),(60,150),(150,200),(230,230),(130,110),(30,230),(220,30),(90,80),(175,160),(40,90)])
    body=g(70,70,0,1,big)+g(178,58,-12,1.25,hc)+g(170,186,-25,1.1,br)+g(60,190,10,1.1,hc)+sm(140,120,1.2)+sm(26,130,.9)+sm(214,104,1)+sm(110,224,.8)+sm(212,222,.9)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 240 240"><g fill="none" stroke="{W}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{body}</g>{dots}</svg>'
if __name__=='__main__':
    open('nav_tile.svg','w').write(nav_tile());open('kraft_tile.svg','w').write(kraft_tile())

CUP=(f'<path d="M-8 2 L8 2 L6 15 L-6 15Z" fill="{RO}"/><path d="M-4 3 L-3 14 M0 3 L0 14 M4 3 L3 14" stroke="{V}" stroke-width="1.1" fill="none"/>'
     f'<path d="M-11 3 C-15 -2 -10 -7 -7 -5 C-7 -12 7 -12 7 -5 C10 -7 15 -2 11 3Z" fill="{CR}" stroke="{V}" stroke-width="1.6" stroke-linejoin="round"/>'
     f'<path d="M-6 -2 q6 3 12 0" stroke="{V}" stroke-width="1.1" fill="none"/><circle cy="-11.5" r="3.2" fill="{V}"/><path d="M0 -14.5 q1.5 -3 4 -3.5" stroke="{PI}" stroke-width="1.2" fill="none"/>')
COOK=(f'<circle r="11.5" fill="{GB}"/><circle r="11.5" fill="none" stroke="#b37845" stroke-width="1.4"/>'
      f'<g fill="{CA}"><ellipse cx="-4" cy="-4" rx="2.2" ry="1.7"/><ellipse cx="4.5" cy="-3" rx="1.8" ry="1.5"/><ellipse cx="3" cy="5" rx="2.2" ry="1.7"/><ellipse cx="-5" cy="4" rx="1.6" ry="1.4"/><ellipse cx="0" cy="0.5" rx="1.2" ry="1"/></g>')
STRAW=(f'<path d="M0 14 C-10 9 -12 -1 -8 -5 C-5 -8 5 -8 8 -5 C12 -1 10 9 0 14Z" fill="{V}"/>'
       f'<path d="M-7 -6 L-3 -11 L0 -7 L3 -11 L7 -6 C3 -4 -3 -4 -7 -6Z" fill="#7d9a5b"/>'
       f'<g fill="{CR}"><circle cx="-4" cy="0" r=".9"/><circle cx="3" cy="-1" r=".9"/><circle cx="0" cy="5" r=".9"/><circle cx="-3" cy="8" r=".9"/><circle cx="4" cy="6" r=".9"/></g>')
MAC=(f'<rect x="-11" y="-8" width="22" height="7" rx="3.5" fill="{RO}"/><rect x="-10.5" y="-1.5" width="21" height="3" rx="1.5" fill="{CR}"/><rect x="-11" y="1" width="22" height="7" rx="3.5" fill="{RO}"/>'
     f'<path d="M-10 -1 h20 M-10 1.5 h20" stroke="#d9958d" stroke-width=".8"/>')
def HSMALL(c): return f'<path d="M0 5 C-6 1 -7 -3 -4.5 -5 C-2.5 -6.4 -.5 -5.2 0 -3.6 C.5 -5.2 2.5 -6.4 4.5 -5 C7 -3 6 1 0 5Z" fill="{c}"/>'
def day_tile():
    E=[(42,40,-10,1.05,HEART),(124,36,10,1.0,CUP),(204,46,15,.95,COOK),(84,100,-8,1.0,STRAW),(166,104,12,1.0,BOW),(30,160,0,1,HSMALL(V)),
       (124,162,-6,1.0,MAC),(208,162,14,.9,HEART),(62,214,-15,1.0,COOK),(150,216,8,.95,CUP),(218,222,0,1.1,HSMALL(RO)),(28,104,0,.9,HSMALL(RO)),
       (162,58,0,.8,STAR(RO)),(100,132,0,.6,STAR(GO)),(222,104,30,.9,STRAW),(96,186,0,.8,HSMALL(GO))]
    dots=''.join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="{c}"/>' for x,y,c in [(80,20,GO),(150,82,V),(40,120,RO),(188,190,GO),(110,236,RO),(20,226,V),(232,74,RO),(130,120,GO)])
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 240 240"><rect width="240" height="240" fill="{CR}"/>{dots}'+''.join(g(*e) for e in E)+'</svg>'
def kraft_day():
    hc=('<path d="M0 13 C-17 3 -19 -8 -12 -13.5 C-6 -17.5 -1 -14 0 -10 C1 -14 6 -17.5 12 -13.5 C19 -8 17 3 0 13Z"/><path d="M-15.5 -1 C-17 4 -10 12 0 18 C10 12 17 4 15.5 -1"/><path d="M-16 5 q3.4 3 6.8 0 t6.8 0 t6.8 0 t6.8 0"/>')
    cup=('<path d="M-8 2 L8 2 L6 15 L-6 15Z"/><path d="M-4 3 L-3 14 M0 3 L0 14 M4 3 L3 14"/><path d="M-11 2 C-15 -3 -10 -8 -7 -6 C-7 -13 7 -13 7 -6 C10 -8 15 -3 11 2Z"/><circle cy="-13" r="3"/>')
    whisk=('<path d="M0 4 V18"/><path d="M0 4 C-9 -6 -7 -18 0 -18 C7 -18 9 -6 0 4Z"/><path d="M0 4 C-4 -6 -3 -18 0 -18 C3 -18 4 -6 0 4Z"/>')
    cook=('<circle r="11"/><circle cx="-4" cy="-4" r="1.6"/><circle cx="4" cy="-2" r="1.6"/><circle cx="1" cy="5" r="1.6"/><circle cx="-5" cy="4" r="1.2"/>')
    sh='<path d="M0 5 C-6 1 -7 -3 -4.5 -5 C-2.5 -6.4 -.5 -5.2 0 -3.6 C.5 -5.2 2.5 -6.4 4.5 -5 C7 -3 6 1 0 5Z"/>'
    body=g(60,60,-10,1.5,hc)+g(176,52,10,1.5,cup)+g(180,170,-20,1.4,whisk)+g(64,182,0,1.4,cook)+g(120,116,0,1.3,sh)+g(24,122,10,1,sh)+g(222,110,-10,1,sh)+g(120,226,0,1,sh)+g(214,226,0,.9,sh)
    dots=''.join(f'<circle cx="{x}" cy="{y}" r="1.7" fill="{W}" stroke="none"/>' for x,y in [(20,20),(110,30),(230,140),(60,130),(150,200),(230,30),(130,80),(30,230),(100,170),(150,140)])
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 240 240"><g fill="none" stroke="{W}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{body}</g>{dots}</svg>'

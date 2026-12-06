from PIL import Image;import numpy as np,cv2,math
w=np.load('w.npy');lab=np.load('lab.npy');H=w.shape[0];cx=cy=(H-1)/2
def info(i):
    ys,xs=np.where(lab==i);px,py=xs.mean(),ys.mean()
    return math.hypot(px-cx,py-cy),math.degrees(math.atan2(cy-py,px-cx)),px,py
def build(groups,top,name,pad=40):
    G=[]
    for g in groups:
        m=np.isin(lab,g).astype(np.uint8);m=cv2.dilate(m,np.ones((7,7),np.uint8))
        ys,xs=np.where(m);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
        r,th,px,py=info(g[0])
        yy,xx=np.where(lab==g[0]);rr=np.hypot(xx-cx,yy-cy)
        base=np.percentile(rr,1) if top else np.percentile(rr,99)
        crop=(w*m)[y0:y1+1,x0:x1+1]
        S=int(max(crop.shape)*1.6);canvas=np.zeros((S,S),np.float32)
        ox=S//2-int(px-x0);oy=S//2-int(py-y0);canvas[oy:oy+crop.shape[0],ox:ox+crop.shape[1]]=crop
        ang=(90-th) if top else (-90-th)
        M=cv2.getRotationMatrix2D((S/2,S/2),ang,1);rot=cv2.warpAffine(canvas,M,(S,S),flags=cv2.INTER_CUBIC)
        G.append((r,th,rot,base))
    rm=np.mean([g[0] for g in G]);t0=G[0][1];bm=np.median([g[3] for g in G])
    pos=[]
    for r,th,rot,base in G:
        x=rm*math.radians((t0-th) if top else (th-t0));y=(-(r-rm)+(base-bm)) if top else ((r-rm)-(base-bm))
        pos.append((x,y,rot))
    xs=[p[0] for p in pos];ys=[p[1] for p in pos];S=max(p[2].shape[0] for p in pos)
    W=int(max(xs)-min(xs)+S+2*pad);Hh=int(max(ys)-min(ys)+S+2*pad)
    out=np.zeros((Hh,W),np.float32)
    for x,y,rot in pos:
        s=rot.shape[0];X=int(x-min(xs)+pad+S/2-s/2);Y=int(y-min(ys)+pad+S/2-s/2)
        out[Y:Y+s,X:X+s]=np.maximum(out[Y:Y+s,X:X+s],rot)
    ys_,xs_=np.where(out>0.02);out=out[ys_.min():ys_.max()+1,xs_.min():xs_.max()+1]
    a=(np.clip(out,0,1)*255).astype(np.uint8)
    for cn,col in [('vino',(122,10,28)),('crema',(247,238,221)),('cacao',(59,26,20)),('arena',(232,201,160))]:
        img=np.zeros(a.shape+(4,),np.uint8);img[...,:3]=col;img[...,3]=a
        Image.fromarray(img).save(f'a/{name}_{cn}.png')
    print(name,a.shape)
top=[[246],[236],[176],[191],[185],[169],[192],[206],[226],[242],[258],[287,279]]
bot=[[388],[397],[400],[407],[417],[416],[429],[435],[437,426],[434],[413],[415],[408],[404],[398],[396,394],[391],[386]]
build(top,True,'wm')
build(bot,False,'sub')
build(top[2:],True,'pm')

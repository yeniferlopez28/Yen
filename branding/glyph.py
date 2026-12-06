from PIL import Image;import numpy as np,cv2,math
L=np.asarray(Image.open('/home/user/Yen/logo-el-postresuki/el-postresuki-logo-HD-transparente.png').convert('RGBA')).astype(np.float32)
H=L.shape[0];cx=cy=(H-1)/2
R,G,B,A=[L[...,i] for i in range(4)]
# whiteness alpha: soft mask
w=np.clip((np.minimum(np.minimum(R,G),B)-150)/80,0,1)*np.clip(1-(R-B-25)/40,0,1)*(A/255)
m=(w>0.5).astype(np.uint8)
k,lab,st,cen=cv2.connectedComponentsWithStats(m,8)
comps=[]
for i in range(1,k):
    x,y,ww,hh,ar=st[i]
    if ar<300:continue
    px,py=cen[i];r=math.hypot(px-cx,py-cy);th=math.degrees(math.atan2(cy-py,px-cx))
    comps.append((i,ar,r,th,x,y,ww,hh))
for c in sorted(comps,key=lambda c:(c[3])):print([round(v) for v in c])
np.save('w.npy',w);np.save('lab.npy',lab)

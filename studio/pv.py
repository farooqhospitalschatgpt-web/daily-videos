import cv2,numpy as np,sys
p,sc=sys.argv[1],float(sys.argv[2]);out=[]
def L(f):
    a=cv2.imread(f'sp/{f}.png',-1).astype(np.float32);a[...,:3]*=a[...,3:]/255;return a
def ov(d,s,x,y):
    x,y=int(x),int(y);h,w=s.shape[:2];r=d[y:y+h,x:x+w];s=s[:r.shape[0],:r.shape[1]];r[:]=r*(1-s[...,3:]/255)+s[...,:3]
PP=260*sc
for a in sys.argv[4].split(','):
  for m in sys.argv[5].split(','):
    c=np.full((int(4.7*PP),int(2.9*PP),3),(150,190,120),np.float32);X=1.45*PP;G=4.6*PP
    e=L(p+'_ear0')
    for s in(-1,1):
        q=e if s>0 else e[:,::-1];h,w=q.shape[:2];M=cv2.getRotationMatrix2D((w/2,(.95+.75)*PP),-s*9,1);q=cv2.warpAffine(q,M,(w,h));ov(c,q,X+s*.40*PP-w/2,G-(2.72+1.7)*PP)
    for s in(-1,1):
        q=L(p+'_arm');h,w=q.shape[:2];q=cv2.warpAffine(q,cv2.getRotationMatrix2D((w/2,(1.45-1.2)*PP),s*22,1),(w,h));ov(c,q,X+s*.42*PP-w/2,G-1.25*PP-(1.45-1.2)*PP)
    b=L(p+'_body');ov(c,b,X-b.shape[1]/2,G-1.85*PP)
    h=L(f'{p}_h{a}_m0')
    if m!='m0':
        o=L(f'{p}_h{a}_{m}');k=(o[...,3:]>250)
        k=cv2.erode(k.astype(np.uint8),np.ones((3,3)))[...,None]>0;h=np.where(k,o,h)
    ov(c,h,X-h.shape[1]/2,G-3.25*PP);out.append(c)
cv2.imwrite(sys.argv[3],np.hstack(out))

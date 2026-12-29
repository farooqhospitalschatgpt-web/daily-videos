"""python3 pvf.py out.jpg SCALE ow,sq,fw [m0,m3,e2] : quick look at the assembled forest friends (SCALE .5 for Q .3 tests)"""
import cv2,numpy as np,sys
sc=float(sys.argv[2]);PP=260*sc;out=[];st=(sys.argv[4] if len(sys.argv)>4 else 'm0,m3,e2').split(',')
def L(f):
    a=cv2.imread(f'sp/{f}.png',-1).astype(np.float32);a[...,:3]*=a[...,3:]/255;return a
def ov(d,s,x,y):
    x,y=int(x),int(y);h,w=s.shape[:2];r=d[y:y+h,x:x+w];s=s[:r.shape[0],:r.shape[1]];r[:]=r*(1-s[...,3:]/255)+s[...,:3]
for p in sys.argv[3].split(','):
    for m in st:
        c=np.full((int(3.9*PP),int(3.6*PP),3),(150,190,120),np.float32);X=1.6*PP;G=3.75*PP
        if p=='sq':ov(c,L('sq_tail'),X+(.30-.5)*PP,G-(.25+2.5)*PP)
        ov(c,L(p+'_body'),X-.9*PP,G-1.85*PP)
        for s in(-1,1):
            q=L(p+'_arm');h,w=q.shape[:2];q=cv2.warpAffine(q,cv2.getRotationMatrix2D((w/2,(1.45-1.2)*PP),s*20,1),(w,h));ov(c,q,X+s*.44*PP-w/2,G-1.22*PP-.25*PP)
        h=L(f'{p}_h0_m0')
        if m!='m0':o=L(f'{p}_h0_{m}');k=cv2.erode((o[...,3]>250).astype(np.uint8),np.ones((3,3)))[...,None]>0;h=np.where(k,o,h)
        ov(c,h,X-h.shape[1]/2,G-3.45*PP);out.append(c)
n=len(st);cv2.imwrite(sys.argv[1],np.hstack(out).astype(np.uint8) if len(out)<7 else np.vstack([np.hstack(out[i:i+n]) for i in range(0,len(out),n)]))

"""Shared engine for episodes (from ep02 on): exec(open('eng.py').read()) in epNN.py after setting CAST, e.g. CAST=('pa','ma').
An episode defines L (lines), ST (line starts), DUR, then calls envs(), and gives frame(n) and TX, then run()."""
import sys,math,json,os,subprocess,random
import numpy as np,cv2,soundfile as sf,cairocffi as C
cv2.setNumThreads(1)
W,H,F=1080,1920,30;R=44100;pi=math.pi
cl=lambda x:max(0.,min(1.,x))
io=lambda x:cl(x)**3*(cl(x)*(6*cl(x)-15)+10)
eo=lambda x:1-(1-cl(x))**3
def back(x):x=cl(x);return 1+2.3*(x-1)**3+1.3*(x-1)**2
def ramp(t,a,b,d=.4):return io((t-a)/d)*(1-io((t-b)/d))
# ---------- sprites (premultiplied float->uint8)
def L_(f):
    a=cv2.imread(f'sp/{f}.png',-1)
    if a.shape[2]==3:a=np.dstack([a,np.full(a.shape[:2],255,np.uint8)])
    a=a.astype(np.float32);a[...,:3]*=a[...,3:]/255;return a
def morph(A,B,k):
    """flow-based in-between of two premultiplied sprites"""
    g=lambda q:cv2.cvtColor(np.clip(q[...,:3]+ (255-q[...,3:])*.5,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY)
    d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);a,b=g(A),g(B);f=d.calc(a,b,None);r=d.calc(b,a,None);h,w=a.shape;X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32));out=[]
    f=cv2.GaussianBlur(f,(0,0),5);r=cv2.GaussianBlur(r,(0,0),5)
    for t in k:
        p=cv2.remap(A,X-t*f[...,0],Y-t*f[...,1],cv2.INTER_LINEAR,borderValue=(0,0,0,0));q=cv2.remap(B,X-(1-t)*r[...,0],Y-(1-t)*r[...,1],cv2.INTER_LINEAR,borderValue=(0,0,0,0));o=p*(1-t)+q*t
        # close see-through patches that the flow leaves inside the outline
        E=cv2.erode((o[...,3]>50).astype(np.uint8),np.ones((3,3),np.uint8),iterations=6,borderValue=0)>0;k_=cv2.GaussianBlur(E.astype(np.float32),(0,0),2)[...,None];full=o*(255/np.maximum(o[...,3:],50));o=o*(1-k_)+np.minimum(full,255)*k_;out.append(o)
    return out
def feather(h,w,x0,x1,y0,y1,f=16):
    m=np.zeros((h,w),np.float32);m[max(0,int(y0)+f):int(y1)-f,max(0,int(x0)+f):int(x1)-f]=1;return cv2.GaussianBlur(m,(0,0),f*.42)[...,None]
SUB=6
FR={'du':'D','ow':'O','sq':'S','fw':'B'}   # sprites -> speaker letter: Laddu, Noori (owl), Pista (squirrel), Boondi (baby deer)
def _bun(res):
    if 'ow' in CAST:   # Noori's head turning to the back, 0..180 degrees in steps of 2.5
        v=[L_('ow_h0_m0')]+[L_(f'ow_t{a}') for a in range(15,181,15)];seq=[]
        for A_,B_ in zip(v,v[1:]):seq+=[A_]+morph(A_,B_,[i/6 for i in range(1,6)])
        res['owturn']=np.clip(np.array(seq+[v[-1]]),0,255).astype(np.uint8)
    for p in [q for q in CAST if q in FR]:   # Laddu and the forest friends: head sprites 2.8 x 2.4 units, top at z=3.45
        Y=[-16,0,16];w,h=728,624;base=[L_(f'{p}_h{a}_m0') for a in Y];st={'m0':base}
        for k in('m1','m2','m3','e1','e2'):
            o=[]
            for a,b in zip(Y,base):
                s=L_(f'{p}_h{a}_{k}');q=math.sin(math.radians(a))*260;cx=w/2+q*(1.035 if k[0]=='m' else .9);x,z0,z1=(.58,1.24,2.08) if k[0]=='m' else (.88,1.90,2.76);m=feather(h,w,cx-x*260,cx+x*260,(3.45-z1)*260,(3.45-z0)*260,10);o.append(b*(1-m)+s*m)
            st[k]=o
        for k,v in st.items():
            seq=[]
            for A_,B_ in zip(v,v[1:]):seq+=[A_]+morph(A_,B_,[i/8 for i in range(1,8)])
            seq.append(v[-1]);res[p+k]=np.clip(np.array(seq),0,255).astype(np.uint8)
    for p in CAST:
        if p in FR:continue
        Y=[-16,0,16];w,h=728,572;base=[L_(f'{p}_h{a}_m0') for a in Y];st={'m0':base}
        for k in('m1','m2','m3','e1','e2'):
            o=[]
            for a,b in zip(Y,base):
                s=L_(f'{p}_h{a}_{k}');cx=w/2+.9*math.sin(math.radians(a))*260;x,z0,z1=(.36,1.47,1.90) if k[0]=='m' else (.88,1.80,2.64);m=feather(h,w,cx-x*260,cx+x*260,(3.25-z1)*260,(3.25-z0)*260,10);o.append(b*(1-m)+s*m)
            st[k]=o
        st['ear']=[L_(f'{p}_ear{a}') for a in(0,25,50,75)]
        for k,v in st.items():
            seq=[];n=6 if k=='ear' else 8
            for A_,B_ in zip(v,v[1:]):seq+=[A_]+morph(A_,B_,[i/n for i in range(1,n)])
            seq.append(v[-1]);res[p+k]=np.clip(np.array(seq),0,255).astype(np.uint8)
def build():
    """dense yaw tables: [state][yaw index]"""
    if os.path.exists('tab.npz') and '--re' not in sys.argv:return
    _bun(res:={})
    ZY=[-24,-16,-8,0,8,16,24];zt={};h,w=768,960
    base=[L_(f'h_{a}') for a in ZY]
    states={'m0':base}
    for k in('m1','m2','m3','m4','e1','e2'):
        o=[]
        for a,b in zip(ZY,base):
            s=L_(f'h_{a}_{k}');sh=.95*math.sin(math.radians(a));cx=w/2+sh*240
            if k[0]=='m':m=feather(h,w,cx-176,cx+176,(4.65-2.62)*240,(4.65-1.62)*240)
            else:m=feather(h,w,cx-222,cx+222,(4.65-3.36)*240,(4.65-2.44)*240)
            o.append(b*(1-m)+s*m)
        states[k]=o
    JY=[-36,-24,-12,0,12,24,36];js={k:[L_(f'j_{a}_{k}') for a in JY] for k in('m0','m1','m2','m3','e1','e2')}
    for n,st in(('z',states),('j',js)):
        for k,v in st.items():
            seq=[]
            for A,B in zip(v,v[1:]):seq+=[A]+morph(A,B,[i/SUB for i in range(1,SUB)])
            seq.append(v[-1]);res[n+k]=np.clip(np.array(seq),0,255).astype(np.uint8)
    np.savez('tab.npz',**res)
def load():
    global SPR,T_,BG,BD,UPA,FOA,JW,FL,BUSH,EARS,BGS
    z=np.load('tab.npz');T_={k:z[k] for k in z.files};u=lambda f:np.clip(L_(f),0,255).astype(np.uint8)
    BD=u('z_body');UPA=u('z_up');FOA=u('z_fo');JW=[u(f'jw_{i}') for i in range(4)];FL=[u(f'p_f{i}') for i in range(6)];BUSH=u('p_bush');EARS=u('p_ears')
    SPR={p+q:u(p+q) for p in CAST for q in('_body','_arm')+(('_tail',) if p=='sq' else ())}
    BG={k:u('b_'+k) for k in('sky','mt','pines','ground','near','fg')};BG['sky']=cv2.resize(BG['sky'],None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)
    # soften the seam of the near-meadow strip
    BGS={k:cv2.GaussianBlur(v,(0,0),7) for k,v in BG.items()}
TINT=None   # (b,g,r) multiplier for everything drawn with over(), for night, dusk and dawn
def over(dst,spr,M):
    """warp premultiplied sprite with 2x3 M and composite in its bounding box"""
    h,w=spr.shape[:2];p=M@np.array([[0,w,0,w],[0,0,h,h],[1,1,1,1]],float);x0,y0=np.floor(p.min(1)).astype(int)-1;x1,y1=np.ceil(p.max(1)).astype(int)+2
    x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
    if x1<=x0 or y1<=y0:return
    m=M.copy();m[0,2]-=x0;m[1,2]-=y0;s=cv2.warpAffine(spr,m,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR,borderValue=(0,0,0,0))
    if TINT is not None:s=cv2.multiply(s,tuple(TINT)+(1.,))
    a=cv2.cvtColor(255-s[...,3],cv2.COLOR_GRAY2BGR);r=dst[y0:y1,x0:x1];r[:]=cv2.add(cv2.multiply(r,a,scale=1/255),s[...,:3])
def add(dst,img,a=1):cv2.add(dst,cv2.convertScaleAbs(img,alpha=a),dst)
def A(px,py,sx,sy,rot,ox,oy):
    c,s=math.cos(rot),math.sin(rot);return np.array([[c*sx,-s*sy,px-(c*sx*ox-s*sy*oy)],[s*sx,c*sy,py-(s*sx*ox+c*sy*oy)]],float)
def comp(P,Q):  # P after Q
    return P[:,:2]@Q[:,:2],
def mul(P,Q):
    r=np.zeros((2,3));r[:,:2]=P[:,:2]@Q[:,:2];r[:,2]=P[:,:2]@Q[:,2]+P[:,2];return r
def glowspr(r,c):
    y,x=np.mgrid[-r:r,-r:r]/r;d=np.clip(1-np.hypot(x,y),0,1);g=(d**2.4)[...,None]*np.array(c)[None,None];return np.clip(g,0,255).astype(np.uint8)
GW=glowspr(200,(110,200,255));GP=glowspr(64,(150,225,255))
def addspr(dst,g,cx,cy,sc,a):
    r=g.shape[0]*sc/2;x0,y0=int(cx-r),int(cy-r);n=int(2*r)
    if n<3 or a<=.01:return
    q=cv2.resize(g,(n,n));X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+n),min(H,y0+n)
    if X1<=X0 or Y1<=Y0:return
    r_=dst[Y0:Y1,X0:X1];r_[:]=cv2.add(r_,cv2.convertScaleAbs(q[Y0-y0:Y1-y0,X0-x0:X1-x0],alpha=a))
def blink(t,ph,per=3.3):
    m=(t+ph)%per
    if m<.09:return io(m/.09)
    if m<.13:return 1
    if m<.27:return 1-io((m-.13)/.14)
    return 0
def zuzu(dst,cam,x,y,sc,t,n,yaw,wave,sq=0,roll=0,armup=0,look=0):
    """x,y = feet in world px; cam = 2x3 world->screen"""
    o=ENV['Z'][n];br=.010*math.sin(t*2.6)
    B=mul(cam,A(x,y,sc*(1+sq*.6-br),sc*(1-sq+br),0,0,0));k=1/240*240
    # body sprite: 480x600, centre z=1.12 -> feet row = 300+1.12*240
    sway=.018*math.sin(t*1.35)
    def lim(px,pz,a1,a2,flip):
        # shoulder world (units) -> upper arm sprite pivot (108,96) ; sprites 216x312 / 216x336
        S=mul(B,A(px*240,-pz*240,flip,1,0,0,0));U=mul(S,A(0,0,1,1,a1,108,312/2-(2-1.75)*240));over(dst,UPA,U)
        E=mul(S,mul(A(0,0,1,1,a1,0,0),A(0,.5*240,1,1,a2,108,336/2-(2-1.7)*240)));over(dst,FOA,E)
    sw=.05*math.sin(t*2.6+.6)
    lim(-.47,1.62,.42+sw+armup*1.35,-.12-armup*.9,1) if armup<.02 or True else None
    over(dst,BD,mul(B,A(0,0,1,1,0,240,300+1.12*240)))
    a1=-.42-sw;a2=.12
    w1=-1.75+.10*math.sin(t*7.5);w2=-.62+.42*math.sin(t*9.2)
    ua=max(wave,armup);tg1,tg2=(w1,w2) if wave>=armup else (-1.7,.8)
    lim(.47,1.62,a1*(1-ua)+tg1*ua,a2*(1-ua)+tg2*ua,1)
    hr=roll+sway+.022*math.sin(t*2.1+1)+.03*o*math.sin(t*7);nod=5*o*math.sin(t*10)+3*math.sin(t*2.6)
    s=table('z',yaw,0,o*.86,max(blink(t,.4),SHUT['Z']))
    # head sprite 960x768 centre z=3.05; pivot at neck z=2.0
    over(dst,s,mul(B,A(0,-1.98*240+nod-0*sq,1,1,hr,480,384+(3.05-1.98)*240)))
def jugnu(dst,cam,x,y,sc,t,n,yaw,tilt,gl):
    o=ENV['J'][n];B=mul(cam,A(x,y,sc,sc,tilt,0,0));p=B[:,2]
    c=B@np.array([0,250,1]);z=math.hypot(*B[:,0]);addspr(dst,GW,c[0],c[1],2.6*z*(1+.5*gl),.42+.08*math.sin(t*4)+.28*gl)
    f=1.5+1.5*math.sin(t*2*pi*7.3);i=int(min(2.999,f));k=f-i;w=cv2.addWeighted(JW[i],1-k,JW[i+1],k,0);w2=cv2.addWeighted(w,.6,JW[int(min(3,round(3-f)))],.4,0)
    over(dst,w2,mul(B,A(0,0,1,1,0,506,299)))
    over(dst,table('j',yaw,0,o*.95,max(blink(t,1.7,2.9),SHUT['J'])),mul(B,A(0,0,1,1,.03*math.sin(t*3),264,448+23)))
    addspr(dst,GP,c[0],c[1],3.4*z,.20+.25*gl)
# ---------- text
def textlayer(items):
    a=np.zeros((H,W,4),np.uint8);c=C.Context(C.ImageSurface.create_for_data(memoryview(a).cast('B'),C.FORMAT_ARGB32,W,H,W*4))
    for s,y,sz,top,bot,ol in items:
        c.select_font_face('Comic Relief',0,1);c.set_font_size(sz);e=c.text_extents(s);assert e[2]<1000,(s,e[2]);X=540-e[4]/2
        c.set_line_join(1)
        for dy,wd,col in((sz*.11,.34,(.25,.10,.02,.55)),(sz*.05,.30,ol),(0,.26,ol))+(((0,.10,(1,1,1,1)),) if top!=(1,1,1) else ()):
            c.move_to(X,y+dy);c.text_path(s);c.set_line_width(sz*wd);c.set_source_rgba(*col);c.stroke()
        c.move_to(X,y);c.text_path(s);g=C.LinearGradient(0,y-sz*.75,0,y+sz*.1);g.add_color_stop_rgb(0,*top);g.add_color_stop_rgb(1,*bot);c.set_source(g);c.fill()
    return a
def put(dst,l,k,a):
    if a<=.01 or k<=.01:return
    q=l if a>.99 else cv2.convertScaleAbs(l,alpha=a);over(dst,q,A(540,480,k,k,0,540,480))
def layer(dst,k,cx,cy,zm,par,extra=1.0,dx=0,dy=0,blur=False):
    im=(BGS if blur else BG)[k];h,w=im.shape[:2];z=1+(zm-1)*par;ex=540-(540+(cx-540)*par)*1.0
    s=z*extra*(1242/w if k!='sky' else 1.32*W/w)
    M=A(540-(cx-540)*par*z+dx,960-(cy-960)*par*z+dy,s,s,0,w/2,h/2)
    # never uncover plate edges
    hw,hh=w*s/2,h*s/2;x,y=M@np.array([w/2,h/2,1]);x=min(max(x,W-hw+1),hw-1);y=min(max(y,H-hh+1),hh-1);M=A(x,y,s,s,0,w/2,h/2)
    over(dst,im,M)
VX,VY=np.meshgrid(np.linspace(-1,1,W//4),np.linspace(-1,1,H//4));VG=cv2.resize(np.clip(1-.30*np.clip(np.hypot(VX*.8,VY*.78)-.45,0,1)**1.4,0,1).astype(np.float32),(W,H));VG=cv2.cvtColor((VG*255).astype(np.uint8),cv2.COLOR_GRAY2BGR)
def yawmix(t,ks):
    v=ks[0][1]
    for a,b in ks[1:]:v+=(b-v)*io((t-a)/.45)
    return v
LEAK=glowspr(128,(70,130,190))
RN=random.Random(11);PT=[(RN.random(),RN.random(),RN.random(),RN.random()) for _ in range(46)]
ENV={};SHUT={'Z':0,'J':0}   # SHUT: 1 = eyes kept closed (hide and seek)
def envs():
    """mouth openness for each speaker, from L, ST, D, N"""
    for q in 'ZJPMDOSB':
        e=np.zeros(N+10)
        for i,(w,_) in enumerate(L):
            if w[0]!=q:continue
            a=np.abs(sf.read(f'au/{i}.wav')[0])
            for n in range(N):
                s=int((n/F-ST[i])*R)
                if -1470<s<len(a):e[n]=max(e[n],min(1,a[max(0,s):s+1800].mean()*6.0))
        ENV[q]=np.convolve(np.pad(e,1,mode='edge'),[.22,.56,.22],'valid')
TB={'z':(24,8,6,[('m0',0),('m1',.22),('m2',.5),('m3',.8)],.665),'j':(36,12,6,[('m0',0),('m1',.22),('m2',.5),('m3',.8)],.508)}
for q in CAST:TB[q]=(16,16,8,[('m0',0),('m1',.22),('m2',.5),('m3',.8)],.604 if q in FR else .632)
def table(p,yaw,mx,m,bl):
    lim,step,sub,lv,ct=TB[p];u=(max(-lim,min(lim,yaw))+lim)/step*sub;i=int(u);f=u-i;n=len(T_[p+'m0'])
    def y(k):
        a=T_[p+k];return a[i] if f<.02 or i+1>=n else cv2.addWeighted(a[i],1-f,a[i+1],f,0)
    m=min(m,.8);j=next(q for q in range(3) if m<=lv[q+1][1]+1e-9);k=(m-lv[j][1])/(lv[j+1][1]-lv[j][1]);k=io((k-.2)/.6) if j==0 else k
    s=y(lv[j][0]) if k<.03 else cv2.addWeighted(y(lv[j][0]),1-k,y(lv[j+1][0]),k,0)
    if bl>.02:
        e=y('e1') if bl<=.5 else (y('e2') if bl>.97 else cv2.addWeighted(y('e1'),2-2*bl,y('e2'),2*bl-1,0));q=min(1,bl*2);cut=int(e.shape[0]*ct);s=s.copy();s[:cut]=cv2.addWeighted(s[:cut],1-q,e[:cut],q,0)
    return s
def bunny(dst,cam,p,x,y,sc,t,n,yaw,aL=.25,aR=.25,sq=0,roll=0,eL=0,eR=0,tL=.15,tR=.15,ph=2.2,smile=0):
    """x,y feet; aL/aR arm angles outwards (0 down, 2.6 up); eL/eR ear turn in degrees, minus = to the left; tL/tR ear tilt outwards (rad)"""
    o=ENV['P' if p=='pa' else 'M'][n];br=.010*math.sin(t*2.9+ph);B=mul(cam,A(x,y,sc*(1+sq*.6-br),sc*(1-sq+br),0,0,0));U=260
    over(dst,SPR[p+'_body'],mul(B,A(0,0,1,1,0,234,1.85*U)))
    for f,a in((-1,aL),(1,aR)):over(dst,SPR[p+'_arm'],mul(mul(B,A(f*.44*U,-1.24*U,f,1,0,0,0)),A(0,0,1,1,-a-.04*math.sin(t*2.7+ph),104,(1.45-1.2)*U)))
    HH=mul(B,A(0,-1.35*U+4*o*math.sin(t*10)+3*math.sin(t*2.7+ph),1,1,roll+.016*math.sin(t*1.7+ph),0,0));T=T_[p+'ear'];sh=.10*math.sin(math.radians(yaw))
    for f,e,ti in((-1,eL,tL),(1,eR,tR)):
        def ea(d):   # sprite turned d deg to the right
            u=min(abs(d),74)/25*6;i=int(u);k=u-i;s=cv2.addWeighted(T[i],1-k,T[i+1],k,0);return s if d>=0 else s[:,::-1]
        if abs(e)<14:q=io((e+14)/28);s=cv2.addWeighted(ea(abs(e)),q,ea(-abs(e)-1e-6),1-q,0)
        else:s=ea(e)
        over(dst,s,mul(HH,A((f*.40*math.cos(math.radians(yaw))+sh)*U,-(2.70-1.35)*U,1,1,f*(ti+.03*math.sin(t*2.2+f+ph)),156,1.70*U)))
    over(dst,table(p,yaw,0,o*.9,max(blink(t,ph,3.7),smile)),mul(HH,A(0,(1.35-2.15)*U,1,1,0,364,286)))
def duck(dst,cam,x,y,sc,t,n,yaw,aL=.2,aR=.2,sq=0,roll=0,smile=0,low=0,ph=.9):
    """Laddu. x,y feet; aL/aR wing angles outwards (0 down, 2.4 up); low 0..1 crouches"""
    o=ENV['D'][n];br=.012*math.sin(t*3.1+ph);U=260;B=mul(cam,A(x,y,sc*(1+sq*.6-br+.06*low),sc*(1-sq+br-.5*low),0,0,0))
    over(dst,SPR['du_body'],mul(B,A(0,0,1,1,0,234,1.85*U)))
    for f,a in((-1,aL),(1,aR)):over(dst,SPR['du_arm'],mul(mul(B,A(f*.46*U,-1.22*U,f,1,0,0,0)),A(0,0,1,1,-a-.05*math.sin(t*2.9+ph),104,(1.45-1.18)*U)))
    HH=mul(B,A(0,-1.38*U+5*o*math.sin(t*11)+3*math.sin(t*2.9+ph),1,1,roll+.022*math.sin(t*1.9+ph),0,0))
    over(dst,table('du',yaw,0,o*.95,max(blink(t,ph,3.5),smile)),mul(HH,A(0,(1.38-2.25)*U,1,1,0,364,312)))
def friend(dst,cam,p,x,y,sc,t,n,yaw,aL=.2,aR=.2,sq=0,roll=0,smile=0,low=0,ph=.9,turn=0,tail=0):
    """Forest friends: p = ow (Noori), sq (Pista), fw (Boondi). As duck(); turn 0..180 = Noori's head turning to the back; tail = extra tail angle for Pista"""
    o=ENV[FR[p]][n];br=.012*math.sin(t*2.8+ph);U=260;B=mul(cam,A(x,y,sc*(1+sq*.6-br+.06*low),sc*(1-sq+br-.5*low),0,0,0));sx=dict(ow=.50,sq=.43,fw=.42)[p]
    if p=='sq':over(dst,SPR['sq_tail'],mul(B,A(.26*U,-.22*U,1,1,.05*math.sin(t*2.3+ph)+tail,130,650)))
    over(dst,SPR[p+'_body'],mul(B,A(0,0,1,1,0,234,1.85*U)))
    for f,a in((-1,aL),(1,aR)):over(dst,SPR[p+'_arm'],mul(mul(B,A(f*sx*U,-1.22*U,f,1,0,0,0)),A(0,0,1,1,-a-.04*math.sin(t*2.7+ph),104,(1.45-1.18)*U)))
    HH=mul(B,A(0,-1.38*U+5*o*math.sin(t*11)+3*math.sin(t*2.8+ph),1,1,roll+.018*math.sin(t*1.8+ph),0,0))
    if turn>.5:
        T=T_['owturn'];u=min(180,turn)/2.5;i=int(u);k=u-i;s=T[i] if k<.02 or i+1>=len(T) else cv2.addWeighted(T[i],1-k,T[i+1],k,0)
    else:s=table(p,yaw,0,o*.95,max(blink(t,ph,3.6),smile))
    over(dst,s,mul(HH,A(0,(1.38-2.25)*U,1,1,0,364,312)))
def keyp(t,K,j=1):
    """eased value(s) from keys (time, v1, v2, ...)"""
    if t<=K[0][0]:return list(K[0][1:])
    for a,b in zip(K,K[1:]):
        if t<=b[0]:
            u=io((t-a[0])/(b[0]-a[0]));return[p*(1-u)+q*u for p,q in zip(a[1:],b[1:])]
    return list(K[-1][1:])
def hop(t,q,h,d):
    """(height offset, squash) of one hop starting at q"""
    v=(t-q)/d;y=s=0
    if 0<=v<1:y=-h*4*v*(1-v);s=-.06*math.sin(pi*v)
    if -.22<v<0:s=.08*math.sin(pi*(v+.22)/.22)
    if 1<=v<2.6:s=.15*math.exp(-(v-1)*4.2)*math.sin((v-1)*8)*(1-io((v-2.2)/.4))
    return y,s
# ---------- burnt-in captions, timed to the voice
CAPY=1525
def captions(maxc=21):
    out=[]
    for i,(w,s) in enumerate(L):
        if '*' in w:continue
        ch=[];se=[[]]
        for q in s.split():
            se[-1].append(q)
            if q[-1] in '.!?':se.append([])
        for z in se[:-1] if not se[-1] else se:
            J=' '.join
            if ch and len(ch[-1])==1 and len(J(ch[-1]+z))<=maxc:ch[-1]+=z;continue
            if len(J(z))<=maxc:ch.append(z);continue
            best=None   # split a long sentence into even parts, preferring commas
            for k in range(1,len(z)):
                for m in [len(z)]+list(range(k+1,len(z))):
                    ps=[p for p in(z[:k],z[k:m],z[m:]) if p]
                    if max(len(J(p)) for p in ps)>maxc:continue
                    c=len(ps)*8+max(len(J(p)) for p in ps)-min(len(J(p)) for p in ps)-sum(20 for p in ps[:-1] if p[-1][-1]==',')+sum(5 for p in ps[:-1] if p[-1] in('a','the','to','my','and','in','each'))
                    if best is None or c<best[0]:best=(c,ps)
            ch+=best[1]
        a=np.abs(sf.read(f'au/{i}.wav')[0]);e=np.convolve(a,np.ones(1300)/1300,'same')>.018;sil=[];z=None
        for k in range(0,len(e),200):
            if not e[k] and z is None:z=k
            if e[k] and z is not None:
                if k-z>R*.07 and z>R*.15:sil.append(k/R)
                z=None
        wt=[sum(len(q)+(5 if q[-1] in '.!?' else 2 if q[-1]==',' else 0) for q in c) for c in ch];tot=sum(wt)-(5 if s[-1] in '.!?' else 0);t=0;st=[]
        for c,k in zip(ch,wt):
            u=t/tot*D[i];
            if st and prev in '.!?,' and sil:
                b=min(sil,key=lambda q:abs(q-u))
                if abs(b-u)<.5:u=b
            st.append(max(u,st[-1]+.25) if st else 0);t+=k;prev=c[-1][-1]
        nx=min([ST[j] for j in range(len(L)) if ST[j]>ST[i]+.05]+[DUR]);end=min(ST[i]+D[i]+.35,max(nx-.03,ST[i]+D[i]))
        for c,u,v in zip(ch,st,st[1:]+[end-ST[i]]):out.append((ST[i]+u,ST[i]+v,' '.join(c)))
    return out
def capload():
    o=[]
    for a,b,s in captions():
        l=textlayer([(s,600,88,(1,1,1),(1,.97,.86),(.13,.07,.16,1))])[480:660].copy();o.append((a,b,l))
    return o
def capdraw(im,t):
    for a,b,l in CP:
        if a<=t<b+.17:   # soft change, so no caption jumps
            q=io((t-a)/.2)*(1-io((t-b)/.17));k=.94+.06*eo((t-a)/.25);l=l if q>.99 else cv2.convertScaleAbs(l,alpha=q);over(im,l,A(540,CAPY-30,k,k,0,540,90))
def finish(im,t,warm=(1,1,1),leak=1):
    q=cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA);b=cv2.GaussianBlur(cv2.subtract(q,(178,178,178,0)),(0,0),14);im=cv2.add(im,cv2.resize(cv2.convertScaleAbs(b,alpha=.55),(W,H)))
    addspr(im,LEAK,1010,120,6.2,leak*(.34+.03*math.sin(t*.8)));return cv2.multiply(im,cv2.multiply(VG,tuple(warm)+(1,)),scale=1/255)
def run():
    global TX,CP
    m=sys.argv[1]
    if m=='build':build();print(DUR,[round(q,2) for q in ST]);[print(round(a,2),round(b,2),c) for a,b,c in captions()];return
    load();TX=texts();CP=capload()
    if m=='still':
        ts=[float(q) if q[0].isdigit() else eval(q) for q in sys.argv[3].split(',')];im=[cv2.resize(frame(int(q*F)),(432,768),interpolation=cv2.INTER_AREA) for q in ts];im+=[im[0]*0]*((-len(im))%6)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(im[i:i+6]) for i in range(0,len(im),6)]),[1,88])
    elif m=='full':cv2.imwrite(sys.argv[2],frame(int(float(sys.argv[3])*F)),[1,93])
    else:
        i=int(sys.argv[2]);h=N//2;rg=range(0,h) if i==0 else range(h,N)
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {F} -i - -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p t{i}.mp4'.split(),stdin=subprocess.PIPE)
        for n in rg:p.stdin.write(cv2.cvtColor(frame(n),cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close();assert p.wait()==0;os.rename(f't{i}.mp4',f's{i}.mp4')

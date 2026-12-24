import sys,math,json,os,subprocess,random
import numpy as np,cv2,soundfile as sf,cairocffi as C
cv2.setNumThreads(1)
W,H,F=1080,1920,30;R=44100;pi=math.pi
who='JZJZZJZJZZJZJZ';D=[len(sf.read(f'au/{i}.wav')[0])/R for i in range(14)]
# gap after each line (s) and shot starts
G=[.5,.35,.3,.35,.55,.5,.4,.4,2.6,.6,.5,1.9,.35,0];x=3.4;ST=[]
for i in range(14):
    ST.append(x);x+=D[i]+G[i]
FLOWERS=ST[8]+D[8]+.15;RUST=ST[9]+D[9]+.25
DUR=round((ST[13]+D[13]+2.6)*2)/2;N=int(DUR*F)
cl=lambda x:max(0.,min(1.,x))
io=lambda x:cl(x)**3*(cl(x)*(6*cl(x)-15)+10)
eo=lambda x:1-(1-cl(x))**3
def back(x):x=cl(x);return 1+2.3*(x-1)**3+1.3*(x-1)**2
def ramp(t,a,b,d=.4):return io((t-a)/d)*(1-io((t-b)/d))
ZIN=ST[1]-.55
hops=[ST[4]+q for q in(.0,.72,1.44)]
fx=[[ .6,'sparkle'],[ZIN+.05,'hop'],[ST[5]+1.2,'sparkle'],[FLOWERS,'sparkle'],[FLOWERS+.6,'sparkle'],[FLOWERS+1.2,'sparkle'],[RUST,'rustle'],[ST[10]+D[10],'rustle'],[ST[11]+D[11]+.1,'rustle'],[ST[11]+D[11]+.3,'hop'],[ST[13]+D[13],'sparkle']]+[[h,'hop'] for h in hops]+[[FLOWERS+.09*i,'pop'] for i in range(12)]
json.dump(dict(dur=DUR,st=ST,fx=fx,mystery=[RUST,ST[12]]),open('tl.json','w'))
# mouth openness: smoothed envelope
ENV={}
for q in 'ZJ':
    e=np.zeros(N+10)
    for i in range(14):
        if who[i]!=q:continue
        a=np.abs(sf.read(f'au/{i}.wav')[0])
        for n in range(N):
            s=int((n/F-ST[i])*R)
            if -1470<s<len(a):e[n]=max(e[n],min(1,a[max(0,s):s+1800].mean()*6.0))
    ENV[q]=np.convolve(np.pad(e,1,mode='edge'),[.22,.56,.22],'valid')
# ---------- sprites (premultiplied float->uint8)
def L(f):
    a=cv2.imread(f'sp/{f}.png',-1)
    if a.shape[2]==3:a=np.dstack([a,np.full(a.shape[:2],255,np.uint8)])
    a=a.astype(np.float32);a[...,:3]*=a[...,3:]/255;return a
def morph(A,B,k):
    """flow-based in-between of two premultiplied sprites"""
    g=lambda q:cv2.cvtColor(np.clip(q[...,:3]+ (255-q[...,3:])*.5,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY)
    d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);a,b=g(A),g(B);f=d.calc(a,b,None);r=d.calc(b,a,None);h,w=a.shape;X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32));out=[]
    f=cv2.GaussianBlur(f,(0,0),5);r=cv2.GaussianBlur(r,(0,0),5)
    for t in k:
        p=cv2.remap(A,X-t*f[...,0],Y-t*f[...,1],cv2.INTER_LINEAR,borderValue=(0,0,0,0));q=cv2.remap(B,X-(1-t)*r[...,0],Y-(1-t)*r[...,1],cv2.INTER_LINEAR,borderValue=(0,0,0,0));out.append(p*(1-t)+q*t)
    return out
def feather(h,w,x0,x1,y0,y1,f=16):
    m=np.zeros((h,w),np.float32);m[max(0,int(y0)+f):int(y1)-f,max(0,int(x0)+f):int(x1)-f]=1;return cv2.GaussianBlur(m,(0,0),f*.42)[...,None]
SUB=6
def build():
    """dense yaw tables: [state][yaw index]"""
    if os.path.exists('tab.npz') and '--re' not in sys.argv:return
    ZY=[-24,-16,-8,0,8,16,24];zt={};h,w=768,960
    base=[L(f'h_{a}') for a in ZY]
    states={'m0':base}
    for k in('m1','m2','m3','m4','e1','e2'):
        o=[]
        for a,b in zip(ZY,base):
            s=L(f'h_{a}_{k}');sh=.95*math.sin(math.radians(a));cx=w/2+sh*240
            if k[0]=='m':m=feather(h,w,cx-176,cx+176,(4.65-2.62)*240,(4.65-1.62)*240)
            else:m=feather(h,w,cx-222,cx+222,(4.65-3.36)*240,(4.65-2.44)*240)
            o.append(b*(1-m)+s*m)
        states[k]=o
    JY=[-36,-24,-12,0,12,24,36];js={k:[L(f'j_{a}_{k}') for a in JY] for k in('m0','m1','m2','m3','e1','e2')}
    res={}
    for n,st in(('z',states),('j',js)):
        for k,v in st.items():
            seq=[]
            for A,B in zip(v,v[1:]):seq+=[A]+morph(A,B,[i/SUB for i in range(1,SUB)])
            seq.append(v[-1]);res[n+k]=np.clip(np.array(seq),0,255).astype(np.uint8)
    np.savez('tab.npz',**res)
def load():
    global T_,BG,BD,UPA,FOA,JW,FL,BUSH,EARS,BGS
    z=np.load('tab.npz');T_={k:z[k] for k in z.files};u=lambda f:np.clip(L(f),0,255).astype(np.uint8)
    BD=u('z_body');UPA=u('z_up');FOA=u('z_fo');JW=[u(f'jw_{i}') for i in range(4)];FL=[u(f'p_f{i}') for i in range(6)];BUSH=u('p_bush');EARS=u('p_ears')
    BG={k:u('b_'+k) for k in('sky','mt','pines','ground','near','fg')};BG['sky']=cv2.resize(BG['sky'],None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)
    # soften the seam of the near-meadow strip
    BGS={k:cv2.GaussianBlur(v,(0,0),7) for k,v in BG.items()}
def over(dst,spr,M):
    """warp premultiplied sprite with 2x3 M and composite in its bounding box"""
    h,w=spr.shape[:2];p=M@np.array([[0,w,0,w],[0,0,h,h],[1,1,1,1]],float);x0,y0=np.floor(p.min(1)).astype(int)-1;x1,y1=np.ceil(p.max(1)).astype(int)+2
    x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
    if x1<=x0 or y1<=y0:return
    m=M.copy();m[0,2]-=x0;m[1,2]-=y0;s=cv2.warpAffine(spr,m,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR,borderValue=(0,0,0,0))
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
def table(p,yaw,mx,m,bl):
    lim=24 if p=='z' else 36;step=8 if p=='z' else 12;u=(max(-lim,min(lim,yaw))+lim)/step*SUB;i=int(u);f=u-i;n=len(T_[p+'m0'])
    def y(k):
        a=T_[p+k];return a[i] if f<.02 or i+1>=n else cv2.addWeighted(a[i],1-f,a[i+1],f,0)
    lv=[('m0',0),('m1',.22),('m2',.5),('m3',.8)]
    m=min(m,.8);j=next(q for q in range(3) if m<=lv[q+1][1]+1e-9);k=(m-lv[j][1])/(lv[j+1][1]-lv[j][1]);k=io((k-.2)/.6) if j==0 else k
    s=y(lv[j][0]) if k<.03 else cv2.addWeighted(y(lv[j][0]),1-k,y(lv[j+1][0]),k,0)
    if bl>.02:
        e=y('e1') if bl<=.5 else (y('e2') if bl>.97 else cv2.addWeighted(y('e1'),2-2*bl,y('e2'),2*bl-1,0));q=min(1,bl*2);cut=int(e.shape[0]*(.665 if p=='z' else .508));s=s.copy();s[:cut]=cv2.addWeighted(s[:cut],1-q,e[:cut],q,0)
    return s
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
    s=table('z',yaw,0,o*.86,blink(t,.4))
    # head sprite 960x768 centre z=3.05; pivot at neck z=2.0
    over(dst,s,mul(B,A(0,-1.98*240+nod-0*sq,1,1,hr,480,384+(3.05-1.98)*240)))
def jugnu(dst,cam,x,y,sc,t,n,yaw,tilt,gl):
    o=ENV['J'][n];B=mul(cam,A(x,y,sc,sc,tilt,0,0));p=B[:,2]
    c=B@np.array([0,250,1]);z=math.hypot(*B[:,0]);addspr(dst,GW,c[0],c[1],2.6*z*(1+.5*gl),.42+.08*math.sin(t*4)+.28*gl)
    f=1.5+1.5*math.sin(t*2*pi*7.3);i=int(min(2.999,f));k=f-i;w=cv2.addWeighted(JW[i],1-k,JW[i+1],k,0);w2=cv2.addWeighted(w,.6,JW[int(min(3,round(3-f)))],.4,0)
    over(dst,w2,mul(B,A(0,0,1,1,0,506,299)))
    over(dst,table('j',yaw,0,o*.95,blink(t,1.7,2.9)),mul(B,A(0,0,1,1,.03*math.sin(t*3),264,448+23)))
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
Y1,Y2=(1,.86,.25),(1,.55,.08);BL1,BL2=(.42,.72,1),(.16,.36,.9);OL=(.42,.17,.04,1)
def texts():
    return dict(title=textlayer([('Zuzu & Jugnu',400,142,Y1,Y2,OL),('Welcome to the',535,70,(1,1,1),(1,.93,.75),OL),('Magical Meadow',632,96,(1,1,1),(1,.9,.6),OL)]),
     z=textlayer([('Zuzu',395,170,Y1,Y2,OL)]),j=textlayer([('Jugnu',395,170,BL1,BL2,(.10,.10,.35,1))]),hello=textlayer([('Hello,',360,140,(1,1,1),(1,.9,.6),OL),('flowers!',505,150,(1,.55,.72),(.95,.25,.5),OL)]),
     wow=textlayer([('Wow!',420,210,Y1,Y2,OL)]),end=textlayer([('Next episode',300,76,(1,1,1),(1,.93,.75),OL),('The Lost',422,120,Y1,Y2,OL),('Baby Bunny',552,132,(1,.6,.75),(.95,.3,.52),OL)]))
def put(dst,l,k,a):
    if a<=.01 or k<=.01:return
    q=l if a>.99 else cv2.convertScaleAbs(l,alpha=a);over(dst,q,A(540,480,k,k,0,540,480))
# ---------- world: 1242x2208 plate centred; feet of Zuzu at ground z=0,y=0
GX,GY=540,1640          # screen point of world origin in the wide shot (set by plate geometry)
PPU=288
def shotcam(t):
    """smooth camera: (cx,cy,zoom) in wide-screen px"""
    K=[(0,540,930,1.0),(3.2,540,985,1.07),(ST[1]+.3,540,1010,1.10),(ST[2],520,1010,1.12),(ST[2]+D[2],530,1010,1.14),(ST[3]+.55,600,975,1.42),(ST[4]-.15,600,975,1.47),(ST[4]+.45,570,1030,1.08),(ST[5]-.3,560,1030,1.08),(ST[5]+.35,390,860,1.55),(ST[6]-.2,395,860,1.6),(ST[6]+.6,540,985,1.05),(ST[7],540,990,1.06),(ST[8],560,1000,1.14),(FLOWERS-.2,560,1000,1.18),(FLOWERS+.7,540,985,1.02),(ST[9],555,985,1.10),(RUST,560,985,1.16),(RUST+.8,585,1020,1.12),(ST[11],610,1030,1.14),(ST[11]+D[11]+.05,765,1190,1.42),(ST[12]-.2,770,1190,1.47),(ST[12]+.6,550,985,1.06),(DUR,540,960,1.0)]
    for a,b in zip(K,K[1:]):
        if t<=b[0]:
            u=io((t-a[0])/(b[0]-a[0]));return[a[i]*(1-u)+b[i]*u for i in(1,2,3)]
    return K[-1][1:]
def layer(dst,k,cx,cy,zm,par,extra=1.0,dx=0,dy=0,blur=False):
    im=(BGS if blur else BG)[k];h,w=im.shape[:2];z=1+(zm-1)*par;ex=540-(540+(cx-540)*par)*1.0
    s=z*extra*(1242/w if k!='sky' else 1.32*W/w)
    M=A(540-(cx-540)*par*z+dx,960-(cy-960)*par*z+dy,s,s,0,w/2,h/2)
    # never uncover plate edges
    hw,hh=w*s/2,h*s/2;x,y=M@np.array([w/2,h/2,1]);x=min(max(x,W-hw+1),hw-1);y=min(max(y,H-hh+1),hh-1);M=A(x,y,s,s,0,w/2,h/2)
    over(dst,im,M)
RN=random.Random(11);PT=[(RN.random(),RN.random(),RN.random(),RN.random()) for _ in range(46)]
FP=[]
for i in range(26):
    r=random.Random(i*7+1);xx=(i*0.618%1)*1240-80;yy=1560+r.random()*250;FP.append((yy,xx,i%6,.40+.30*(yy-1540)/250+r.random()*.08,r.random()))
FP.sort()
VX,VY=np.meshgrid(np.linspace(-1,1,W//4),np.linspace(-1,1,H//4));VG=cv2.resize(np.clip(1-.30*np.clip(np.hypot(VX*.8,VY*.78)-.45,0,1)**1.4,0,1).astype(np.float32),(W,H));VG=cv2.cvtColor((VG*255).astype(np.uint8),cv2.COLOR_GRAY2BGR)
def jpath(t):
    hx,hy=275+16*math.sin(t*1.5),900+20*math.sin(t*2.3)
    K=[(0,-260,820),(.8,170,900),(1.8,840,850),(2.8,560,1000),(ST[0]+D[0]+.1,520,1010),(ST[1]+.1,None,None),(DUR,None,None)]
    # closed spline-like easing
    P=[(a,hx if b is None else b,hy if c is None else c) for a,b,c in K]
    for i in range(len(P)-1):
        if t<=P[i+1][0]:
            p0=P[max(0,i-1)];p1,p2=P[i],P[i+1];p3=P[min(len(P)-1,i+2)];u=(t-p1[0])/(p2[0]-p1[0]);dt=p2[0]-p1[0];o=[]
            for q in(1,2):
                m1=(p2[q]-p0[q])/(p2[0]-p0[0]+1e-6)*dt if i>0 else (p2[q]-p1[q]);m2=(p3[q]-p1[q])/(p3[0]-p1[0]+1e-6)*dt if i+2<len(P)-1 else 0
                o.append((2*u**3-3*u*u+1)*p1[q]+(u**3-2*u*u+u)*m1+(3*u*u-2*u**3)*p2[q]+(u**3-u*u)*m2)
            return o
    return hx,hy
def yawmix(t,ks):
    v=ks[0][1]
    for a,b in ks[1:]:v+=(b-v)*io((t-a)/.45)
    return v
def frame(n):
    t=n/F;im=np.zeros((H,W,3),np.uint8);cx,cy,zm=shotcam(t);cl_=zm>1.3;d=(math.sin(t*.7)*3,math.sin(t*.9)*2)
    layer(im,'sky',cx,cy,zm,.12,dx=-t*2.4+60);layer(im,'mt',cx,cy,zm,.25);layer(im,'pines',cx,cy,zm,.55);layer(im,'ground',cx,cy,zm,1)
    cam=np.array([[zm,0,540-cx*zm],[0,zm,960-cy*zm]],float)
    # --- bush + bunny ears, behind the characters on the right
    bx,by,bs=1010,1555,1.02;sh=sum(math.sin((t-q)*36)*math.exp(-(t-q)*4)*(1 if t>q else 0) for q in(RUST,ST[10]+D[10],ST[11]+D[11]+.1))
    bk=1
    e0=ST[11]+D[11]+.25;up=back((t-e0)/.45)*(1-io((t-(ST[12]-.35))/.25)) if t>e0 else 0;up+=.62*eo((t-ST[13]-.2)/.5) if t>ST[13]+.2 else 0
    if up>.01:over(im,EARS,mul(cam,A(bx+12,by-120-up*325,bs*.62,bs*.62,.05*math.sin(t*5)*up,253,276)))
    over(im,BUSH,mul(cam,A(bx+sh*7,by,bs*(1+.02*sh),bs*(1-.02*sh),.012*sh,460,500)))
    # --- Zuzu
    zx,zy=600,1668;zs=.92*PPU/240*.80
    if t>ZIN:
        u=(t-ZIN)/.75;hy=0;sq=0;zx2=zx+(1-eo(u))*620
        def hop(q,h,d):
            nonlocal hy,sq
            v=(t-q)/d
            if 0<=v<1:hy-=h*4*v*(1-v);sq-=.06*math.sin(pi*v)
            if -.22<v<0:sq+=.08*math.sin(pi*(v+.22)/.22)
            if 1<=v<2.6:sq+=.17*math.exp(-(v-1)*4.2)*math.sin((v-1)*8)
        hop(ZIN,250,.72)
        for q in hops:hop(q,185,.5)
        hop(ST[9],140,.5);hop(ST[8]+D[8]*.55,40,.35)
        yw=yawmix(t,[(0,-16),(ST[1]+.1,-20),(ST[1]+1.3,6),(ST[2],-18),(ST[2]+1.5,0),(ST[5],-20),(ST[6]-.1,0),(ST[6]+.7,14),(ST[6]+1.4,-10),(ST[7],-18),(ST[8]-.1,0),(FLOWERS+.1,-14),(FLOWERS+.9,14),(ST[9]-.1,0),(RUST+.15,22),(ST[11]-.1,8),(e0-.1,20),(ST[12]+.1,-14),(ST[13]-.15,0)])
        wv=max(ramp(t,ST[3]+.45,ST[3]+2.0),ramp(t,ST[13]-.2,DUR+2));au=max(ramp(t,ST[9]-.1,ST[9]+D[9]+.2,.25),ramp(t,FLOWERS+.2,FLOWERS+1.6,.35)*.7)
        shd=1/(1-hy/260);S_=mul(cam,A(zx2,zy+4,1,1,0,0,0))
        zuzu(im,cam,zx2,zy+hy,zs,t,n,yw,wv,sq,.0,au)
    layer(im,'near',cx,cy,zm,1)
    # --- waking flowers
    if t>FLOWERS:
        for yy,xx,c,s,r in FP:
            q=t-FLOWERS-(.05+1.1*(xx+80)/1240*.8+.25*r)
            if q>0:
                k=back(q/.5)*s*.62;a=.10*math.sin(t*2.4+r*9);P_=mul(cam,A(xx,yy-60*back(q/.5),k,k*(.9),a,161,161));b=cam@np.array([xx,yy+30,1]);tp=P_@np.array([161,161,1])
                cv2.line(im,tuple(int(v) for v in b),tuple(int(v) for v in tp),(38,120,66),max(2,int(7*s*zm)),cv2.LINE_AA);g=math.exp(-q*1.6);over(im,FL[c],P_)
                addspr(im,GP,tp[0],tp[1],3.0*zm*s*2,.30*g+.05)
                for z in range(4):
                    qq=q-.1*z
                    if 0<qq<1.6:addspr(im,GP,tp[0]+math.sin(z*2.1+r*6+qq*2)*46*zm,tp[1]-(60+190*qq)*zm*.8,.42*(1-qq/1.6)+.05,.7*(1-qq/1.6))
    # --- Jugnu
    jx,jy=jpath(t);px,_=jpath(max(0,t-.05));vx=(jx-px)/.05;gl=ramp(t,ST[5]+.9,ST[5]+D[5]+.3,.35)+.6*ramp(t,FLOWERS,FLOWERS+1.5,.3)
    jy_=yawmix(t,[(0,24),(2.0,-10),(ST[0]-.2,0),(ST[1]-.2,28),(ST[2]+.1,26),(ST[2]+1.2,0),(ST[3]+.2,18),(ST[5]-.15,0),(ST[6],14),(ST[7]-.1,0),(ST[8],16),(ST[9]+.2,8),(RUST+.1,34),(ST[12]-.1,0)])
    for k in range(1,22):
        q=t-k*.035
        if q>0 and (abs(vx)>60 or t<4.2):
            x_,y_=jpath(q);p=cam@np.array([x_+10*math.sin(k*3.1),y_+130+k*4+8*math.cos(k*5),1]);addspr(im,GP,p[0],p[1],.5*(1-k/22)+.08,.75*(1-k/22))
    jugnu(im,cam,jx,jy,.56,t,n,jy_,max(-.3,min(.3,vx/1900)),gl)
    # --- foreground, floating light
    layer(im,'fg',cx,cy,zm,1.7,dx=d[0],dy=d[1]+max(0,zm-1.05)*520)
    for a,b,c,e in PT:
        x_=((a*1200+t*(10+26*c)+40*math.sin(t*.6+e*9))%1200)-60;y_=((b*2000-t*(16+30*e))%2000)-40;addspr(im,GP,x_,y_,(.16+.55*c**3)*(1.0),(.35+.4*e)*(.6+.4*math.sin(t*2+e*20)))
    # --- grade: bloom + warm sun leak + vignette
    q=cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA);b=cv2.GaussianBlur(cv2.subtract(q,(178,178,178,0)),(0,0),14);im=cv2.add(im,cv2.resize(cv2.convertScaleAbs(b,alpha=.55),(W,H)))
    addspr(im,LEAK,1010,120,6.2,.34+.03*math.sin(t*.8));im=cv2.multiply(im,VG,scale=1/255)
    # --- text
    def tx(k,a,b):
        if a<=t<b+.3:put(im,TX[k],.6+.4*back((t-a)/.45),eo((t-a)/.2)*(1-io((t-b)/.3)))
    tx('title',.5,ST[0]+D[0]-.1);tx('z',ST[3]+1.35,ST[4]-.1);tx('j',ST[5]+.5,ST[6]-.35);tx('hello',ST[8]+1.35,FLOWERS+.35);tx('wow',ST[9],ST[9]+D[9]);tx('end',ST[12]+1.3,DUR+9)
    fo=1-io((t-DUR+.4)/.4);fi=io(t/.35)
    return im if fo*fi>.99 else cv2.convertScaleAbs(im,alpha=fo*fi)
LEAK=glowspr(128,(70,130,190))
if __name__=='__main__':
    m=sys.argv[1]
    if m=='build':build();print(DUR,[round(q,2) for q in ST])
    elif m=='still':
        load();TX=texts();ts=[float(q) if q[0].isdigit() else eval(q) for q in sys.argv[3].split(',')];im=[cv2.resize(frame(int(q*F)),(432,768),interpolation=cv2.INTER_AREA) for q in ts];im+=[im[0]*0]*((-len(im))%5)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(im[i:i+5]) for i in range(0,len(im),5)]),[1,88])
    else:
        load();TX=texts();i=int(sys.argv[2]);h=N//2;rg=range(0,h) if i==0 else range(h,N)
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {F} -i - -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p t{i}.mp4'.split(),stdin=subprocess.PIPE)
        for n in rg:p.stdin.write(cv2.cvtColor(frame(n),cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close();assert p.wait()==0;os.rename(f't{i}.mp4',f's{i}.mp4')

CAST=('pa','du')
exec(open('eng.py').read())
exec(open('lines07.py').read())
captions.__defaults__=(20,)
NL=len(L);D=[len(sf.read(f'au/{i}.wav')[0])/R for i in range(NL)]
G={0:.95,1:.75,2:.90,3:2.55,4:2.45,5:2.65,6:.85,7:.65,8:.60,9:1.15,10:.75,11:1.15,12:1.25,13:2.1,14:.70,15:.65,16:1.9}
ST=[];x=.55
for i in range(NL):ST.append(x);x+=D[i]+G[i]
DUR=59.0;print('natural end',round(x,2)) if 'build' in sys.argv else 0;N=int(DUR*F)
E_=lambda i:ST[i]+D[i]
W1=E_(3)+.15;W2=E_(5)+.20                       # the two walks along the trail, four hops each
UP=ST[6]-.35                                       # the umbrella goes up
_a=np.abs(sf.read('au/12.wav')[0]);_e=np.convolve(_a,np.ones(1300)/1300,'same')>.02;_on=[i/R for i in range(1,len(_e)) if _e[i] and not _e[max(0,i-5000):i].any()]
_q=[q for q in _on if q>D[12]*.45];CT=[ST[12]+q for q in (_q if len(_q)==3 else [D[12]*.56,D[12]*.71,D[12]*.85])]
HB=ST[13]+.15                                      # happy birthday: confetti
QK=[E_(4)+1.15,E_(4)+1.42,UP-.85,E_(11)+.25,HB+1.0,HB+1.25,E_(16)+.25]
HP=lambda w,d=0:[w+d+.52*i for i in range(4)]
fx=[[.12,'pop'],[ST[2]-.1,'sparkle'],[ST[3]+.15,'pop'],[UP,'pop'],[UP+.45,'sparkle'],[UP+.9,'sparkle'],[UP-.95,'rustle'],[ST[5]+.05,'pop'],[ST[8]+.2,'pop'],[ST[9]+.1,'pop'],[HB,'sparkle'],[HB+.5,'sparkle'],[HB+1.1,'sparkle'],[ST[15]+.4,'sparkle'],[E_(16),'sparkle']]+[[q,'hop'] for q in [E_(2)+.2]+HP(W1)+HP(W2)]+[[q,'pop'] for q in CT]+[[q,'quack'] for q in QK]
json.dump(dict(dur=DUR,st=ST,fx=fx,mystery=[999,999],bpm=106,tr=2,lead=75,gain={},amb=[[0,DUR,'breeze'],[0,DUR,'birds']]),open('tl.json','w'))
envs()
for q in QK:
    for k in range(int(q*F),min(N,int(q*F)+7)):ENV['D'][k]=max(ENV['D'][k],.95*math.sin(pi*min(1,(k/F-q+.02)/.23))) if k/F-q<.21 else ENV['D'][k]
YE=((1,.86,.25),(1,.55,.08));OL=(.42,.17,.04,1);NV=(.10,.10,.35,1);WH=((1,1,1),(1,.93,.75));PK=((1,.72,.78),(.98,.32,.42));LB=((.75,.92,1),(.22,.60,1));DP=(.35,.04,.12,1)
CC=(540-245,540,540+245)
def texts():
    d=dict(title=textlayer([('Zuzu & Jugnu',250,84,*YE,NV),('The Missing',355,104,*WH,NV),('Birthday Cake',475,112,*PK,DP)]),
     duck=textlayer([('A DUCK!',340,180,*YE,OL)]),who=textlayer([('Who?',340,190,*LB,NV)]),
     hb=textlayer([('Happy Birthday,',330,118,*YE,OL),('Pashmi!',485,150,*PK,DP)]),
     end=textlayer([('Next episode',270,76,*WH,OL),('The Mystery of the',375,96,*LB,NV),('Singing River',505,126,*LB,NV)]),fact=panel())
    for i in range(3):
        a=textlayer([(str(i+1),435,230,*(LB,YE,PK)[i],(NV,OL,DP)[i])]);d['n%d'%i]=a
    return d
def rr_(c,x,y,w,h,r):c.new_sub_path();c.arc(x+w-r,y+r,r,-pi/2,0);c.arc(x+w-r,y+h-r,r,0,pi/2);c.arc(x+r,y+h-r,r,pi/2,pi);c.arc(x+r,y+r,r,pi,1.5*pi);c.close_path()
def ctx():a=np.zeros((H,W,4),np.uint8);return a,C.Context(C.ImageSurface.create_for_data(memoryview(a).cast('B'),C.FORMAT_ARGB32,W,H,W*4))
def tx_(c,s,x,y,sz,col):c.select_font_face('Comic Relief',0,1);c.set_font_size(sz);e=c.text_extents(s);c.move_to(x-e[4]/2,y);c.set_source_rgb(*col);c.show_text(s)
def panel():
    """two pictures: soft icing in the sun, firm icing in the shade"""
    global TINT
    a,c=ctx();im=np.zeros((H,W,3),np.uint8);im[:,:540]=(150,214,255);im[:,540:]=(240,214,170);im[520:,:540]=(110,215,190);im[520:,540:]=(120,170,95)
    over(im,SUNP,A(130,335,1,1,0,120,120));over(im,CSO,A(330,545,.45,.45,0,330,491))
    TINT=(.97,.90,.86);over(im,SHA,A(790,560,.62,.32,0,55,620));over(im,CAK,A(790,545,.36,.36,0,330,491));TINT=None;over(im,UMB,A(790,385,.46,.30,0,437,384))
    for x in(56,556):rr_(c,x,262,468,372,60)
    c.set_source_rgba(.13,.10,.35,.35);c.fill();b,e=ctx()
    for x in(56,556):rr_(e,x,250,468,372,60)
    e.set_source_rgb(1,1,1);e.fill();m=b[...,3:]/255.;a[:]=(a*(1-m)+np.dstack([im,np.full((H,W),255,np.uint8)])*m).clip(0,255).astype(np.uint8)
    for x,s,k in((56,'hot sun',(1,.60,.15)),(556,'cool shade',(.25,.62,1))):
        rr_(c,x,562,468,60,30);c.set_source_rgb(1,.985,.93);c.fill();rr_(c,x,250,468,372,60);c.set_line_width(12);c.set_source_rgb(*k);c.stroke();tx_(c,s,x+234,608,52,(.24,.18,.42))
    return a
def sunpic():
    a=np.zeros((240,240,4),np.uint8);c=C.Context(C.ImageSurface.create_for_data(memoryview(a).cast('B'),C.FORMAT_ARGB32,240,240,960));c.translate(120,120);c.set_line_cap(1);c.set_line_width(13);c.set_source_rgb(1,.68,.10)
    for i in range(12):q=i*pi/6;c.move_to(74*math.cos(q),74*math.sin(q));c.line_to(98*math.cos(q),98*math.sin(q))
    c.stroke();g=C.RadialGradient(-15,-18,5,0,0,62);g.add_color_stop_rgb(0,1,.95,.55);g.add_color_stop_rgb(1,1,.76,.12);c.arc(0,0,60,0,7);c.set_source(g);c.fill();return a
def earth():
    """bare path for crumbs and footprints, 1240 px long"""
    h,w=270,1240;y,x=np.mgrid[0:h,0:w].astype(np.float32);r=np.random.default_rng(5);n=lambda s:(lambda q:q/np.abs(q).max())(cv2.GaussianBlur(r.normal(size=(h,w)).astype(np.float32),(0,0),s));ex=np.maximum(np.abs(x-w/2)-(w/2-150),0)/118;e=np.hypot(ex,(y-h/2-9*np.sin(x/95))/88)+.13*n(20);m=np.clip((1-e)/.13,0,1);m=m*m*(3-2*m);t=1+.16*n(9)+.15*n(1.6)-.10*np.clip((e-.75)/.25,0,1)
    return np.dstack([np.array((70,118,172),np.float32)*t[...,None]*m[...,None],m*255]).clip(0,255).astype(np.uint8)
def bunting():
    """rope with flags between two poles, 1300 px wide"""
    w,h=1320,1120;a=np.zeros((h,w,4),np.uint8);c=C.Context(C.ImageSurface.create_for_data(memoryview(a).cast('B'),C.FORMAT_ARGB32,w,h,w*4));f=lambda x:60+150*(1-((x-660)/600)**2)
    for x in(60,1260):
        g=C.LinearGradient(x-13,0,x+13,0);g.add_color_stop_rgb(0,.93,.70,.42);g.add_color_stop_rgb(1,.60,.36,.17);c.set_source(g);rr_(c,x-13,40,26,1070,12);c.fill();c.arc(x,38,24,0,7);c.set_source_rgb(1,.80,.22);c.fill()
    K=((1,.42,.55),(1,.80,.20),(.30,.72,1),(.55,.82,.28),(.68,.50,.98))
    for i in range(11):
        x0=78+i*107;x1=x0+94;xm=(x0+x1)/2;c.move_to(x0,f(x0));c.line_to(x1,f(x1));c.line_to(xm+4,f(xm)+112);c.close_path();g=C.LinearGradient(x0,f(xm),x1,f(xm)+90);k=K[i%5];g.add_color_stop_rgb(0,*[min(1,q*1.12+.05) for q in k]);g.add_color_stop_rgb(1,*[q*.86 for q in k]);c.set_source(g);c.set_line_join(1);c.fill_preserve();c.set_line_width(6);c.stroke()
        c.arc(xm+1,f(xm)+36,13,0,7);c.set_source_rgba(1,1,1,.85);c.fill()
    c.set_line_width(8);c.set_source_rgb(.98,.95,.88);c.move_to(60,f(60))
    for x in range(60,1261,12):c.line_to(x,f(x))
    c.stroke();return a
def shadow():y,x=np.mgrid[-100:100,-300:300].astype(np.float32);m=np.clip(1.15-np.hypot(x/290,y/95),0,1);m=(m*m*(3-2*m)).clip(0,1);return np.dstack([np.zeros((200,600,3)),m*150]).astype(np.uint8)
_load=load
def load():
    global UMB,SHA,CAK,CSO,PLA,CRU,TAB,GIF_,PRI,STU,SUNP,EAR,BUN,SDW,WIDE,CONF
    _load();u=lambda f:np.clip(L_(f),0,255).astype(np.uint8);UMB,SHA,CAK,CSO,PLA,TAB,GIF_,PRI,STU=[u(f) for f in('p_umb','p_shaft','p_cake','p_soft','p_plate','p_table','p_gift','p_print','p_stump')];CRU=[u('p_crumb%d'%i) for i in range(3)]
    SUNP,EAR,BUN,SDW=sunpic(),earth(),bunting(),shadow()
    WIDE={k:np.hstack([v,v[:,::-1],v]) for k,v in BG.items()};CONF=[]
    x0,y0=1125-620+81,1668-135+144;q=1-EAR[...,3:]/255.;h_,w_=EAR.shape[:2]   # the path is part of the ground; no near flowers grow on it
    for k in('ground','near'):
        p=WIDE[k][y0:y0+h_,x0:x0+w_];p[:]=(p*q+(EAR if k=='ground' else 0)).clip(0,255).astype(np.uint8)
    for k in((110,90,255),(60,205,255),(255,190,80),(100,215,130),(250,130,175)):q=np.zeros((30,22,4),np.uint8);q[2:28,2:20]=k+(255,);CONF.append(q)
def wlayer(dst,k,cx,cy,zm,par,extra=1.0,dx=0,dy=0,pan=None):
    """like layer(), but the plate goes on to the right as mirrored copies, for a walk"""
    im=WIDE[k];h=im.shape[0];w=im.shape[1]//3;z=1+(zm-1)*par;s=z*extra*(1242/w if k!='sky' else 1.32*W/w);x=540-(cx-540)*(par if pan is None else pan)*z+dx;y=960-(cy-960)*par*z+dy;hw,hh=w*s/2,h*s/2;x=min(x,hw-1);y=min(max(y,H-hh+1),hh-1);over(dst,im,A(x,y,s,s,0,w/2,h/2))
MX,BX=1330,1830       # camera centres: footprints, umbrella
CAMK=[(0,545,1190,1.26),(E_(0),550,1180,1.20),(ST[1]+.7,620,1130,1.15),(E_(1),625,1130,1.17),(ST[2]+.7,540,975,1.0),(E_(2)-.05,540,975,1.0),(ST[3]+.75,735,1372,1.40),(W1+.05,755,1375,1.41),(W1+2.1,MX,1280,1.27),(ST[4]+.6,MX,1385,1.44),(E_(4)+2.2,MX+4,1405,1.50),(E_(5),MX+4,1400,1.48),
 (W2+2.2,BX,1000,1.04),(UP-.1,BX+10,1005,1.06),(UP+.8,BX+20,990,1.05),(E_(6),BX+30,1000,1.08),(ST[7]+.6,BX+150,1120,1.24),(E_(7),BX+155,1125,1.26),(ST[8]+.6,BX,985,1.02),(E_(9)+.3,BX,985,1.03),(ST[10]+.55,BX+60,1175,1.30),(E_(10),BX+65,1180,1.32),(ST[11]+.45,BX+130,1175,1.30),(E_(11)+.2,BX+130,1178,1.32),
 (ST[12]+1.05,BX+165,1215,1.52),(E_(12)+.1,BX+165,1212,1.56),(HB+.7,BX,975,1.0),(E_(14),BX,975,1.03),(ST[15]+.7,BX,960,1.0),(DUR,BX,960,1.04)]
def jug(t):
    q=keyp(t,[(0,860,880),(ST[1],880,880),(ST[2]-.1,560,860),(E_(2),560,860),(ST[3]+.8,790,1060),(W1+.2,790,1060),(W1+2.0,1450,1010),(ST[4]+.5,1510,1170),(E_(5),1505,1165),(W2+2.1,1665,850),(UP,1665,850),(UP+.6,1625,820),(E_(6),1625,820),(ST[7]+.6,1715,900),(E_(7),1715,900),(ST[8]+.6,1625,830),(E_(9),1625,830),(ST[10]+.5,1705,900),(E_(11),1705,900),(ST[12]+1.0,1740,1040),(HB-.1,1740,1040),(HB+.7,1620,830),(DUR,1625,840)]);return q[0]+13*math.sin(t*1.5),q[1]+14*math.sin(t*2.3)
def walk(t,w,x0,x1,h):
    """four hops from x0 to x1: (x, height, squash)"""
    y=s=0;x=x0
    for q in HP(w):a,b=hop(t,q,h,.46);y+=a;s+=b;x+=(x1-x0)/4*cl((t-q)/.46)
    return x,y,s
def bounce(t,ks,h,d=.4):
    y=s=0
    for q in ks:a,b=hop(t,q,h,d);y+=a;s+=b
    return y,s
UX,UB=1995,1585     # umbrella centre, ground line under it
CR=random.Random(9);CP_=[(CR.uniform(-40,1120),CR.uniform(0,1),CR.uniform(170,330),CR.random()*6.3,CR.uniform(1.5,4),CR.randrange(5)) for _ in range(64)]
def frame(n):
    global TINT
    t=n/F;im=np.zeros((H,W,3),np.uint8);cx,cy,zm=keyp(t,CAMK);d=(math.sin(t*.7)*3,math.sin(t*.9)*2)
    for k,p,x_ in(('sky',.12,-t*2.4+30),('mt',.25,0),('pines',.55,0),('ground',1,0)):wlayer(im,k,cx,cy,zm,p,dx=x_,pan=.055 if k=='mt' else None)
    cam=np.array([[zm,0,540-cx*zm],[0,zm,960-cy*zm]],float);bye=ramp(t,ST[16]-.15,DUR+3,.35);vis=lambda x,r:abs(x-cx)<540/zm+r
    joy=ramp(t,HB,HB+1.7,.3)
    # ---- party place: flags, table, empty plate, present
    if vis(560,760):
        over(im,BUN,mul(cam,A(560,1010,1,1,0,660,560)));over(im,SDW,mul(cam,A(660,1545,1.15,.6,0,300,100)));over(im,TAB,mul(cam,A(660,1545,.74,.74,0,470,438)));over(im,PLA,mul(cam,A(660,1310,.60,.60,0,330,135)));over(im,SDW,mul(cam,A(985,1520,.34,.3,0,300,100)));over(im,GIF_,mul(cam,A(985,1525,.56,.56,0,180,360)))
    # ---- umbrella place
    up=back((t-UP)/.7);wb=sum(math.sin((t-q)*26)*math.exp(-(t-q)*3.5) if t>q else 0 for q in(UP-.95,UP-.35,UP+.05));sh=io((t-UP)/.7)
    if vis(UX,520):
        over(im,SDW,mul(cam,A(UX+15,UB+15,1.28,.9,0,300,100)))
        ly=UB-125-440*up;ln=(UB-ly+10)
        TINT=(.98,.93,.90)
        over(im,SHA,mul(cam,A(UX-5,ly-60,.95,(ln+50)/610,0,55,20)))
        st_=[ST[7]+.05,ST[11]+.05,HB+.05,HB+.5,E_(16)+.1];hy_,hs_=bounce(t,[UP+.55,UP+1.0]+st_,48);dj=ramp(t,UP+.1,UP+1.3,.3)
        dw=max(.2+dj*(1.5+.5*math.sin(t*12)),.2+joy*(1.6+.5*math.sin(t*11)),.2+bye*(1.9+.4*math.sin(t*9)));dx_=2205-22*io((t-ST[10])/.5)
        duck(im,cam,dx_,UB+22+hy_,.50,t,n,yawmix(t,[(0,-6),(UP+.9,-14),(ST[7]-.1,-6),(ST[10]-.1,-16),(ST[11]+.8,-14),(HB,0),(ST[15],-12),(ST[16]-.1,0)]),.2+.55*(dw-.2),dw,hs_,0,max(ramp(t,E_(6)-.05,ST[7]-.1,.2),ramp(t,E_(10)-.2,ST[11]-.15,.2),ramp(t,HB+.3,HB+1.4,.2)),low=.32*(1-sh))
        TINT=(.98,.95,.93)
        over(im,STU,mul(cam,A(UX,UB+12,.50,.46,0,310,345)));over(im,CAK,mul(cam,A(UX,UB-80,.47,.47,0,330,491)));TINT=None
        for i,q in enumerate(CT):   # the star on each candle lights up as it is counted
            p=cam@np.array([UX+(i-1)*50,UB-80-(371-(5 if i==1 else 0))*.47,1]);addspr(im,GP,p[0],p[1],2.1*zm*.6,.9*io((t-q)/.25)*(1-.45*io((t-q-.6)/.8))*(.85+.15*math.sin(t*5+i)))
        over(im,UMB,mul(cam,A(UX+4*wb,ly,.86,.86,.035*wb+.015*math.sin(t*1.7)*sh,437,384)))
    # ---- earth and footprints
    def trail():
        if vis(MX,420):
            for i,(X,Y) in enumerate(((1130,1700),(1225,1650),(1325,1702),(1425,1652),(1525,1698))):
                k=.34*(1+.10*sum(math.sin(pi*cl((t-ST[4]-.25-.16*i-q)/.35)) for q in(0,1.7)));M=np.array([[1,0,X],[0,.62,Y]],float);over(im,PRI,mul(cam,mul(M,A(0,0,k,k,pi/2+(-.12,.12)[i%2],170,150))))
        for i,(X,Y,s) in enumerate(((660,1690,.62),(800,1672,.66),(930,1700,.58),(1040,1668,.52),(1640,1675,.55))):
            if vis(X,120):k=1+.16*math.sin(pi*cl((t-ST[3]-.25-.14*i)/.4));over(im,CRU[i%3],mul(cam,A(X,Y,s*k,s*k,0,280,178)))
    # ---- Zuzu
    x1,y1,s1=walk(t,W1,480,1020,95);x1-=255*(1-cl((t-E_(2)-.2)/.5));y0_,s0_=hop(t,E_(2)+.2,80,.5);y1+=y0_;s1+=s0_;x2,y2,s2=walk(t,W2,0,455,95);hb,hs=bounce(t,[ST[2]+.05,ST[5]+.02,UP+.35,UP+.85,HB+.1,HB+.55,ST[14]+.05,E_(16)-.05],62,.42)
    w12=max(ramp(t,W1-.1,W1+2.05,.3),ramp(t,W2-.1,W2+2.05,.3))
    yw=yawmix(t,[(0,20),(.75,4),(ST[1]-.1,20),(ST[2]+.2,16),(ST[3]-.1,0),(ST[3]+.7,20),(ST[4]+.2,18),(E_(4)+.2,0),(ST[5]+.8,16),(UP-.9,18),(ST[8]-.1,14),(ST[10],18),(ST[12]-.15,0),(ST[12]+.9,18),(HB,14),(ST[14]-.1,0),(ST[16],14)])
    zuzu(im,cam,x1+x2,1645+y1+y2+hb,.78,t,n,yw,ramp(t,ST[16]-.2,DUR+3),s1+s2+hs,0,max(ramp(t,.35,1.5,.3)*.45,ramp(t,ST[3]+.3,E_(3),.3)*.45,ramp(t,UP+.2,UP+1.4,.3)*.8,joy))
    # ---- Pashmi
    px,p1,q1=walk(t,W1+.14,905,1258,80);p2x,p2,q2=walk(t,W2+.14,0,500,80);ph,ps=bounce(t,[ST[1]+.05,UP+.3,UP+.75,ST[10]+.05,HB,HB+.45,HB+.9,E_(16)+.05],55,.4);sad=ramp(t,ST[0],ST[2]+.5,.5)
    py=1668-52*io((t-W1)/1.8)+52*io((t-W2)/1.8);wv=max(joy,bye);clap=ramp(t,UP+.2,UP+1.6,.3);ta=ramp(t,ST[10]+.1,E_(10),.3)
    lk=[(0,-12),(ST[1]-.15,0),(E_(1),-14),(ST[2]+1.0,-14),(W1,14),(ST[4]+.2,4),(ST[4]+.9,12),(E_(4)+.5,0),(W2,14),(UP+1.2,14),(ST[8]-.1,-8),(ST[10]-.15,15),(E_(11),14),(ST[12]+.3,12),(HB,0),(ST[15],-10),(ST[16]-.15,0)]
    bunny(im,cam,'pa',px+p2x,py+p1+p2+ph,.53,t,n,yawmix(t,lk),.25+wv*(1.9+.35*math.sin(t*9)),.25+max(wv*(1.9+.35*math.sin(t*9+1)),clap*1.7,ta*.8),q1+q2+ps,0,18*w12,18*w12,.13+.30*sad,.13+.30*sad,2.2,max(ramp(t,UP+.8,UP+1.9,.2),ramp(t,E_(10)+.02,ST[11]-.1,.2),ramp(t,E_(13)-.1,ST[14]-.1,.25)))
    wlayer(im,'near',cx,cy,zm,1);trail()
    # ---- Jugnu
    jx,jy=jug(t);qx,_=jug(max(0,t-.05));vx=(jx-qx)/.05
    for k in range(1,18):
        if t-k*.035>0 and abs(vx)>40:
            x_,y_=jug(t-k*.035);p=cam@np.array([x_+10*math.sin(k*3.1),y_+130+k*4+8*math.cos(k*5),1]);addspr(im,GP,p[0],p[1],.5*(1-k/18)+.08,.75*(1-k/18)*min(1,(abs(vx)-40)/80))
    jugnu(im,cam,jx,jy,.44,t,n,yawmix(t,[(0,-24),(ST[1],-16),(ST[2]-.1,16),(ST[3],-8),(W1,24),(ST[4]-.1,0),(ST[4]+.8,-14),(W2,24),(ST[8]-.15,0),(ST[9]+.4,16),(ST[10],18),(HB,0),(ST[15]-.1,-14),(ST[16]-.1,0)]),max(-.25,min(.25,vx/1900)),.4*ramp(t,ST[2],E_(2),.3)+.4*joy)
    wlayer(im,'fg',cx,cy,zm,1.7,dx=d[0],dy=d[1]+max(0,zm-1.02)*560)
    u=(t-UP-.15)/1.5
    if 0<u<1:
        p=cam@np.array([UX,1330,1])
        for z in range(20):an=z*2*pi/20+.4*u;r=(140+260*eo(u))*zm*(.8+.3*((z*.618)%1));addspr(im,GP,p[0]+r*math.cos(an),p[1]+r*math.sin(an)*.9,(.35+.35*((z*.37)%1))*zm*.8,.95*(1-io((u-.4)/.6)))
    for a,b,c,e in PT:
        x_=((a*1200+t*(10+26*c)+40*math.sin(t*.6+e*9))%1200)-60;y_=((b*2000-t*(16+30*e))%2000)-40;addspr(im,GP,x_,y_,.16+.5*c**3,(.35+.4*e)*(.6+.4*math.sin(t*2+e*20)))
    if HB-.1<t<HB+9:   # confetti
        for a,b,c,e,f,k in CP_:
            y_=-60-b*650+(t-HB)*c*1.25
            if -50<y_<1500:q=1-io((y_-1100)/380);M=A(a+34*math.sin(t*f*.6+e),y_,1.05*math.cos(t*f+e),1.05,t*f*.5+e,11,15);over(im,CONF[k] if q>.99 else cv2.convertScaleAbs(CONF[k],alpha=q),M)
    im=finish(im,t)
    def tx(k,a,b):
        if a<=t<b+.3:put(im,TX[k],.6+.4*back((t-a)/.45),eo((t-a)/.2)*(1-io((t-b)/.3)))
    tx('title',ST[2]-.15,E_(2)+.25);tx('who',ST[4]+.35,ST[5]-.3);tx('duck',ST[5]+.85,E_(5)+.55);tx('fact',ST[8]+.15,E_(9)+.55);tx('hb',HB,ST[14]-.35);tx('end',ST[15]+.55,DUR+9)
    for i in range(3):
        a=CT[i];b=HB-.35
        if a<=t<b+.25:k=.5+.5*back((t-a)/.35);al=eo((t-a)/.12)*(1-io((t-b)/.25));l=TX['n%d'%i];over(im,l if al>.99 else cv2.convertScaleAbs(l,alpha=al),A(CC[i],360,k,k,0,540,360))
    capdraw(im,t)
    fo=1-io((t-DUR+.35)/.35);return im if fo>.99 else cv2.convertScaleAbs(im,alpha=fo)
if __name__=='__main__':run()

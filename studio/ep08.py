CAST=('pa','ma')
exec(open('eng.py').read())
exec(open('lines08.py').read())
captions.__defaults__=(20,)
NL=len(L);D=[len(sf.read(f'au/{i}.wav')[0])/R for i in range(NL)]
G={0:.75,1:.55,2:1.55,3:.45,4:1.75,5:1.65,6:1.45,7:1.75,8:.95,9:.75,10:7.0,11:.55,12:2.5,13:.55,14:.65,15:.45,16:1.2}
ST=[];x=.55
for i in range(NL):ST.append(x);x+=D[i]+G[i]
DUR=59.5;print('natural end',round(x,2)) if 'build' in sys.argv else 0;N=int(DUR*F)
E_=lambda i:ST[i]+D[i]
# ---------- the three music makers: events (time, which, strength)
RN_=(-5,0,4,9)                                     # reed pitches, long = low
SN_=(0,4,7)                                        # stone pitches
TS=E_(10)+.45;B_=.50                               # the river song: 12 beats
SEV=[(.06,1),(.30,2)]+[(E_(2)+.55+.27*i,(0,2,1)[i]) for i in range(3)]+[(E_(4)+.30+.42*i,(0,1,2)[i]) for i in range(3)]+[(TS+B_*b,k) for b,k in((0,0),(1,1),(2,0),(3,2),(4,0),(5,1),(6,0),(7,2),(8,0),(9,1),(10,0),(11,0))]
REV=[(E_(5)+.10+.26*i,(0,1,2,3)[i],.42) for i in range(4)]+[(E_(6)+.08,0,1.05),(E_(7)+.08,3,.80)]+[(TS+B_*b,k,d*B_) for b,k,d in((0,1,.9),(1,2,.9),(2,3,1.6),(4,2,.9),(5,1,.9),(6,0,1.6),(8,1,.9),(9,2,.9),(10,1,1.9))]
PEV=[E_(0)+.12,E_(7)+1.32,E_(8)+.22,ST[9]+D[9]+.12,E_(12)+.18,E_(12)+.85]+[TS+B_*b for b in(1.5,3.5,5.5,7.5,9.5,11)]   # moment when a drop reaches the water
fx=[[ST[0]+.05,'sparkle'],[ST[9]+.05,'pop'],[ST[12]+.30,'pop'],[ST[13]+.1,'sparkle'],[ST[15]+.35,'sparkle'],[E_(16),'sparkle'],[TS+B_*12.1,'sparkle']]+[[ST[14]+q,'pop'] for q in(.05,.72,1.10)]
fx+=[[a,'stone%d'%SN_[k]] for a,k in SEV]+[[a,'reed_%d_%.2f'%(RN_[k],d)] for a,k,d in REV]+[[a,'plink'+('2' if i%2 else '')] for i,a in enumerate(PEV)]+[[TS+B_*b,'clap_'] for b in(1,3,5,7,9)]
json.dump(dict(dur=DUR,st=ST,fx=fx,mystery=[999,999],bpm=100,tr=3,lead=73,gain={},solo=[[TS-.55,TS+B_*13]],amb=[[0,DUR,'stream'],[0,DUR,'birds']]),open('tl.json','w'))
envs()
YE=((1,.86,.25),(1,.55,.08));OL=(.42,.17,.04,1);NV=(.10,.10,.35,1);WH=((1,1,1),(1,.93,.75));LB=((.75,.92,1),(.22,.60,1));GN=((.86,1,.45),(.42,.80,.16));DG=(.08,.26,.08,1);PU=((.90,.80,1),(.58,.42,.95))
CARDX=(200,540,880)
def texts():
    return dict(title=textlayer([('Zuzu & Jugnu',215,80,*YE,NV),('The Singing River',330,112,*LB,NV)]),tap=textlayer([('Tap, tap, tap!',225,140,*PU,NV)]),
     low=textlayer([('LOW',330,170,*GN,DG)]),high=textlayer([('HIGH',300,150,*YE,OL)]),who=textlayer([('Who?',270,170,*LB,NV)]),
     song=textlayer([('River Song',290,140,*LB,NV)]),end=textlayer([('Next episode',235,76,*WH,OL),('The Great Balloon',345,106,*LB,NV),('Adventure',480,136,*YE,OL)]))
def ctx(w,h):a=np.zeros((h,w,4),np.uint8);return a,C.Context(C.ImageSurface.create_for_data(memoryview(a).cast('B'),C.FORMAT_ARGB32,w,h,w*4))
def rr_(c,x,y,w,h,r):c.new_sub_path();c.arc(x+w-r,y+r,r,-pi/2,0);c.arc(x+w-r,y+h-r,r,0,pi/2);c.arc(x+r,y+h-r,r,pi/2,pi);c.arc(x+r,y+r,r,pi,1.5*pi);c.close_path()
def notespr(k,col):
    """a music note, single or double"""
    a,c=ctx(120,130);c.set_line_join(1);c.set_line_cap(1)
    def shape():
        c.new_path()
        for x in((38,88) if k else (48,)):c.save();c.translate(x-10,104);c.rotate(-.35);c.scale(1,.74);c.new_sub_path();c.arc(0,0,17,0,7);c.close_path();c.restore();c.rectangle(x+1,30-(x*.10 if k else 0)+8,8,68)
        if k:c.move_to(39,30);c.line_to(97,20);c.line_to(97,40);c.line_to(39,50);c.close_path()
        else:c.move_to(49,30);c.curve_to(62,48,86,48,80,76);c.curve_to(76,60,64,58,49,58);c.close_path()
    shape();c.set_source_rgba(.10,.10,.32,.95);c.set_line_width(13);c.stroke_preserve();c.set_source_rgb(1,1,1);c.set_line_width(5);c.fill();shape();c.set_source_rgb(*col);c.fill();return a
def cards():
    o=[]
    for col,name in(((.62,.52,.95),'stones'),((.50,.80,.20),'reeds'),((.25,.66,1),'water drop')):
        a,c=ctx(330,360);rr_(c,22,26,290,310,52);c.set_source_rgba(.10,.10,.30,.35);c.fill();rr_(c,18,16,290,310,52);g=C.LinearGradient(0,16,0,326);g.add_color_stop_rgb(0,1,1,.97);g.add_color_stop_rgb(1,.84,.94,1);c.set_source(g);c.fill_preserve();c.set_line_width(13);c.set_source_rgb(*col);c.stroke()
        c.select_font_face('Comic Relief',0,1);c.set_font_size(46);e=c.text_extents(name);c.move_to(163-e[4]/2,298);c.set_source_rgb(.20,.16,.42);c.show_text(name)
        def pt(s,M):h,w=s.shape[:2];q=cv2.warpAffine(s,M,(330,360),flags=cv2.INTER_AREA).astype(float);a[:]=(a*(1-q[...,3:]/255)+q).clip(0,255)
        if name=='stones':pt(STO[1],A(118,172,.36,.36,0,250,170));pt(STO[2],A(212,182,.40,.40,.1,250,170))
        elif name=='reeds':
            for i,x in enumerate((92,142,192,240)):pt(REE[i],A(x,250,.34,.34,0,180,REB[i]))
        else:pt(DRO,A(163,146,.98,.98,0,75,110))
        o.append(a)
    return o
def shadow():y,x=np.mgrid[-100:100,-300:300].astype(np.float32);m=np.clip(1.15-np.hypot(x/290,y/95),0,1);m=(m*m*(3-2*m)).clip(0,1);return np.dstack([np.zeros((200,600,3)),m*130]).astype(np.uint8)
# ---------- the river
YB,YE_=1540,1850                                   # far and near edge of the water (world px)
bank=lambda x:7*np.sin(x/83.)+5*np.sin(x/37.+1)+3*np.sin(x/17.+2)
def noisetex(seed,s):
    r=np.random.default_rng(seed);z=np.zeros((512,512),np.float32)
    for q,a in((s,1.),(s/2.2,.45)):
        f=np.fft.fftfreq(512)[:,None]**2+np.fft.fftfreq(512)[None]**2;g=np.real(np.fft.ifft2(np.fft.fft2(r.normal(size=(512,512)))*np.exp(-2*(pi*q)**2*f)));z+=a*(g/g.std()).astype(np.float32)
    return (z/z.std()).astype(np.float32)
NA,NB=noisetex(3,9),noisetex(8,14)
def river(im,cam,t,zm):
    """animated water: reflection of the scene, colour by depth, moving light, foam at the bank"""
    y0=int(max(0,cam[1,2]+(YB-22)*zm));y1=int(min(H,cam[1,2]+(YE_+40)*zm))
    if y1-y0<8:return
    xs=np.arange(0,W,2,np.float32);ys=np.arange(y0,y1,2,np.float32);X,Y=np.meshgrid(xs,ys);wx=(X-cam[0,2])/zm;wy=(Y-cam[1,2])/zm;d=np.clip((wy-YB)/(YE_-YB),0,1);p=.55+.75*d     # perspective: waves get larger towards us
    s=lambda T,u,v:cv2.remap(T,np.mod(u,512).astype(np.float32),np.mod(v,512).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    v=(np.log(p)*620).astype(np.float32);u=(wx-540)/p*.62
    h=s(NA,u-t*46,v*1.5+6*np.sin(t*.5))+s(NB,u*.8-t*27+90,v*1.25-t*5)
    # reflection
    sy=(cam[1,2]+(2*YB-wy-6)*zm-0)+h*5*zm*d;sx=X+h*(3+11*d)*zm;ref=cv2.remap(im,sx.astype(np.float32),np.clip(sy,0,H-1).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32);ref=cv2.GaussianBlur(ref,(0,0),2.2)
    c0,c1=np.array((226,196,96),np.float32),np.array((205,142,40),np.float32);D3=d[...,None];col=c0*(1-D3)+c1*D3
    o=col*(.60+.10*D3)+ref*(.40-.10*D3)+(h*7)[...,None]
    g=np.clip((h-1.75)/.9,0,1);g=g*g*(3-2*g);o+=(g*105)[...,None]*np.array((1,1,.95),np.float32)
    e=wy-YB-bank(wx)-2.2*np.sin(t*1.7+wx/46);fo=np.exp(-((e-9-3*h)/7)**2)*.62+np.exp(-((e-34-7*h-5*np.sin(t*1.1+wx/70))/6)**2)*.20;o=o*(1-fo[...,None])+250*fo[...,None]
    m=np.clip(e/3.5+.5,0,1);w,h_=W,y1-y0;o=cv2.resize(o,(w,h_),interpolation=cv2.INTER_LINEAR);m=cv2.resize(m,(w,h_))[...,None];r=im[y0:y1];r[:]=(r*(1-m)+o*m).clip(0,255).astype(np.uint8)
def rings(im,cam,x,y,t,evs,r0=95,al=.75,per=1.25,n=2):
    """round waves on the water after each event"""
    for q in evs:
        for j in range(n):
            u=(t-q-.17*j)/per
            if 0<u<1:
                p=cam@np.array([x,y,1]);z=cam[0,0];rx=(14+r0*eo(u))*z;o=im.copy() if False else None;X0,X1,Y0,Y1=int(max(0,p[0]-rx-9)),int(min(W,p[0]+rx+9)),int(max(0,p[1]-rx*.32-9)),int(min(H,p[1]+rx*.32+9))
                if X1-X0<3 or Y1-Y0<3:continue
                roi=im[Y0:Y1,X0:X1];o=roi.copy();cv2.ellipse(o,(int((p[0]-X0)*16),int((p[1]-Y0)*16)),(int(rx*16),int(rx*.30*16)),0,0,360,(255,252,240),max(2,int(6*z*(1-u))),cv2.LINE_AA,4);k=al*(1-io(u));cv2.addWeighted(o,k,roi,1-k,0,roi)
_load=load
def load():
    global STO,REE,REB,SPO,DRO,SDW,NOT,CAR,STX
    _load();u=lambda f:np.clip(L_(f),0,255).astype(np.uint8);STO=[u(f'p_st{i}') for i in range(4)];REE=[u(f'p_rd{i}') for i in range(4)];REB=[int(np.argwhere(a[...,3]>128).max(0)[0])-14 for a in REE];SPO,DRO=u('p_spout'),u('p_drop');SDW=shadow()
    NOT=[[notespr(k,c) for k in(0,1)] for c in((.72,.58,1),(.62,.90,.25),(.35,.78,1))];CAR=cards()
    # damp earth along the far bank, painted into the ground plate (plate = world + (81,144))
    g=BG['ground'];y,x=np.mgrid[1470:1580,0:1242].astype(np.float32);wx=x-81;e=(y+0-144)*0+(y-144)-(YB+bank(wx))+0;r=np.random.default_rng(2);nz=cv2.GaussianBlur(r.normal(size=e.shape).astype(np.float32),(0,0),5);nz/=nz.std()
    y,x=np.mgrid[YB+144-60:YB+144+40,0:1242].astype(np.float32);e=(y-144)-(YB+bank(x-81));nz=nz[:100];m=np.clip((e+26+5*nz)/9,0,1);m=(m*m*(3-2*m))[...,None];col=np.array((58,98,142),np.float32)*(1+.10*nz[...,None]-.010*np.clip(e+20,0,30)[...,None]);p=g[YB+84:YB+184];p[...,:3]=(p[...,:3]*(1-m)+col*m).clip(0,255)
CAMK=[(0,545,1190,1.18),(E_(0),540,1165,1.13),(ST[1]+.5,505,1205,1.24),(E_(1),505,1205,1.26),(ST[2]+.6,560,1112,1.10),(E_(2)-.1,560,1112,1.12),(E_(2)+.55,390,1385,1.42),(E_(3),392,1385,1.46),(ST[4]+.6,435,1290,1.24),(E_(4)+1.4,435,1292,1.26),(ST[5]+.5,540,1150,1.10),(E_(5)-.25,550,1160,1.12),(E_(5)+.45,735,1240,1.30),(E_(7)+.5,740,1238,1.34),(E_(7)+1.2,640,1345,1.50),(E_(8),640,1345,1.52),(ST[9]+.5,665,1215,1.24),(E_(9)+.3,665,1215,1.26),(ST[10]+.55,540,1100,1.03),(TS,540,1100,1.0),(TS+B_*12,540,1100,1.04),(ST[11]+.45,620,1170,1.24),(E_(11),620,1170,1.26),(ST[12]+.5,520,1100,1.08),(E_(14),525,1100,1.10),(ST[15]+.55,540,1100,1.0),(DUR,540,1100,1.04)]
def jug(t):
    q=keyp(t,[(0,900,1010),(ST[0]+.9,885,960),(E_(1),885,960),(ST[2]+.8,425,900),(E_(2),425,900),(E_(4)+1.5,425,900),(ST[5]+.7,940,960),(E_(5),950,1000),(E_(5)+.6,965,1060),(E_(7)+.6,965,1070),(E_(7)+1.3,918,1080),(E_(8),918,1080),(ST[9]+.5,945,1110),(E_(9)+.4,945,1110),(ST[10]+.6,900,960),(DUR,900,980)]);return q[0]+13*math.sin(t*1.5),q[1]+14*math.sin(t*2.3)
def bounce(t,ks,h,d=.4):
    y=s=0
    for q in ks:a,b=hop(t,q,h,d);y+=a;s+=b
    return y,s
SX=((112,1668,.44),(286,1690,.44),(428,1660,.42));RX=(806,868,930,990);RY=1612;LX,LY,LS=491,1590,.42;TX_,TY=LX+(613-87)*LS,1662
DT=.46                                             # fall time of a drop
def lens(im,t,a,b):
    """a round window that shows the drop and the tiny air bubble below the water"""
    k=back((t-a)/.45)*(1-io((t-b)/.3))
    if k<.02 or t<a:return
    S_=520;p=np.zeros((S_,S_,3),np.uint8);p[:]=(250,226,170);v=(t-a-.35)/2.6;y,x=np.mgrid[0:S_,0:S_].astype(np.float32);dip=sum(26*math.exp(-max(0,(t-q))*3.2)*np.cos((np.abs(x-260))/34-(t-q)*9)*np.exp(-((x-260)/150)**2) for q in[a+.95] if t>q)+3*np.sin(x/50+t*2);m=np.clip((y-215-dip)/3+.5,0,1)[...,None];d=((y-215)/300)[...,None];p=(p*(1-m)+(np.array((235,190,80))*(1-d)+np.array((190,115,30))*d)*m);sf_=np.exp(-((y-218-dip)/5)**2)[...,None]*.7;p=(p*(1-sf_)+255*sf_).clip(0,255).astype(np.uint8)
    q=np.zeros((H,W,3),np.uint8);q[:S_,:S_]=p;f=(t-a-.30)/.62
    if 0<f<1:over(q,DRO,A(260,-60+270*f*f,.85,.85,0,75,150))
    bt=t-a-1.05
    if bt>0:
        by=215+112*eo(bt/.6);r=(34+5*math.sin(bt*22)*math.exp(-bt*.9))*back(bt/.25)
        for j in range(3):   # sound rings
            w=((bt-.25)*.9+j/3)%1
            if bt>.25+j*.33:o=q[:S_,:S_].copy();cv2.circle(o,(260,int(by)),int(44+150*w),(255,255,255),7,cv2.LINE_AA);k2=.6*(1-w);cv2.addWeighted(o,k2,q[:S_,:S_],1-k2,0,q[:S_,:S_])
        o=q[:S_,:S_].copy();cv2.circle(o,(260*16,int(by*16)),int(r*16),(255,246,214),-1,cv2.LINE_AA,4);cv2.addWeighted(o,.72,q[:S_,:S_],.28,0,q[:S_,:S_]);cv2.circle(q,(260*16,int(by*16)),int(r*16),(255,255,255),5,cv2.LINE_AA,4);cv2.circle(q,(248,int(by-12)),8,(255,255,255),-1,cv2.LINE_AA)
    al=np.clip(246-np.hypot(x-260,y-260),0,1);rim=np.clip(1.5-np.abs(np.hypot(x-260,y-260)-240)/7,0,1)[...,None];c=q[:S_,:S_]*(1-rim)+np.array((255,200,90))*rim;spr=np.dstack([c*al[...,None],al*255]).astype(np.uint8);over(im,spr,A(330,365,k,k,0,260,260))
def frame(n):
    global TINT
    t=n/F;im=np.zeros((H,W,3),np.uint8);cx,cy,zm=keyp(t,CAMK);d=(math.sin(t*.7)*3,math.sin(t*.9)*2)
    layer(im,'sky',cx,cy,zm,.12,dx=-t*2.4+50);layer(im,'mt',cx,cy,zm,.25);layer(im,'pines',cx,cy,zm,.55);layer(im,'ground',cx,cy,zm,1)
    cam=np.array([[zm,0,540-cx*zm],[0,zm,960-cy*zm]],float);bye=ramp(t,ST[16]-.15,DUR+3,.35);TE=TS+B_*12;joy=ramp(t,TS-.1,TE,.3);bt=[TS+B_*b for b in range(0,12)]
    tap=sum(ramp(t,E_(4)+.30+.42*i-.12,E_(4)+.30+.42*i+.02,.12) for i in range(3));cl_=.5+.5*math.cos((t-TS)/B_*2*pi)
    for x_,y_,s_ in((185,1512,.72),(430,1516,.42),(665,1510,.60)):over(im,SDW,mul(cam,A(x_,y_,s_,.28,0,300,100)))
    # ---- Mama, Pashmi, Zuzu
    hy,hs=bounce(t,bt[1::2]+[ST[11]+.05,E_(16)+.02],42)
    bunny(im,cam,'ma',665,1505+hy,.68,t,n,yawmix(t,[(0,-8),(ST[1],-14),(ST[2]-.1,0),(ST[2]+1.0,-14),(E_(2)+.3,-16),(ST[5]+.5,14),(ST[6]-.1,0),(ST[6]+1.0,12),(ST[7]-.05,0),(ST[7]+1.0,14),(E_(7)+.7,-6),(ST[9],12),(ST[10],-12),(TS,0),(ST[11]-.1,0),(ST[12],-14),(ST[13]-.1,-14),(ST[14],-10),(ST[15],12),(ST[16]-.1,0)]),.25+joy*(.9+.7*cl_)+bye*(1.9+.3*math.sin(t*8)),.25+joy*(.9+.7*cl_)+ramp(t,ST[6]+.2,E_(6)+.9,.35)*1.1+ramp(t,ST[7]+.2,E_(7)+.5,.35)*1.1,hs,.05*math.sin((t-TS)/B_*pi)*joy,20*ramp(t,E_(5),E_(7)+.8,.4),20*ramp(t,E_(5),E_(7)+.8,.4),.14,.14,1.1,max(ramp(t,E_(6)+.15,E_(6)+1.1,.2),ramp(t,TS+B_*4,TS+B_*7,.3),ramp(t,E_(11)+.05,ST[12]-.05,.2)))
    hy,hs=bounce(t,bt[1::2]+[ST[4]+.05,ST[10]+.05,E_(16)-.0]+[E_(4)+.30+.42*i for i in range(3)],52,.4)
    zuzu(im,cam,190,1510+hy,.72,t,n,yawmix(t,[(0,16),(.6,0),(ST[1],16),(E_(2)+.3,20),(ST[4]-.1,0),(ST[5]+.05,0),(ST[5]+1.0,20),(E_(5),22),(ST[10]-.1,0),(ST[11],18),(ST[12]-.1,0),(E_(12)-.1,16),(ST[14]-.1,0),(ST[15],18),(ST[16]-.1,0)]),ramp(t,ST[16]-.2,DUR+3),hs,.05*math.sin((t-TS)/B_*pi)*joy,max(joy*(.45+.35*cl_),tap*.5,ramp(t,.4,1.7,.3)*.4))
    hy,hs=bounce(t,bt[0::2]+[ST[1]+.05,ST[13]+.02,ST[13]+.5,E_(16)-.05]+[E_(4)+.30+.42*i for i in range(3)],50,.38)
    eR=62*ramp(t,.1,ST[1]-.2,.3)+62*ramp(t,E_(5)-.2,E_(7)+.7,.35)+50*ramp(t,E_(12)-.1,ST[13]-.1,.3)
    bunny(im,cam,'pa',430,1512+hy,.50,t,n,yawmix(t,[(0,10),(ST[1]-.1,0),(ST[2]-.05,14),(E_(2)+.3,-12),(ST[4],-14),(E_(4),0),(ST[5]+.4,14),(E_(7)+.9,12),(ST[8]+1.0,0),(ST[9],14),(ST[10],-12),(TS,0),(ST[11],14),(ST[12],-13),(E_(12),10),(ST[13]-.1,0),(ST[14],-12),(ST[15],14),(ST[16]-.15,0)]),.25+joy*(1.2+.7*cl_)+tap*.9+bye*(1.9+.35*math.sin(t*9)),.25+joy*(1.2+.7*cl_)+tap*.9+bye*(1.9+.35*math.sin(t*9+1)),hs,-.05*math.sin((t-TS)/B_*pi)*joy,0,eR,.13,.13,2.2,max(ramp(t,E_(4)+.2,E_(4)+1.4,.2),ramp(t,TS+B_*8,TS+B_*11,.3),ramp(t,E_(13)+.03,ST[14]-.02,.2)))
    # ---- the river and what stands in it
    river(im,cam,t,zm)
    wind=ramp(t,ST[5]+.6,E_(7)+.9,.6)+.35+joy*.3
    sw=[.018*math.sin(t*1.9+i*.8)*(1+1.4*wind)+.012*wind for i in range(4)];gl=[0,0,0,0]
    for a,k,d_ in REV:gl[k]=max(gl[k],ramp(t,a,a+d_-.12,.14))
    for i,x_ in enumerate(RX):over(im,cv2.convertScaleAbs(REE[i],alpha=.26),mul(cam,A(x_,RY+4,.60,-.34,-sw[i]+.02*math.sin(t*3+i),180,REB[i])))
    for i,x_ in enumerate(RX):
        k=1+.07*gl[i]*math.sin(t*34)*.5+.05*gl[i]
        if gl[i]>.02:p=cam@np.array([x_,RY-(REB[i]-55)*.6,1]);addspr(im,GP,p[0],p[1],4.2*zm*.6,.75*gl[i])
        over(im,REE[i],mul(cam,A(x_,RY,.60*k,.60*k,sw[i]+.03*gl[i]*math.sin(t*30),180,REB[i])))
    for i,x_ in enumerate(RX):rings(im,cam,x_,RY-2,t,[q for q in(math.floor((t+i*.37)/1.5)*1.5-i*.37,)],30,.55,1.5,1)
    # leaf with drops
    lw=sum(math.sin((t-q+DT)*17)*math.exp(-(t-q+DT)*3.5) for q in PEV if t>q-DT)
    rings(im,cam,TX_,TY,t,PEV,100,.85);over(im,SPO,mul(cam,A(LX,LY,LS,LS,.012*math.sin(t*1.6)+.022*lw,87,548)));rings(im,cam,LX,LY+4,t,[math.floor(t/1.7)*1.7],34,.5,1.7,1)
    top=LY-(548-262)*LS+8
    for q in PEV:
        u=(t-q+DT)/DT;g_=io((t-q+DT+.55)/.55)
        if u<0 and g_>0:over(im,DRO,mul(cam,A(TX_-2,top+3*lw,.30*g_,.30*g_,0,75,12)))
        elif 0<=u<1:over(im,DRO,mul(cam,A(TX_-2,top+(TY-30-top)*u*u,.30,.30+.05*u,0,75,12)))
        v=(t-q)/.5
        if 0<v<1:   # little splash
            for j in range(5):a_=-pi/2+(j-2)*.42;over(im,DRO,mul(cam,A(TX_+math.cos(a_)*95*v,TY-10+math.sin(a_)*105*v+120*v*v,.13*(1-v*.6),.13*(1-v*.6),0,75,105)))
    # stones
    for i,(x_,y_,s_) in enumerate(SX):
        ev=[a for a,k in SEV if k==i];w=sum(math.sin((t-a)*30)*math.exp(-(t-a)*7) for a in ev if t>a);b_=sum(-26*math.sin(pi*cl((t-a+.0)/.22)) for a in ev)
        over(im,SDW,mul(cam,A(x_,y_+14,.36*s_/.44,.22,0,300,100)));rings(im,cam,x_,y_+10,t,ev,130,.8);rings(im,cam,x_,y_+10,t,[math.floor((t+i*.5)/1.9)*1.9-i*.5],86,.45,1.9,1);over(im,STO[i],mul(cam,A(x_,y_+b_,s_*(1+.03*w),s_*(1-.03*w),.05*w+.012*math.sin(t*1.8+i),250,285)))
    # the small stone, carried by the water, that knocks against the big ones
    kx=205+7*math.sin(t*1.3);kk=sum((-1 if k==0 else 1)*24*math.exp(-((t-a)/.07)**2) for a,k in SEV);over(im,STO[3],mul(cam,A(kx+kk,1716+3*math.sin(t*2.2),.52,.52,.10*math.sin(t*1.7)+.006*kk,250,205)))
    layer(im,'near',cx,cy,zm,1,dy=150*zm)
    # ---- wind over the reeds
    wq=ramp(t,ST[5]+.7,E_(7)+.7,.5)
    if wq>.02:
        o=im.copy()
        for j in range(4):
            u=((t*.42+j*.27)%1.0);a=math.sin(pi*u);X=np.linspace(0,1,34);px=560+(X*260+u*520);yb=1225+j*62+(j%2)*22;py=yb+16*np.sin(X*7+t*2+j);P=np.stack([px*zm+cam[0,2],py*zm+cam[1,2]],1)
            q=im.copy() if False else o
            for a_,b_,s_ in zip(P,P[1:],X):cv2.line(q,(int(a_[0]*8),int(a_[1]*8)),(int(b_[0]*8),int(b_[1]*8)),(255,255,255),max(1,int(9*zm*a*math.sin(pi*min(1,s_+.03)))),cv2.LINE_AA,3)
        cv2.addWeighted(o,.55*wq,im,1-.55*wq,0,im)
    # ---- Jugnu
    jx,jy=jug(t);jy+=-22*abs(math.sin((t-TS)/B_*pi))*joy;qx,_=jug(max(0,t-.05));vx=(jug(t)[0]-qx)/.05
    for k in range(1,18):
        if t-k*.035>0 and abs(vx)>40:
            x_,y_=jug(t-k*.035);p=cam@np.array([x_+10*math.sin(k*3.1),y_+130+k*4+8*math.cos(k*5),1]);addspr(im,GP,p[0],p[1],.5*(1-k/18)+.08,.75*(1-k/18)*min(1,(abs(vx)-40)/80))
    jugnu(im,cam,jx,jy,.42,t,n,yawmix(t,[(0,-20),(ST[1],-16),(ST[2],16),(E_(2)+.3,-14),(ST[3]-.1,0),(ST[3]+1.4,-16),(ST[5],-10),(E_(5),-18),(E_(7)+.8,-20),(ST[9]-.1,0),(E_(9),-16),(TS,0),(ST[11],-18),(ST[12],-14),(ST[15]-.1,0)]),max(-.25,min(.25,vx/1900)),.4*joy)
    # ---- music notes rise from whatever plays
    for m_,evs in enumerate(([(a,SX[k][0],SX[k][1]-120) for a,k in SEV],[(a,RX[k],RY-(REB[k]-55)*.6-30) for a,k,d_ in REV],[(a,TX_,TY-70) for a in PEV])):
        for j,(a,x_,y_) in enumerate(evs):
            u=(t-a)/2.0
            if 0<u<1:k_=(.62 if zm>1.2 else .74)*back(u/.16);q=1-io((u-.55)/.45);s=NOT[m_][j%2];over(im,s if q>.99 else cv2.convertScaleAbs(s,alpha=q),mul(cam,A(x_+34*math.sin(u*5+j*1.9)+(j%3-1)*26,y_-300*eo(u*.8),k_,k_,.18*math.sin(t*3+j),60,65)))
    layer(im,'fg',cx,cy,zm,1.7,dx=d[0],dy=d[1]+130+max(0,zm-1.02)*560)
    for a,b,c,e in PT:
        x_=((a*1200+t*(10+26*c)+40*math.sin(t*.6+e*9))%1200)-60;y_=((b*2000-t*(16+30*e))%2000)-40;addspr(im,GP,x_,y_,.16+.5*c**3,(.35+.4*e)*(.6+.4*math.sin(t*2+e*20)))
    im=finish(im,t)
    def tx(k,a,b):
        if a<=t<b+.3:put(im,TX[k],.6+.4*back((t-a)/.45),eo((t-a)/.2)*(1-io((t-b)/.3)))
    tx('title',ST[2]-.05,E_(2)+.15);tx('tap',E_(4)+.15,ST[5]-.3);tx('low',ST[6]+.9,ST[7]-.25);tx('high',ST[7]+.9,E_(7)+.95);tx('end',ST[15]+.35,DUR+9)
    lens(im,t,ST[9]-.05,E_(9)+.45)
    for i in range(3):   # picture cards: the guessing game, then the recap
        a0=ST[12]+.30+.12*i;b0=ST[14]-.45
        if a0<=t<b0+.3:
            win=io((t-ST[13]-.15)/.35);k=back((t-a0)/.45)*(1+(.10*win+.03*math.sin(t*9)*win if i==2 else -.10*win));al=(1-io((t-b0)/.3))*(1 if i==2 else 1-.45*win);s=CAR[i];over(im,s if al>.99 else cv2.convertScaleAbs(s,alpha=al),A(CARDX[i],330,k,k,.02*math.sin(t*2+i),163,171))
            if i==2 and win>.02:addspr(im,GP,CARDX[2],330,5.4,.28*win*(1-io((t-b0)/.3)))
        a1=ST[14]+(.05,.72,1.10)[i];b1=ST[15]-.1
        if a1<=t<b1+.3:k=back((t-a1)/.4);al=1-io((t-b1)/.3);s=CAR[i];over(im,s if al>.99 else cv2.convertScaleAbs(s,alpha=al),A(CARDX[i],330,k,k,.02*math.sin(t*2+i),163,171))
    capdraw(im,t)
    fo=1-io((t-DUR+.35)/.35);return im if fo>.99 else cv2.convertScaleAbs(im,alpha=fo)
if __name__=='__main__':run()

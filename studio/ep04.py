CAST=('pa',)
exec(open('eng.py').read())
exec(open('lines04.py').read())
NL=len(L);D=[len(sf.read(f'au/{i}.wav')[0])/R for i in range(NL)]
QS=(2,4,6,8,10,12);AN=[q+1 for q in QS]   # questions and answers for the six colours
G={0:.5,1:.9,13:1.65,14:.95,15:.7,16:.75,17:.45,18:1.5}  # seconds after each line
for q in QS:G[q]=.85;G.setdefault(q+1,1.0)
ST=[];x=.3
for i in range(NL):ST.append(x);x+=D[i]+G[i]
DUR=59.0;print('natural end',round(x,2)) if 'build' in sys.argv else 0;N=int(DUR*F)
E_=lambda i:ST[i]+D[i]
LA=[E_(a)-.30 for a in AN];FLY=.75;SW=[q+FLY-.05 for q in LA];SWD=1.15   # a drop of colour leaves the object, flies to the top, then the band fills
RC=[ST[14]+D[14]*f for f in(.02,.13,.30,.48,.64,.78)]
CP_=ST[5]-.15;FL_=ST[13]-.05
fx=[[ST[1]+.2,'pop'],[CP_,'hop'],[FL_,'pop'],[ST[8]-.1,'sparkle'],[ST[14]-.7,'sparkle'],[E_(14)+.1,'sparkle'],[ST[15],'pop'],[ST[16]-.1,'pop'],[E_(18),'sparkle']]+[[q,'pop'] for q in LA]+[[q,'sparkle'] for q in SW]+[[q,'pop'] for q in RC]
json.dump(dict(dur=DUR,st=ST,fx=fx,mystery=[999,999],bpm=108,tr=2,lead=12,gain={}),open('tl.json','w'))
envs()
YE=((1,.86,.25),(1,.55,.08));OL=(.42,.17,.04,1);NV=(.10,.10,.35,1);WH=((1,1,1),(1,.93,.75));LB=((.80,.90,1),(.42,.62,1))
CN=['Red','Orange','Yellow','Green','Blue','Purple'];RGB=[(238,48,62),(255,138,28),(255,216,40),(66,192,76),(44,138,255),(156,82,240)]
def texts():
    d=dict(title=textlayer([('Zuzu & Jugnu',250,84,*YE,NV),('The Rainbow Adventure',352,86,*WH,NV)]),all=textlayer([('6 colours!',400,150,*YE,NV)]),
     end=textlayer([('Next episode',270,76,*WH,OL),('Where Did the',385,112,*YE,OL),('Little Duck Go?',505,120,(.55,.95,.95),(.08,.58,.72),(.02,.2,.28,1))]))
    for n,c in zip(CN,RGB):t_=tuple(min(1,q/255*.55+.45) for q in c);d[n]=textlayer([(n+'!',360,190,t_,tuple(q/255 for q in c),(.13,.07,.20,1))])
    d['pa']=panel(0);d['pb']=panel(1);return d
_y,_x=np.mgrid[-70:70,-200:200].astype(np.float32);_q=np.hypot(_x/175,(_y+6*np.sin(_x/17))/52);_a=np.clip((1-_q)*9,0,1)[...,None]
SOIL=np.dstack([np.array([34,66,108.])*(1.18-.5*(_y[...,None]+70)/140+.10*np.sin(_x*.21+_y*.33)[...,None])*_a,255*_a]).clip(0,255).astype(np.uint8)   # small mound that hides where the carrot goes into the ground
# ---------- the rainbow: six bands, empty (white mist) or full, filled from the top down both sides
BW,BH,RO,WB=1080,640,500,38
yy,xx=np.mgrid[0:BH,0:BW].astype(np.float32);xx-=540;yy=600-yy;rr=np.hypot(xx,yy);TH=np.degrees(np.arctan2(np.abs(xx),yy));qb=(RO-rr)/WB;BI=np.clip(np.floor(qb),0,5).astype(int)
ed=np.clip((RO-rr)/3,0,1)*np.clip((rr-(RO-6*WB))/3,0,1)*np.clip((yy+30)/190,0,1);fr=qb-np.floor(qb)
_c=np.zeros((BH,BW,3),np.float32);C6=np.array([c[::-1] for c in RGB],np.float32)
_u=np.clip((qb%1-.5)/1,-.5,.5);_c=C6[BI]*(1.05-.16*np.abs(fr-.35)[...,None])+18*np.exp(-((fr-.28)/.12)**2)[...,None]
FULL=np.dstack([np.clip(_c,0,255),np.full((BH,BW),255,np.float32)])*(ed*.93)[...,None]
EMP=np.dstack([np.full((BH,BW),q,np.float32) for q in(238,230,222,255)])*(ed*np.where(BI%2==0,.60,.42))[...,None]
def bow(s,gl):
    """s: sweep in degrees per band, gl: extra light per band"""
    k=np.clip((np.array(s,np.float32)[BI]-TH)/5,0,1)[...,None];o=EMP*(1-k)+FULL*k
    if max(gl)>.01:g=np.array(gl,np.float32)[BI][...,None]*k;o[...,:3]+=(o[...,3:]-o[...,:3])*g*.62
    return np.clip(o,0,255).astype(np.uint8)
def panel(kind):
    a=np.zeros((H,W,4),np.uint8);c=C.Context(C.ImageSurface.create_for_data(memoryview(a).cast('B'),C.FORMAT_ARGB32,W,H,W*4))
    def rr_(x,y,w,h,r):c.new_sub_path();c.arc(x+w-r,y+r,r,-pi/2,0);c.arc(x+w-r,y+h-r,r,0,pi/2);c.arc(x+r,y+h-r,r,pi/2,pi);c.arc(x+r,y+r,r,pi,1.5*pi);c.close_path()
    rr_(56,262,968,372,64);c.set_source_rgba(.13,.10,.35,.35);c.fill();rr_(56,250,968,372,64);c.set_source_rgb(1,.985,.93);c.fill_preserve();c.set_line_width(12);c.set_source_rgb(1,.70,.18);c.stroke()
    def tx(s,x,y,sz,col):c.select_font_face('Comic Relief',0,1);c.set_font_size(sz);e=c.text_extents(s);c.move_to(x-e[4]/2,y);c.set_source_rgb(*col);c.show_text(s)
    def sun(x,y,r):
        for i in range(12):q=i*pi/6;c.move_to(x+math.cos(q)*r*1.22,y+math.sin(q)*r*1.22);c.line_to(x+math.cos(q)*r*1.55,y+math.sin(q)*r*1.55);c.set_line_cap(1);c.set_line_width(r*.2);c.set_source_rgb(1,.72,.12);c.stroke()
        g=C.RadialGradient(x-r*.3,y-r*.3,r*.1,x,y,r);g.add_color_stop_rgb(0,1,.93,.45);g.add_color_stop_rgb(1,1,.74,.10);c.arc(x,y,r,0,2*pi);c.set_source(g);c.fill()
    def cloud(x,y):
        c.set_source_rgb(.62,.72,.86)
        for dx,dy,r in((-58,8,38),(-18,-20,52),(38,-8,46),(70,14,30)):c.arc(x+dx,y+dy,r,0,2*pi);c.fill()
        c.rectangle(x-60,y+8,130,38);c.fill()
        for i in range(4):
            u,v=x-56+i*40,y+66+(i%2)*22;c.move_to(u+6,v-14);c.curve_to(u+20,v+8,u+14,v+22,u,v+22);c.curve_to(u-14,v+22,u-14,v+6,u+6,v-14);c.set_source_rgb(.22,.55,1);c.fill()
    def arch(x,y,r):
        for i,q in enumerate(RGB):c.set_line_cap(0);c.arc(x,y,r-i*r*.085,pi,2*pi);c.set_line_width(r*.09);c.set_source_rgb(*[k/255 for k in q]);c.stroke()
    def arrow(x,y):c.set_line_cap(1);c.set_line_join(1);c.set_line_width(14);c.set_source_rgb(.42,.36,.62);c.move_to(x-34,y);c.line_to(x+30,y);c.move_to(x+8,y-22);c.line_to(x+32,y);c.line_to(x+8,y+22);c.stroke()
    K=(.24,.18,.42)
    if kind==0:
        sun(214,410,62);cloud(536,392);arch(872,470,104);tx('+',374,440,96,K);tx('=',706,440,96,K);tx('sunshine',214,584,50,K);tx('rain',540,584,50,K);tx('rainbow',866,584,50,K)
    else:
        sun(200,410,62);arch(880,470,104);arrow(346,415);arrow(706,415);tx('Sun',200,584,50,K);tx('you',530,584,50,K);tx('rainbow',872,584,50,K)
        h=np.clip(L_('h_24'),0,255).astype(np.uint8)
        s=cv2.resize(h,None,fx=.36,fy=.36,interpolation=cv2.INTER_AREA);y0,x0=405-s.shape[0]//2,530-s.shape[1]//2;r=a[y0:y0+s.shape[0],x0:x0+s.shape[1]];k=s[...,3:]/255.;r[:]=(r*(1-k)+s).clip(0,255).astype(np.uint8)
    return a
CAMK=[(0,470,985,1.16),(2.2,480,975,1.13),(ST[1]+.5,540,960,1.0),(E_(1),540,960,1.02),(ST[2]+.9,540,965,1.0),
 (ST[3]+.25,400,1215,1.42),(E_(3)-.2,395,1210,1.46),(LA[0]+.8,540,960,1.0),(ST[4]+.7,540,970,1.02),
 (ST[5]+.2,615,1290,1.52),(E_(5)-.2,610,1292,1.56),(LA[1]+.8,540,960,1.0),(ST[6]+.6,540,955,1.03),
 (ST[7]+.25,545,880,1.30),(E_(7)-.2,545,880,1.34),(LA[2]+.8,540,960,1.0),(ST[8]+.8,540,960,1.0),
 (ST[9]+.4,560,1090,1.26),(E_(9)-.2,560,1095,1.30),(LA[3]+.8,540,960,1.0),(ST[10]+.8,540,960,1.0),
 (ST[11]+.3,520,990,1.20),(E_(11)-.2,520,985,1.24),(LA[4]+.8,540,960,1.0),(ST[12]+.9,540,970,1.03),
 (ST[13]+.35,680,1225,1.42),(E_(13)-.2,675,1222,1.46),(LA[5]+.8,540,960,1.0),(ST[14]+.3,540,950,1.0),(E_(14),540,950,1.05),(ST[15]+.5,540,960,1.0),(E_(16),540,960,1.03),(ST[17]+.6,540,960,1.0),(DUR,540,960,1.05)]
JX,JY=560,815
def jug(t):
    q=keyp(t,[(0,640,800),(1.6,640,800),(ST[1]+.4,JX,JY),(ST[2]+.6,620,860),(ST[3]+.1,640,1010),(LA[0]-.1,640,1010),(ST[4]-.1,600,850),(ST[4]+.6,600,850),(ST[5]-.1,655,1030),(LA[1]-.1,655,1030),(ST[6]-.4,600,850),(ST[6]+.2,JX,JY),(E_(7),JX,JY),(ST[8]-.2,JX+20,JY),(ST[8]+.9,690,850),(E_(9),700,860),(ST[10]+.2,650,840),(ST[11]-.2,690,830),(E_(11)+.3,690,830),(ST[12]-.1,JX,JY),(E_(12),JX,JY),(ST[13]+.3,600,1000),(LA[5]-.1,600,1000),(LA[5]+.9,JX,JY),(ST[15]-.1,JX,JY),(ST[15]+.6,JX,850),(E_(16),JX,850),(ST[17]+.6,JX,JY),(DUR,JX,JY)]);return q[0]+13*math.sin(t*1.5),q[1]+15*math.sin(t*2.3)
def leaf(t):
    """x, y, angle: swings down like a pendulum"""
    q=keyp(t,[(ST[8]-.45,760,330),(ST[8]+1.1,520,700),(ST[9]-.1,560,960),(ST[9]+.8,555,1085),(LA[3]+.2,585,1130),(LA[3]+1.9,430,1700),(DUR,430,1700)]);l=io((t-LA[3]-1.2)/.7)
    return q[0]+60*math.sin((t-ST[8])*2.6)*(1-l),q[1],(.55*math.sin((t-ST[8])*2.6+.9))*(1-l)+1.35*l,l
def fly(t):
    q=keyp(t,[(ST[10]-.7,-140,1010),(ST[10]+.5,210,700),(ST[10]+1.3,560,1060),(E_(11),560,1080),(LA[4]+1.0,590,1100),(ST[12]+.6,590,1100),(ST[13]+.2,800,420),(LA[5]+.6,860,560),(ST[14]+.3,930,900),(E_(16),930,900),(ST[17]+.8,950,890),(DUR,930,900)]);return q[0]+20*math.sin(t*2.1),q[1]+22*math.sin(t*2.9)
RR=random.Random(5);RD=[(RR.random(),RR.random(),RR.random()) for _ in range(120)]
def frame(n):
    global TINT
    if 'CAR' not in globals():
        for k,f in(('CAR','p_carrot'),('LEAF','p_leaf'),('WING','p_wing'),('BF','p_bfly'),('PUR','p_purple')):globals()[k]=np.clip(L_(f),0,255).astype(np.uint8)
    t=n/F;im=np.zeros((H,W,3),np.uint8);cx,cy,zm=keyp(t,CAMK);d=(math.sin(t*.7)*3,math.sin(t*.9)*2)
    br=.30*io((t-E_(1)+.6)/2.5)+sum(io((t-q)/SWD) for q in SW)*.7/6;dk=1-br;bt=(1-.12*dk,1-.21*dk,1-.27*dk);ct=(1-.03*dk,1-.09*dk,1-.12*dk)
    TINT=bt;layer(im,'sky',cx,cy,zm,.12,dx=-t*2.4+60);layer(im,'mt',cx,cy,zm,.25);TINT=None
    # ---- rainbow
    s=[118*io((t-q)/SWD) if t>q else 0 for q in SW];gl=[.9*math.exp(-max(0,t-q-SWD)*2.2)*io((t-q)/.4) if t>q else 0 for q in SW]
    for i,q in enumerate(RC):
        if t>q-.05:gl[i]=max(gl[i],ramp(t,q-.05,q+.30,.14))
    zz=1+(zm-1)*.35;MB=A(540-(cx-540)*.35*zz,960+(1010-cy)*.35*zz+(1010-960)*(1-.35)*zz,zz,zz,0,540,600);over(im,bow(s,gl),MB)
    ap=lambda i,an:MB@np.array([540+math.sin(an)*(RO-(i+.5)*WB),600-math.cos(an)*(RO-(i+.5)*WB),1])
    for i,q in enumerate(SW):
        if 0<t-q<SWD:
            an=math.radians(min(118*io((t-q)/SWD),97));al=1-io((t-q-SWD*.62)/(SWD*.38))
            for f in(-1,1):p=ap(i,f*an);addspr(im,GP,p[0],p[1],2.2*zz,.9*al)
    TINT=bt;layer(im,'pines',cx,cy,zm,.55);layer(im,'ground',cx,cy,zm,1);TINT=ct
    cam=np.array([[zm,0,540-cx*zm],[0,zm,960-cy*zm]],float)
    # ---- purple flower and carrot in the grass
    if t>FL_:
        k=.60*back((t-FL_)/.7);over(im,PUR,mul(cam,A(672,1592,k*(2-min(1,k/.6)) if k>.02 else .001,max(k,.001),.05*math.sin(t*1.7),195,597)))
    if t>ST[4]-.35:
        gy=1612;pk=io((t-ST[4]+.35)/.6);wg=.10*math.sin(t*15)*ramp(t,ST[4]+.2,CP_-.1,.3);h_,sq_=hop(t,CP_,190,.6);u=io((t-CP_)/.35);top=gy+118*(1-pk)+6-132*u+h_;yc=max(0,min(H,int(960+(gy-cy)*zm)));keep=im[yc:].copy()
        over(im,CAR,mul(cam,A(548,top,.60*(1+sq_*.5),.60*(1-sq_),wg+.03*math.sin(t*1.9)+.25*math.sin(pi*cl((t-CP_)/.6)),195,241)));im[yc:]=keep;over(im,SOIL,mul(cam,A(548,gy+4,.5*pk,.5*pk,0,200,70)))
    # ---- Zuzu and Pashmi
    hy=sq=0
    for q,h in((ST[1]-.1,50),(ST[3],80),(LA[0]+.9,55),(ST[7],45),(ST[11],60),(RC[0],70),(RC[2],70),(RC[4],70),(E_(14)+.15,95),(ST[18],60)):a,b=hop(t,q,h,.45);hy+=a;sq+=b
    yw=yawmix(t,[(0,16),(ST[0]+1.7,0),(ST[1],16),(ST[2]+.6,0),(E_(3)-.1,17),(ST[4]+.5,0),(ST[5]-.2,20),(LA[1],16),(ST[6]+.5,12),(ST[7],18),(ST[8]-.2,14),(ST[9]+.2,18),(ST[10],-4),(ST[10]+1.2,14),(ST[11]+1.2,0),(LA[4]+.1,16),(ST[12]+.5,0),(ST[13]-.1,20),(LA[5],15),(ST[14]-.15,0),(ST[15],14),(ST[16]+.9,0),(ST[17]-.1,18),(ST[18]-.15,0)])
    wa=max(ramp(t,ST[3]+.1,E_(3)-.2,.3)*.0,ramp(t,ST[14],E_(14)+.6,.35)*.9,ramp(t,ST[11],ST[11]+1.0,.3)*.7,ramp(t,ST[0]+.05,ST[0]+1.6,.35)*.6)
    zuzu(im,cam,300,1645+hy,.80,t,n,yw,ramp(t,ST[18]-.2,DUR+3),sq,.04*ramp(t,ST[1],ST[2],.4),wa)
    ph=ps=0
    for q,h in((ST[1]+.1,45),(ST[5],75),(LA[1]+.9,55),(ST[9]+.2,50),(ST[13],70),(RC[1],60),(RC[3],60),(RC[5],60),(E_(14)+.25,80),(ST[18]+.1,50)):a,b=hop(t,q,h,.42);ph+=a;ps+=b
    pu=max(ramp(t,ST[5],ST[5]+1.0,.3),ramp(t,ST[13],ST[13]+1.0,.3),ramp(t,RC[0],E_(14)+.6,.3))*2.0;wv=ramp(t,ST[18]-.15,DUR+3)
    bunny(im,cam,'pa',845,1650+ph,.60,t,n,yawmix(t,[(0,-14),(ST[2],0),(ST[3]-.1,-15),(LA[0]+.2,-8),(ST[4]+.2,-15),(ST[5]+.5,0),(LA[1],-10),(ST[6]-.2,0),(ST[7],-15),(ST[8],-12),(ST[10]-.2,0),(ST[10]+.9,-15),(ST[12],-8),(ST[13]-.1,-15),(ST[13]+.9,0),(LA[5]+.1,-10),(ST[14]-.2,0),(ST[15],-13),(ST[16]+.9,0),(ST[17],-8),(ST[18]-.2,0)]),.25+pu,.25+max(pu,wv*(2.2+.35*math.sin(t*9))),ps,0,0,0,.14,.14,2.2,ramp(t,E_(14)+.1,ST[15]-.1,.3))
    # ---- leaf in the air, then on the grass
    lx=leaf(t)
    if t>ST[8]-.45:over(im,LEAF,mul(cam,A(lx[0],lx[1],.62-.10*lx[3],(.62-.10*lx[3]),lx[2],172,253)))
    TINT=bt;layer(im,'near',cx,cy,zm,1);TINT=ct
    # ---- butterfly
    fx_,fy_=fly(t)
    if t>ST[10]-.7:
        B=mul(cam,A(fx_,fy_,.62,.62,.10*math.sin(t*2.1),0,0));w_=.62+.38*math.cos(t*2*pi*2.6)
        for f in(-1,1):over(im,WING,mul(B,A(f*8,-10,f*w_,1,-f*.10*(1-w_),11,207)))
        over(im,BF,mul(B,A(0,0,1,1,0,80,195)))
    # ---- Jugnu
    jx,jy=jug(t);qx,_=jug(max(0,t-.05));vx=(jx-qx)/.05;gj=.7*ramp(t,ST[7]-.1,E_(7),.35)+.4*ramp(t,ST[1],E_(1),.3)
    jugnu(im,cam,jx,jy,.50,t,n,yawmix(t,[(0,-16),(ST[1]-.15,0),(ST[2]+1.1,-24),(ST[4],-20),(ST[5],-8),(ST[7]-.2,0),(ST[8],14),(ST[9]-.2,-14),(ST[9]+1.2,0),(ST[10]+.2,-26),(ST[12]-.2,0),(ST[13],16),(ST[14],0),(ST[14]+.3,-10),(ST[15]-.15,0)]),max(-.25,min(.25,vx/1900)),gj);TINT=None
    # ---- a glowing drop of colour from each object to the top of the rainbow
    jc=cam@np.array([jx,jy+125,1]);src=[cam@np.array([228,1385+hy,1]),cam@np.array([548,1530,1]),jc,cam@np.array([lx[0],lx[1],1]),cam@np.array([fx_,fy_,1]),cam@np.array([672,1350,1])]
    for i,q in enumerate(LA):
        u=(t-q)/FLY;a0=ST[AN[i]]+D[AN[i]]*.45;c=RGB[i][::-1];p=src[i]
        if a0<t<q+.3:   # sparkles round the object
            v=(t-a0)
            for z in range(10):
                an=z*pi/5+t*.8;r=(95+30*math.sin(t*5+z))*zm*(.6+.4*eo(v/.5));addspr(im,GP,p[0]+r*math.cos(an),p[1]+r*math.sin(an),(.30+.12*math.sin(t*7+z*2))*zm,.95*ramp(t,a0,q,.25))
        if -.02<u<1.15:
            e=ap(i,0);k=io(u);bx=p[0]*(1-k)+e[0]*k;by=p[1]*(1-k)+e[1]*k;sz=26*back((t-q+.02)/.2)*(1-io((u-.95)/.2))
            for z in range(12,0,-1):
                k2=io(u-z*.022);x_=p[0]*(1-k2)+e[0]*k2;y_=p[1]*(1-k2)+e[1]*k2;r=int(sz*(1-z/14))
                if r>1 and u-z*.022>0:cv2.circle(im,(int(x_),int(y_)),r,c,-1,cv2.LINE_AA)
            if sz>1:addspr(im,GP,bx,by,sz/11,.8);cv2.circle(im,(int(bx),int(by)),int(sz),c,-1,cv2.LINE_AA);cv2.circle(im,(int(bx-sz*.3),int(by-sz*.3)),max(1,int(sz*.28)),(255,255,255),-1,cv2.LINE_AA)
    TINT=bt;layer(im,'fg',cx,cy,zm,1.7,dx=d[0],dy=d[1]+max(0,zm-1.02)*560);TINT=None
    # ---- soft rain at the start
    ra=1-io((t-ST[1]-.4)/2.6)
    if ra>.01:
        o=im.copy()
        for a,b,c in RD:
            sp=1150+500*c;y_=(b*2300+t*sp)%2300-190;x_=a*1200-60-.10*y_;l=34+34*c;cv2.line(o,(int(x_*8),int(y_*8)),(int((x_-.1*l)*8),int((y_+l)*8)),(255,244,228),2 if c<.6 else 3,cv2.LINE_AA,3)
        im=cv2.addWeighted(o,.55*ra,im,1-.55*ra,0)
    for a,b,c,e in PT:
        x_=((a*1200+t*(10+26*c)+40*math.sin(t*.6+e*9))%1200)-60;y_=((b*2000-t*(16+30*e))%2000)-40;addspr(im,GP,x_,y_,.16+.5*c**3,(.35+.4*e)*(.6+.4*math.sin(t*2+e*20))*(1-ra))
    if t>ST[14]:   # happy glitter along the whole rainbow
        for z in range(26):
            an=math.radians(-88+176*((z*.618)%1));k=max(0,math.sin(t*2.4+z*1.9))**3;p=ap((z*7)%6,an);addspr(im,GP,p[0],p[1],.6*k*zz+.02,k*io((t-ST[14])/.6))
    im=finish(im,t,(1,1,1),0)
    def tx(k,a,b):
        if a<=t<b+.3:put(im,TX[k],.6+.4*back((t-a)/.45),eo((t-a)/.2)*(1-io((t-b)/.3)))
    tx('title',ST[1]+.1,ST[2]+.1)
    for i,a in enumerate(AN):tx(CN[i],ST[a]+D[a]*.62,SW[i]+.35)
    tx('all',E_(14)-.15,ST[15]-.35);tx('pa',ST[15]+.1,ST[16]-.35);tx('pb',ST[16]+.0,ST[17]-.35);tx('end',ST[17]+.45,DUR+9)
    capdraw(im,t)
    fo=1-io((t-DUR+.35)/.35);return im if fo>.99 else cv2.convertScaleAbs(im,alpha=fo)
if __name__=='__main__':run()

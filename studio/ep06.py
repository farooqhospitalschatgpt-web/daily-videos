CAST=('ow','sq','fw')
exec(open('eng.py').read())
exec(open('lines06.py').read())
captions.__defaults__=(20,)
NL=len(L);D=[len(sf.read(f'au/{i}.wav')[0])/R for i in range(NL)]
G={0:1.75,1:.55,2:.55,3:1.50,4:1.75,5:1.65,6:.55,7:1.0,8:1.65,9:.55,10:1.0,11:2.35,12:2.6,13:2.75,14:1.4,15:.60,16:2.6}
ST=[];x=1.35
for i in range(NL):ST.append(x);x+=D[i]+G[i]
DUR=59.0;print('natural end',round(x,2)) if 'build' in sys.argv else 0;N=int(DUR*F)
E_=lambda i:ST[i]+D[i]
UPO=ST[1]-.30;UPS=ST[6]-.30;UPB=ST[9]-.30       # the three friends show themselves
TOP=ST[7]+.95                                       # Pista hops onto the stump
OUT=ST[10]+1.05                                     # Boondi hops out from behind the bush
TN=ST[3]+.95;TB_=TN+1.55;TE=TB_+1.15              # Noori's head turns to the back, waits, comes back
CALL=[('hoot',.25),('hoot',E_(0)+.35),('kuk',E_(4)+.35),('kuk',E_(5)+.35),('bleat',E_(8)+.25),('hoot',E_(11)+.30),('kuk',E_(12)+.75),('bleat',E_(13)+.75)]
QZ=[CALL[5][1],CALL[6][1],CALL[7][1]]              # quiz: sound, time to answer, answer
fx=[[UPO,'pop'],[UPO+.5,'sparkle'],[UPS,'pop'],[UPS+.4,'sparkle'],[UPB,'pop'],[UPB+.4,'sparkle'],[E_(5)+.2,'rustle'],[ST[8]-.2,'rustle'],[TOP,'hop'],[OUT,'hop'],[ST[15]+.4,'sparkle'],[E_(16),'sparkle']]+[[ST[i]+.05,'pop'] for i in(12,13,14)]+[[ST[14]+.55,'sparkle']]+[[t,k] for k,t in CALL]
json.dump(dict(dur=DUR,st=ST,fx=fx,mystery=[999,999],bpm=100,tr=-2,lead=68,gain={},amb=[[0,DUR,'breeze'],[0,DUR,'birds']]),open('tl.json','w'))
envs()
def mouth(q,a,ps):
    for s,d in ps:
        for k in range(max(0,int((a+s)*F)),min(N,int((a+s+d)*F)+2)):ENV[q][k]=max(ENV[q][k],.85*math.sin(pi*cl((k/F-a-s)/d))**.6)
for k,a in CALL:mouth(*{'hoot':('O',a,((0,.34),(.42,.52))),'kuk':('S',a,((0,.15),(.17,.15),(.34,.15),(.51,.15),(.72,.17))),'bleat':('B',a,((0,.44),(.55,.56)))}[k])
YE=((1,.86,.25),(1,.55,.08));OL=(.42,.17,.04,1);NV=(.10,.10,.35,1);WH=((1,1,1),(1,.93,.75));GR=((.75,1,.55),(.22,.72,.25));PK=((1,.72,.78),(.98,.32,.42));VI=((.90,.82,1),(.58,.40,.92));OG=((1,.80,.45),(.95,.42,.12));DV=(.20,.10,.38,1)
def texts():
    d=dict(title=textlayer([('Zuzu & Jugnu',255,84,*YE,NV),('The Magical',360,104,*WH,NV),('Forest',480,124,*GR,(.05,.22,.08,1))]),
     hoot=textlayer([('Hoo hoo!',330,170,*VI,DV)]),kuk=textlayer([('Kuk kuk kuk!',330,140,*OG,OL)]),bleat=textlayer([('Maa maa!',330,165,*YE,OL)]),
     w0=textlayer([('OWL',330,200,*VI,DV)]),w1=textlayer([('SQUIRREL',330,160,*OG,OL)]),w2=textlayer([('BABY DEER',330,150,*YE,OL)]),
     n0=textlayer([('Noori',310,170,*VI,DV)]),n1=textlayer([('Pista',310,170,*OG,OL)]),n2=textlayer([('Boondi',310,170,*YE,OL)]),
     end=textlayer([('Next episode',270,76,*WH,OL),('The Missing',385,116,*PK,(.35,.04,.12,1)),('Birthday Cake',510,116,*PK,(.35,.04,.12,1))]))
    for i in range(3):d['q%d'%i]=card(i,0);d['c%d'%i]=card(i,1)
    return d
def rr_(c,x,y,w,h,r):c.new_sub_path();c.arc(x+w-r,y+r,r,-pi/2,0);c.arc(x+w-r,y+h-r,r,0,pi/2);c.arc(x+r,y+h-r,r,pi/2,pi);c.arc(x+r,y+r,r,pi,1.5*pi);c.close_path()
def ctx():a=np.zeros((H,W,4),np.uint8);return a,C.Context(C.ImageSurface.create_for_data(memoryview(a).cast('B'),C.FORMAT_ARGB32,W,H,W*4))
CX=(195,540,885);CC=((.62,.45,.95),(.96,.50,.16),(1,.74,.18))
def tx_(c,s,x,y,sz,col):c.select_font_face('Comic Relief',0,1);c.set_font_size(sz);e=c.text_extents(s);c.move_to(x-e[4]/2,y);c.set_source_rgb(*col);c.show_text(s)
def card(i,on):
    """quiz card: a question mark first, then the animal with its name"""
    a,c=ctx();x=CX[i];im=np.zeros((H,W,3),np.uint8);im[:]=(236,240,206);im[480:]=(120,205,150);I=np.array([[1.,0,0],[0,1,0]])
    if on:friend(im,I,('ow','sq','fw')[i],x-(14 if i==1 else 0),(565,560,575)[i],.31,1,0,0,.35,.35,ph=.9)
    else:im[:]=tuple(int(255*(.35+.65*q)) for q in CC[i][::-1])
    rr_(c,x-150,262,300,372,44);c.set_source_rgba(.13,.10,.35,.35);c.fill();b,e=ctx();rr_(e,x-150,250,300,372,44);e.set_source_rgb(1,1,1);e.fill()
    m=b[...,3:]/255.;a[:]=(a*(1-m)+np.dstack([im,np.full((H,W),255,np.uint8)])*m).clip(0,255).astype(np.uint8)
    if on:rr_(c,x-150,540,300,82,40);c.set_source_rgb(1,.985,.93);c.fill();tx_(c,('owl','squirrel','baby deer')[i],x,600,(64,58,54)[i],(.24,.18,.42))
    else:tx_(c,'?',x,520,240,(1,1,1))
    rr_(c,x-150,250,300,372,44);c.set_line_width(12);c.set_source_rgb(*CC[i]);c.stroke();return a
_load=load
def load():
    global OAK,STU,ACO,LEAF
    BGN=cv2.imread
    _load();u=lambda f:np.clip(L_(f),0,255).astype(np.uint8);OAK,STU,ACO=[u(f) for f in('p_oak','p_stump','p_acorn')]
    k=np.clip((OAK.shape[0]-4-np.arange(OAK.shape[0]))/46,0,1).astype(np.float32);kx=np.clip((np.arange(OAK.shape[1])+30*np.sin(np.arange(OAK.shape[0])[:,None]*.05)-30)/90,0,1).astype(np.float32);kx[1000:]=1;OAK=(OAK*(k*k*(3-2*k))[:,None,None]*(kx*kx*(3-2*kx))[...,None]).astype(np.uint8)   # the roots fade into the grass
    BG['pines']=u('b_forest');BGS['pines']=cv2.GaussianBlur(BG['pines'],(0,0),7)
    y,x=np.mgrid[0:1920:4,0:1080:4].astype(np.float32);r=np.zeros_like(x)   # soft sunbeams through the leaves
    for a,w,k in((-.55,.030,1),(-.43,.018,.7),(-.33,.036,.9),(-.20,.016,.6),(-.08,.026,.7)):an=np.arctan2(x-1130,y+260);r+=k*np.exp(-((an-a)/w)**2)
    r*=np.clip(1-(y/1750),0,1)**.8;LEAF=cv2.GaussianBlur(cv2.resize(r,(W,H)),(0,0),9)[...,None]*np.array((95,165,185),np.float32);LEAF=np.clip(LEAF*.42,0,255).astype(np.uint8)
CAMK=[(0,585,985,1.10),(ST[0]+.2,560,975,1.06),(E_(0)+.2,560,975,1.06),(UPO+.1,600,930,1.10),(ST[2]-.05,690,770,1.36),(E_(2),690,768,1.40),(TN,688,750,1.46),(TE+.1,688,750,1.48),
 (ST[4]+.75,540,960,1.0),(E_(4)+.3,540,965,1.0),(ST[5]+.6,560,1300,1.26),(E_(5)+1.0,562,1310,1.30),(UPS+.6,570,1270,1.28),(ST[7]+.6,572,1265,1.31),(TOP+.6,565,1240,1.29),(E_(7)+.1,565,1240,1.32),
 (ST[8]+.9,650,1230,1.22),(UPB-.1,656,1240,1.27),(UPB+.6,660,1210,1.28),(OUT,665,1210,1.30),(OUT+.8,680,1240,1.24),(E_(10)+.1,682,1245,1.28),(ST[11]+.95,540,960,1.0),(E_(14),540,965,1.02),(ST[15]+.8,540,960,1.0),(DUR,540,960,1.05)]
def jug(t):
    q=keyp(t,[(0,455,770),(UPO,455,770),(UPO+.6,440,760),(ST[2]+.1,425,720),(TE,430,710),(ST[4]+.7,430,740),(E_(4)+.2,430,740),(ST[5]+.5,835,1110),(E_(7),845,1110),(ST[8]+.8,705,1000),(UPB-.1,705,1000),(UPB+.5,690,985),(E_(10),700,1000),(ST[11]+.9,430,735),(ST[15],430,735),(DUR,430,745)]);return q[0]+13*math.sin(t*1.5),q[1]+14*math.sin(t*2.3)
OX,OY,OS=965,1500,1.15;SX,SY,SS=595,1612,.62;BX,BY,BS=905,1535,.58
OWS,SQS,FWS=.42,.46,.50
def bounce(t,ks,h,d=.4):
    y=s=0
    for q in ks:a,b=hop(t,q,h,d);y+=a;s+=b
    return y,s
def frame(n):
    t=n/F;im=np.zeros((H,W,3),np.uint8);cx,cy,zm=keyp(t,CAMK);d=(math.sin(t*.7)*3,math.sin(t*.9)*2)
    for k,p,x_ in(('sky',.12,-t*2.4+30),('mt',.25,0),('pines',.55,0),('ground',1,0)):layer(im,k,cx,cy,zm,p,dx=x_)
    cam=np.array([[zm,0,540-cx*zm],[0,zm,960-cy*zm]],float)
    def clip(y,fn):
        yc=max(0,min(H,int(960+(y-cy)*zm)));keep=im[yc:].copy();fn();im[yc:]=keep
    bye=ramp(t,ST[16]-.15,DUR+3,.35);bw=lambda p:.2+bye*(1.9+.4*math.sin(t*9+p))
    # ---- Noori: behind the trunk, looks out twice, then flutters to her branch
    pk=ramp(t,.15,1.20,.3)+ramp(t,CALL[1][1]-.1,CALL[1][1]+1.0,.3);u=cl((t-UPO)/.95)
    path=keyp(u,[(0,965,0),(.72,722,-115),(1,680,0)]);ox=path[0]-95*pk*(1-io(u*3));oy=896+path[1]
    hb,hs=bounce(t,[ST[2]+.05,ST[2]+.55,TE+.1,QZ[0],ST[12]+.05,ST[12]+.5,E_(16)+.15],26)
    turn=180*(io((t-TN)/1.45)-io((t-TB_)/1.15));fl=ramp(t,UPO,UPO+.95,.15);wv=ramp(t,ST[2]+.2,E_(2)+.1,.25)
    aw=.18+fl*(1.35+.75*math.sin(t*30))+.10*math.sin(pi*cl((t-TN)/2.7))+ramp(t,ST[12],ST[12]+1.2,.25)*(.9+.4*math.sin(t*12))
    owl=lambda:friend(im,cam,'ow',ox,oy+hb,OWS,t,n,yawmix(t,[(0,-14),(1.3,0),(CALL[1][1]-.2,-14),(UPO+.9,0),(E_(2),0),(TE+.3,-14),(ST[5],-8),(ST[9],8),(ST[11],-6),(QZ[0]-.2,0),(ST[15],-12),(ST[16],0)]),max(aw,bw(0)*.8),max(aw,.18+wv*(1.75+.4*math.sin(t*10))),hs,-.10*pk*(1-io(u*3)),ramp(t,E_(2)+.03,TN-.35,.2),ph=.9,turn=turn)
    front=u>.73
    if not front:owl()
    over(im,OAK,mul(cam,A(OX,OY,OS,OS,0,550,1470)))
    if front:owl()
    # ---- Boondi behind the bush
    ou=cl((t-OUT)/.70);w2=sum(math.sin((t-q)*32)*math.exp(-(t-q)*4) if t>q else 0 for q in(ST[8]-.2,CALL[4][1],UPB,OUT+.05));ris=back((t-UPB)/.5)
    ep=.17*ramp(t,CALL[4][1]-.15,UPB-.1,.25)*(1-io((t-UPB)/.2));hb3,hs3=bounce(t,[UPB+.65,ST[10]+.25,OUT+.85,ST[10]+3.2,QZ[2],ST[14]+.05,ST[14]+.5,E_(16)+.05],40)
    by=(1965-450*max(ris,0)-450*ep) if t<UPB+.9 else 1515;by=by*(1-io(ou))+1652*io(ou)-190*4*ou*(1-ou);bx=BX-25*io(ou)
    j3=ramp(t,UPB+.1,UPB+1.0,.25)+ramp(t,ST[14],ST[14]+1.2,.25);sp=ramp(t,E_(10)-3.0,E_(10)-1.6,.3)
    def deer():friend(im,cam,'fw',bx,by+hb3,FWS,t,n,yawmix(t,[(0,-10),(UPB+.6,0),(OUT+.1,-12),(OUT+1.0,0),(E_(10)-2.9,12),(E_(10)-1.5,0),(ST[11]+.3,-12),(QZ[2]-.2,0),(ST[15],-14),(ST[16],0)]),max(.2+.9*j3*(1+.4*math.sin(t*12)),bw(2),.2+.75*sp),max(.2+.9*j3*(1+.4*math.sin(t*12)),.2+.75*sp),hs3,.05*math.sin(t*3)*sp,max(ramp(t,E_(10)+.05,E_(10)+.7,.2),ramp(t,E_(14)+.05,E_(14)+.7,.2)),ph=3.0)
    df=ou>.45
    if t>CALL[4][1]-.4 and not df:clip(1500,deer)
    over(im,BUSH,mul(cam,A(BX+w2*4,BY,BS*(1+.02*w2),BS*(1-.02*w2),.008*w2,460,460)))
    # ---- Zuzu
    hy,sq=bounce(t,[1.25,UPO+.2,UPO+.7,ST[4]+.02,UPS+.2,UPS+.65,UPB+.25,ST[12]+.05,ST[13]+.05,ST[14]+.05,E_(16)-.1],60,.42)
    yw=yawmix(t,[(0,20),(ST[0]+.9,4),(E_(0)+.1,20),(UPO+.9,16),(TE,14),(ST[4]+.7,0),(E_(4)+.2,18),(ST[6]+.3,6),(ST[7],20),(ST[8]+.2,0),(E_(8),20),(E_(10)+.1,10),(ST[11],0),(QZ[0],16),(ST[12],4),(QZ[1],18),(ST[13],4),(QZ[2],20),(ST[14],6),(ST[15]-.1,0)])
    ar=max(ramp(t,UPO+.2,UPO+1.1,.3)*.8,ramp(t,ST[6],E_(6)+.2,.3)*.45,ramp(t,ST[8]+.4,E_(8)+.1,.3)*.45,ramp(t,TN+1.0,TE,.4)*.7)
    zuzu(im,cam,215,1645+hy,.80,t,n,yw,ramp(t,ST[16]-.2,DUR+3),sq,0,ar)
    # ---- Pista behind the stump
    top=cl((t-TOP)/.62);w1=sum(math.sin((t-q)*32)*math.exp(-(t-q)*4) if t>q else 0 for q in(E_(4)+.35,E_(5)+.3,UPS))
    rise=back((t-UPS)/.5);tp=.13*(ramp(t,CALL[2][1]-.1,CALL[2][1]+1.1,.25)+ramp(t,CALL[3][1]-.1,UPS-.1,.25))*(1-io((t-UPS)/.2))
    hb2,hs2=bounce(t,[UPS+.7,ST[7]+.3,TOP+.75,QZ[1],ST[13]+.05,ST[13]+.5,E_(16)+.25],42)
    sy=1945-345*max(rise,0)-345*tp if t<UPS+.9 else 1600;sy=sy*(1-io(top))+1482*io(top)-150*4*top*(1-top);j2=ramp(t,UPS+.1,UPS+1.1,.25)+ramp(t,ST[13],ST[13]+1.2,.25)
    nut=ramp(t,TOP+.45,TOP+1.75,.25);hd=cl((t-TOP-1.35)/.55)
    def squ():friend(im,cam,'sq',SX,sy+hb2,SQS,t,n,yawmix(t,[(0,0),(UPS+.7,-10),(ST[7]+.3,0),(TOP+1.3,14),(E_(7)+.1,0),(ST[9],14),(E_(10),0),(ST[11]+.3,-10),(QZ[1]-.2,0),(ST[15],-12),(ST[16],0)]),max(.2+.9*j2*(1+.4*math.sin(t*12)),bw(1),.2+.5*nut),max(.2+.9*j2*(1+.4*math.sin(t*12)),.2+1.1*nut*(1-hd)+.7*nut*hd),hs2,0,max(ramp(t,E_(7)+.05,E_(7)+.6,.2),ramp(t,E_(13)+.05,E_(13)+.6,.2)),ph=2.1,tail=.10*math.sin(t*9)*(ramp(t,UPS,UPS+1.3)+ramp(t,ST[13],ST[13]+1.3)+bye))
    sf_=top>.42
    if t>CALL[2][1]-.3 and not sf_:clip(1606,squ)
    def acorn():
        k=nut if hd<=0 else 1
        if t<TOP+.4 or hd>=1:return
        ax=SX+4+182*hd;ay=sy-128+hb2-150*4*hd*(1-hd)+282*hd*hd;z=.52*min(1,k*1.2);over(im,ACO,mul(cam,A(ax,ay,z,z,.25+2.2*hd,126,161)))
    over(im,STU,mul(cam,A(SX+w1*2.5,SY,SS*(1+.012*w1),SS*(1-.012*w1),0,310,345)))
    if sf_:squ()
    clip(1588,acorn)      # the acorn disappears into the grass beside the stump
    if df:deer()
    layer(im,'near',cx,cy,zm,1)
    # ---- Jugnu
    jx,jy=jug(t);qx,_=jug(max(0,t-.05));vx=(jx-qx)/.05
    jugnu(im,cam,jx,jy,.44,t,n,yawmix(t,[(0,24),(ST[1],0),(ST[1]+.8,24),(ST[3]+.3,8),(TN,24),(ST[4]+.6,0),(E_(4)+.2,14),(ST[5]+.4,-6),(E_(5),-24),(UPS+.3,-26),(ST[8],0),(E_(8),22),(ST[9]+.2,8),(ST[10],26),(E_(10)+.2,0),(QZ[0],24),(ST[12],0),(QZ[1],10),(ST[14],0),(ST[15],-16),(ST[16],0)]),max(-.25,min(.25,vx/1900)),.4*ramp(t,ST[3],E_(3),.3)+.4*ramp(t,ST[12],E_(14),.3))
    add(im,LEAF,.80+.20*math.sin(t*.55))
    layer(im,'fg',cx,cy,zm,1.7,dx=d[0],dy=d[1]+max(0,zm-1.02)*560)
    # ---- glitter when a friend is found
    for q,X,Y in((UPO+.55,690,720),(UPS,SX,1330),(UPB,BX,1200)):
        u_=(t-q-.1)/1.5
        if 0<u_<1:
            p=cam@np.array([X,Y,1])
            for z in range(16):an=z*2*pi/16+.4*u_;r=(110+210*eo(u_))*zm*(.8+.3*((z*.618)%1));addspr(im,GP,p[0]+r*math.cos(an),p[1]+r*math.sin(an)*.9,(.35+.35*((z*.37)%1))*zm*.8,.95*(1-io((u_-.4)/.6)))
    for a,b,c,e in PT:
        x_=((a*1200+t*(10+26*c)+40*math.sin(t*.6+e*9))%1200)-60;y_=((b*2000-t*(16+30*e))%2000)-40;addspr(im,GP,x_,y_,.16+.5*c**3,(.35+.4*e)*(.6+.4*math.sin(t*2+e*20)))
    im=finish(im,t)
    def tx(k,a,b):
        if a<=t<b+.3:put(im,TX[k],.6+.4*back((t-a)/.45),eo((t-a)/.2)*(1-io((t-b)/.3)))
    for k,a in CALL[:5]:tx(k,a,a+1.0)
    tx('w0',ST[1]+.1,E_(1)+.3);tx('n0',ST[2]+.6,E_(2)+.25);tx('title',ST[4]-.25,E_(4)+.0);tx('w1',ST[6]+.1,E_(6)+.25);tx('n1',ST[7]+.55,ST[7]+1.6);tx('w2',ST[9]+.1,E_(9)+.25);tx('n2',ST[10]+.55,ST[10]+1.7)
    for i in range(3):
        a=ST[11]+.35+.18*i;b=ST[15]-.40;an=ST[12+i]+.05
        if a<=t<b+.3:
            wg=.05*math.sin((t-QZ[i])*18)*ramp(t,QZ[i],QZ[i]+.9,.15);k=(.5+.5*back((t-a)/.4))*(1+.06*math.sin(pi*cl((t-an-.05)/.4))+.05*ramp(t,QZ[i],an,.2));al=eo((t-a)/.15)*(1-io((t-b)/.3));f=cl((t-an+.14)/.28);fx_=abs(math.cos(pi*f));l=TX[('c%d' if f>=.5 else 'q%d')%i]
            over(im,l if al>.99 else cv2.convertScaleAbs(l,alpha=al),A(CX[i],322,k*max(.03,fx_),k,wg,CX[i],436))
    tx('end',ST[15]+.55,DUR+9)
    capdraw(im,t)
    fo=1-io((t-DUR+.35)/.35);return im if fo>.99 else cv2.convertScaleAbs(im,alpha=fo)
if __name__=='__main__':run()

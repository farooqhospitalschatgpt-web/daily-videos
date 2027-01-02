CAST=('pa','du','ow','sq','fw')
exec(open('eng.py').read())
exec(open('lines10.py').read())
captions.__defaults__=(20,)
NL=len(L);D=[len(sf.read(f'au/{i}.wav')[0])/R for i in range(NL)]
G={0:.50,1:.45,2:.75,3:1.0,4:1.0,5:1.0,6:1.0,7:.85,8:2.25,9:.75,10:2.15,11:.80,12:2.15,13:.85,14:1.85,15:.75,16:1.10,17:.55,18:1.8}
ST=[];x=.45
for i in range(NL):ST.append(x);x+=D[i]+G[i]
DUR=59.0;print('natural end',round(x,2)) if 'build' in sys.argv else 0;N=int(DUR*F)
E_=lambda i:ST[i]+D[i]
AR=[ST[3+i]-.45 for i in range(5)]                 # each friend starts to arrive just before the number
LAND=[AR[0]+1.35,AR[1]+1.35,AR[2]+1.25,AR[3]+.95,AR[4]+1.35]
OP=E_(8)+.35                                       # the lid flies off, the shapes come out
BK=[ST[14]+D[14]*.44,ST[14]+D[14]*.72,E_(14)+.50]   # Pashmi's happy jumps
LT=ST[13]+.1                                       # the lamps go on, evening comes
FLW=ST[15]+.35                                     # Laddu gives Pashmi a flower
HT=ST[16]-.10                                      # the big heart
SHK=[.15,1.35,E_(1)-.2,ST[8]+.2,ST[8]+1.2,OP-.45]   # something moves in the box
fx=[[q,'rustle'] for q in SHK]+[[q+.45,'pop'] for q in AR]+[[q,'hop'] for i,a in enumerate(AR) if i not in(2,3) for q in(a,a+.45,a+.90)]+[[AR[3],'hop'],[AR[2]+.1,'rustle'],[OP,'pop'],[OP+.1,'sparkle'],[OP+.6,'sparkle'],[OP+1.2,'sparkle'],[ST[11]-.1,'pop'],[ST[11]+.3,'sparkle'],[ST[13]-.1,'pop'],[ST[13]+.3,'sparkle'],[FLW,'pop'],[FLW+.8,'sparkle'],[HT+.1,'pop'],[HT+.5,'sparkle'],[ST[17]+.3,'sparkle'],[E_(18),'sparkle']]+[[q,'hop'] for q in BK]+[[E_(14)+.2+.45*i,'clap_'] for i in range(4)]
json.dump(dict(dur=DUR,st=ST,fx=fx,mystery=[999,999],bpm=116,tr=-1,lead=73,gain={},amb=[[0,LT+2,'breeze'],[0,LT,'birds'],[LT+1,DUR,'night']]),open('tl.json','w'))
envs()
YE=((1,.86,.25),(1,.55,.08));OL=(.42,.17,.04,1);NV=(.10,.10,.35,1);WH=((1,1,1),(1,.93,.75));LB=((.75,.92,1),(.22,.60,1));PK=((1,.72,.84),(1,.32,.58));RD=((1,.62,.58),(.95,.16,.24));DP=(.35,.04,.12,1);GR=((.80,1,.50),(.20,.70,.22));DG=(.05,.24,.08,1);VI=((.90,.82,1),(.58,.40,.92));DV=(.20,.10,.38,1);OG=((1,.80,.45),(.95,.42,.12))
NM=(('Pashmi',LB,NV),('Laddu',YE,OL),('Noori',VI,DV),('Pista',OG,OL),('Boondi',GR,DG))
def texts():
    d=dict(title=textlayer([('Zuzu & Jugnu',235,80,*YE,NV),('The Big Friendship',350,104,*PK,DP),('Celebration',485,130,*YE,OL)]),red=textlayer([('Which is red?',270,128,*RD,DP)]),circle=textlayer([('Circle!',290,170,*RD,DP)]),col=textlayer([('What colour?',270,128,*LB,NV)]),yellow=textlayer([('Yellow!',290,170,*YE,OL)]),
     jump=textlayer([('Happy jump!',300,140,*LB,NV)]),share=textlayer([('Share and help',290,122,*GR,DG)]),fr=textlayer([('You are our friend!',300,100,*PK,DP)]),end=textlayer([('See you soon!',275,134,*YE,OL),('New adventures are coming',375,66,*WH,NV)]))
    for i,(n,c,o) in enumerate(NM):d['n%d'%i]=textlayer([(str(i+1),315,230,*c,o),(n,425,100,*WH,o)])
    return d
SL=[(540+(i-2)*138,592) for i in range(5)]
def rope():
    """string of lamps between two poles, 1320 px wide; returns the picture and the lamp centres"""
    w,h=1320,1120;a=np.zeros((h,w,4),np.uint8);c=C.Context(C.ImageSurface.create_for_data(memoryview(a).cast('B'),C.FORMAT_ARGB32,w,h,w*4));f=lambda x:60+150*(1-((x-660)/560)**2);P=[]
    for x in(112,1208):
        g=C.LinearGradient(x-12,0,x+12,0);g.add_color_stop_rgb(0,.93,.70,.42);g.add_color_stop_rgb(1,.60,.36,.17);c.set_source(g);c.rectangle(x-12,40,24,1070);c.fill();c.arc(x,40,22,0,7);c.set_source_rgb(1,.80,.22);c.fill()
    c.set_line_width(7);c.set_source_rgb(.30,.24,.34);c.move_to(112,f(112))
    for x in range(124,1209,12):c.line_to(x,f(x))
    c.stroke();K=((1,.36,.45),(1,.80,.20),(.35,.75,1),(.50,.85,.35),(.75,.50,1))
    for i in range(10):
        x=168+i*109.3;y=f(x);k=K[i%5];c.rectangle(x-9,y-2,18,20);c.set_source_rgb(.30,.24,.34);c.fill();c.save();c.translate(x,y+44);c.scale(1,1.22);g=C.RadialGradient(-7,-9,2,0,0,26);g.add_color_stop_rgb(0,*[min(1,q*.5+.5) for q in k]);g.add_color_stop_rgb(1,*k);c.arc(0,0,25,0,7);c.restore();c.set_source(g);c.fill();P.append((x,y+44,k))
    return a,P
def grad(top,mid,bot):
    y=np.linspace(0,1,H)[:,None];t_,m_,b_=(np.array(q,float) for q in(top,mid,bot));g=np.where(y<.32,t_+(m_-t_)*(y/.32),m_+(b_-m_)*np.clip((y-.32)/.30,0,1));n=np.random.default_rng(3).normal(0,.7,(H,W,3));return np.clip(g[:,None,:]+n,0,255).astype(np.uint8)
def shadow():y,x=np.mgrid[-100:100,-300:300].astype(np.float32);m=np.clip(1.15-np.hypot(x/290,y/95),0,1);m=(m*m*(3-2*m)).clip(0,1);return np.dstack([np.zeros((200,600,3)),m*150]).astype(np.uint8)
_load=load
def load():
    global BOX,LID,STU,SHP,STAR,STAR0,ROPE,LAMP,GD,SDW,CONF,GC
    _load();u=lambda f:np.clip(L_(f),0,255).astype(np.uint8);BOX,LID,STU,STAR=[u(f) for f in('p_bigb','p_lid','p_stump','p_star')];SHP=[u(f'p_shp{i}') for i in range(5)];ROPE,LAMP=rope();GD=grad((128,62,74),(168,112,176),(130,170,250));SDW=shadow()
    STAR0=np.zeros_like(STAR);STAR0[...,3]=STAR[...,3]//2;STAR0[...,:3]=(STAR[...,3:]*np.array([.30,.16,.14])).astype(np.uint8)
    CONF=[]
    for k in((110,90,255),(60,205,255),(255,190,80),(100,215,130),(250,130,175)):q=np.zeros((30,22,4),np.uint8);q[2:28,2:20]=k+(255,);CONF.append(q)
    GC=[glowspr(90,tuple(255*q for q in k[::-1])) for _,_,k in LAMP[:5]]
BXX,BXY,BS=565,1335,.60
CAMK=[(0,488,1130,1.20),(E_(0),492,1120,1.17),(ST[1]+.7,505,1060,1.11),(E_(1),508,1055,1.13),(ST[2]+.7,540,975,1.0),(AR[0],540,975,1.0)]
for i,(x_,y_) in enumerate(((520,1010),(560,1010),(505,975),(575,975),(560,1010))):CAMK+=[(AR[i]+.9,x_,y_,1.05),(E_(3+i)+.35,x_,y_,1.06)]
CAMK+=[(ST[8]+.9,540,1040,1.07),(OP-.05,540,1050,1.10),(OP+.9,540,965,1.0),(ST[10],540,965,1.0),(E_(11),540,975,1.03),(ST[12]+.6,540,965,1.0),(E_(13),540,970,1.03),(ST[14]+.75,455,1235,1.34),(E_(14)+.1,455,1235,1.37),(E_(14)+1.0,540,1000,1.03),(ST[15]-.1,540,1000,1.04),(ST[15]+.7,500,1165,1.20),(E_(15)+.15,500,1165,1.22),(HT+.9,540,965,1.0),(E_(16),540,965,1.02),(ST[17]+.6,540,960,1.0),(DUR,540,960,1.045)]
def jug(t):
    q=keyp(t,[(0,805,930),(ST[1]-.1,805,930),(ST[1]+.5,815,930),(E_(1),815,930),(ST[2]+.7,835,850),(AR[2],850,840),(AR[3]-.35,850,840),(AR[3]+.25,575,800),(OP-1.0,575,800),(OP-.1,965,760),(OP+1.3,540,935),(ST[14],540,935),(HT,540,935),(HT+.9,540,985),(ST[17],540,985),(DUR,540,980)]);return q[0]+13*math.sin(t*1.5),q[1]+13*math.sin(t*2.3)
def bounce(t,ks,h,d=.4):
    y=s=0
    for q in ks:a,b=hop(t,q,h,d);y+=a;s+=b
    return y,s
def come(t,a,x0,x1,h):
    """three hops into the picture"""
    y=s=0;x=x0
    for i in range(3):p,q=hop(t,a+.45*i,h,.42);y+=p;s+=q;x+=(x1-x0)/3*cl((t-a-.45*i)/.42)
    return x,y,s
POS=((135,590),(338,692),(540,540),(742,695),(945,590));FIN=((110,590),(112,770),(0,0),(985,768),(970,590))
def spos(i,t):
    a=OP+.10+.13*i;x,y=POS[i];X=BXX+(i-2)*22;K=[(a,X,1235,.20),(a+1.05,x,y,.43)]
    if i==0:K+=[(ST[11]-.25,x,y,.43),(ST[11]+.35,540,640,.72),(E_(11)+.55,540,640,.72),(ST[12]+.25,x,y,.43)]
    if i==3:K+=[(ST[13]-.25,x,y,.43),(ST[13]+.35,540,640,.72),(E_(13)+.55,540,640,.72),(ST[14]+.3,x,y,.43)]
    if i in(1,2,4):   # make room in the middle for the answer
        for q,e in((11,12),(13,14)):
            dx,dy=((-15,40),(0,-165),(0,0))[(1,2,4).index(i)]
            if i==2:K+=[(ST[q]-.3,x,y,.43),(ST[q]+.25,x-225,y-60,.34),(E_(q)+.55,x-225,y-60,.34),(ST[e]+.25,x,y,.43)]
    if i==4:K+=[(HT,x,y,.43),(HT+.9,540,628,.95),(ST[17]-.1,540,628,.95),(ST[17]+.7,540,665,.80),(DUR,540,665,.84)]
    else:
        f=FIN[i] if i!=2 else FIN[4];K+=[(HT,x,y,.43),(HT+.9,f[0],f[1],.33),(DUR,f[0],f[1],.33)]
    x,y,s=keyp(t,K);up=cl((t-a)/1.05);p=sum(.10*math.sin(pi*cl((t-q-.16*i)/.5)) for q in(E_(10)+.2,E_(10)+1.1,E_(12)+.2,E_(12)+1.1))
    if i==4 and t>HT+.9:p+=.045*max(0,math.sin((t-HT)*5.2))
    y-=330*ramp(t,ST[14]+.15,HT-.1,.9)   # out of the way while Pashmi jumps and the flower is given
    return x+8*math.sin(t*1.3+i*1.7)*up,y-120*math.sin(pi*up)*(up<1)+10*math.sin(t*1.9+i*2.3)*up,s*(1+p),.07*math.sin(t*1.5+i)+.8*(1-io(up))*(i-2)*.4
CR=random.Random(9);CP_=[(CR.uniform(-40,1120),CR.uniform(0,1),CR.uniform(190,340),CR.random()*6.3,CR.uniform(1.5,4),CR.randrange(5)) for _ in range(60)]
CRX=[(CR.uniform(-1,1),CR.uniform(.6,1.15),CR.random()*6.3,CR.uniform(3,7),CR.randrange(5)) for _ in range(46)]
SK=[(CR.uniform(20,1060),CR.uniform(20,620),CR.uniform(.10,.24),CR.random()*6) for _ in range(34)]
def frame(n):
    global TINT
    t=n/F;im=np.zeros((H,W,3),np.uint8);cx,cy,zm=keyp(t,CAMK);d=(math.sin(t*.7)*3,math.sin(t*.9)*2);ev=io((t-LT)/(ST[15]+.3-LT))
    bt=tuple(1+(q-1)*ev for q in(.80,.62,.80));ct=tuple(1+(q-1)*ev for q in(.95,.88,.96));TINT=None;BT=bt if ev>.003 else None;CT=ct if ev>.003 else None
    layer(im,'sky',cx,cy,zm,.12,dx=-t*2.4+30)
    if ev>.004:
        cv2.addWeighted(im,1-.80*ev,GD,.80*ev,0,im)
        for a,b,c,e in SK:addspr(im,GP,a,b-(cy-960)*.12,c*(1+.3*math.sin(t*2.2+e)),.9*io((ev-.55)/.45))
    TINT=BT;layer(im,'mt',cx,cy,zm,.25);layer(im,'pines',cx,cy,zm,.55);layer(im,'ground',cx,cy,zm,1)
    cam=np.array([[zm,0,540-cx*zm],[0,zm,960-cy*zm]],float);I=lambda M:mul(cam,M);sh=lambda x,y,w:over(im,SDW,I(A(x,y,w,w*.55,0,300,100)))
    # ---- lamps
    R0=A(540,850,1,1,0,660,560);over(im,ROPE,I(R0));TINT=None
    for i,(x,y,k) in enumerate(LAMP):
        p=I(R0)@np.array([x,y,1]);on=io((t-LT-.25-.11*i)/.35);pu=.85+.15*math.sin(t*2.6+i*1.3)
        if on>.01:addspr(im,GC[i%5],p[0],p[1],2.1*zm,.62*on*pu);addspr(im,GP,p[0],p[1],.85*zm,.55*on*pu)
    # ---- light from the box
    opn=io((t-OP)/.3);li=opn*(1-.75*io((t-OP-1.2)/2.0))
    if li>.01:p=cam@np.array([BXX,BXY-270,1]);addspr(im,GW,p[0],p[1],4.4*zm,.75*li)
    dance=[E_(14)+.15+.45*i for i in range(4)];fin=[E_(18)-.1,E_(18)+.5]
    bye=ramp(t,ST[18]-.15,DUR+3,.35);cheer=ramp(t,OP+.05,OP+1.9,.25);dn=ramp(t,E_(14)+.05,ST[15]-.1,.25);hug=ramp(t,HT+.2,E_(16)+.5,.3);up=max(cheer,dn,hug*.8);wv=lambda p:max(up*(1.7+.35*math.sin(t*10+p)),bye*(2.0+.35*math.sin(t*9+p)))
    TINT=CT
    # ---- Noori and Pista on their stumps (back row)
    sh(325,1348,.42);sh(832,1348,.42);over(im,STU,I(A(325,1322,.60,.66,0,310,400)));over(im,STU,I(A(832,1322,-.60,.66,0,310,400)))
    u=cl((t-AR[2])/1.25)
    if u>0:
        v=io(u);ox=-170+(325+170)*v;oy=560+(1142-560)*v-120*math.sin(pi*v)*(1-v);fl=1-io((u-.82)/.18);hy,hs=bounce(t,[LAND[2]+.02,ST[8]+.05,OP+.25,OP+.8,ST[15]+.02]+dance+fin,26);br_=.2+fl*(1.3+.75*math.sin(t*30))
        friend(im,cam,'ow',ox,oy+hy,.42,t,n,yawmix(t,[(0,10),(ST[5]+.4,0),(AR[3],15),(E_(6),0),(ST[8]-.1,0),(ST[8]+1.1,13),(OP,10),(ST[10],14),(ST[11],12),(ST[14],8),(ST[15]-.15,0),(ST[16]+.1,10),(ST[18],0)]),max(br_,.2+wv(0)*.85),max(br_,.2+wv(1)*.85,.2+1.4*ramp(t,ST[8]+1.0,E_(8),.3)),hs,-.08*(1-v),max(ramp(t,E_(5)-.3,AR[3]-.1,.2),ramp(t,E_(15)+.02,HT+.1,.2),hug),ph=.9)
    # ---- the present
    wb=sum(math.sin((t-q)*30)*math.exp(-(t-q)*4) if t>q else 0 for q in SHK);sq=-.10*math.sin(pi*cl((t-OP+.25)/.3))+.10*math.sin(pi*cl((t-OP)/.35));bh=-34*sum(math.sin(pi*cl((t-q)/.3)) for q in SHK[1:5:2]+[SHK[4]])
    BM=A(BXX+3*wb,BXY+bh,BS*(1-sq*.6),BS*(1+sq),.030*wb,0,0);sh(BXX,BXY+4,.78)
    lidup=t-OP
    if lidup>0:   # shapes rise from behind the front of the box
        def shp(i):
            x,y,s,r=spos(i,t);b=I(A(x,y,s,s,r,0,0));hl=(i==0 and ramp(t,ST[11]-.1,E_(11)+.5,.3)) or (i==3 and ramp(t,ST[13]-.1,E_(13)+.5,.3)) or (i==4 and .8*io((t-HT-.2)/.6)) or 0
            addspr(im,GP,b[0,2],b[1,2],(6.2*s/.43+2*hl)*zm,.10+.22*hl);over(im,SHP[i],mul(b,A(0,0,1,1,0,310,310)))
        for i in range(5):
            if t>OP+.10+.13*i and t<OP+.62+.13*i:shp(i)
    over(im,BOX,I(mul(BM,A(0,0,1,1,0,312,481))))
    if lidup<1.1:
        q=max(0,lidup);over(im,LID,I(mul(BM if q==0 else A(BXX,BXY+bh,BS,BS,0,0,0),A(330*q,-1.70*260+6-(2600*q-620*q*q if q>0 else 0),1,1,1.5*q,338,338))))
    if t>AR[3]-.05:
        u=cl((t-AR[3])/.95);x_=1240+(832-1240)*io(u)**.9;y_=1420+(1142-1420)*io(u)-300*4*u*(1-u)*.75;hy,hs=bounce(t,[LAND[3]+.02,ST[8]+.12,OP+.2,OP+.75,ST[10]+.02]+[q+.06 for q in dance]+[q+.05 for q in fin],30)
        friend(im,cam,'sq',x_,y_+hy,.43,t,n,yawmix(t,[(0,-14),(ST[6]+.5,0),(AR[4],12),(E_(7),0),(ST[8],-14),(OP,-10),(ST[10]-.15,0),(E_(10)+.1,-14),(ST[12],-12),(ST[14],-12),(ST[15]-.1,-15),(ST[16]+.1,-8),(ST[17],-12),(ST[18],0)]),max(.2+wv(2)*.8,.2+1.3*math.sin(pi*u)),max(.2+wv(3)*.8,.2+1.3*math.sin(pi*u)),hs,0,max(ramp(t,E_(6)-.2,AR[4]-.1,.2),ramp(t,E_(11)+.1,E_(11)+.7,.2),hug),ph=2.1,tail=.08*math.sin(t*8)*(up+bye))
    # ---- front row: Zuzu, Pashmi, Laddu, Boondi
    hy,sq_=bounce(t,[.40,ST[2]+.05]+[a+.5 for a in AR]+[OP+.1,OP+.6,ST[16]+.05]+[q+.03 for q in dance]+fin,46,.42);sh(150,1652,.55)
    yk=[(0,18),(E_(0),14),(ST[1],20),(ST[2]-.15,0),(AR[0]-.05,20),(ST[4]-.5,12),(ST[4]+.6,20),(AR[2],6),(ST[5]+.7,14),(AR[3],18),(ST[8],16),(OP,12),(ST[11],14),(ST[14]-.1,0),(BK[0]-.5,18),(E_(14),14),(ST[15],12),(ST[16]-.15,0),(ST[17],16),(ST[18]-.1,0)]
    zuzu(im,cam,150,1645+hy,.62,t,n,yawmix(t,yk),ramp(t,ST[18]-.2,DUR+3),sq_,0,max(up*.9,ramp(t,.35,1.6,.3)*.6,ramp(t,BK[0]-.3,E_(14),.3)*.6,*[ramp(t,a+.5,a+1.5,.25)*.55 for a in AR]))
    if t>AR[0]-.05:
        x_,y_,s_=come(t,AR[0],1230,402,90);hy,hs=bounce(t,[ST[8]+.08,OP+.15,OP+.65,ST[12]+.02,FLW+1.0]+[q+.04 for q in dance[2:]]+[q+.08 for q in fin],44);jy=rt=js=tw=0
        for j,q in enumerate(BK):
            v=(t-q)/.62;a,b=hop(t,q,(190,205,205)[j],.62);jy+=a;js+=b
            if 0<v<1:g=1 if j%2 else -1;rt+=g*.40*math.sin(2*pi*v)*math.sin(pi*v)**.5;tw+=g*16*math.sin(2*pi*v)
        bk=ramp(t,BK[0]-.05,BK[2]+.7,.2);wl=ramp(t,AR[0],LAND[0],.15);sh(402 if t>LAND[0] else x_,1650,.40);M=mul(cam,A(x_,1640-170+jy,1,1,rt,x_,1640-170+jy))
        y0=1640+y_+hy+jy;yw=yawmix(t,[(0,-16),(ST[3]+.55,0),(AR[1]+.2,15),(E_(4),12),(AR[2]+.2,-14),(E_(5),-8),(AR[3]+.2,14),(ST[8],4),(OP,2),(ST[10],10),(ST[12]-.15,0),(ST[13],10),(ST[14],-12),(BK[0]-.3,0),(FLW-.1,15),(FLW+1.3,0),(ST[17],8),(ST[18]-.1,0)])
        bunny(im,M,'pa',x_,y0,.50,t,n,yw+tw,.25+max(wv(4),1.6*bk),.25+max(wv(5),1.6*bk,ramp(t,FLW+.1,FLW+1.0,.3)*1.1),s_+hs+js,0,-14*wl,-14*wl,.14+.22*bk,.14+.22*bk,2.2,max(ramp(t,E_(3)-.1,AR[1]-.1,.2),ramp(t,BK[0]+.05,BK[2]+.6,.15),ramp(t,FLW+.9,E_(15)+.2,.2),hug))
    fu=cl((t-FLW)/.85)
    if t>AR[1]-.05:
        x_,y_,s_=come(t,AR[1],1230,660,80);hy,hs=bounce(t,[ST[8]+.16,OP+.22,OP+.72,ST[11]+.02]+[q+.08 for q in dance]+[q+.12 for q in fin],40);sh(x_,1650,.38)
        duck(im,cam,x_,1640+y_+hy,.47,t,n,yawmix(t,[(0,-16),(ST[4]+.55,0),(AR[2],-14),(E_(5),-12),(AR[3],14),(AR[4]+.2,16),(E_(7),6),(ST[8],-4),(OP,-2),(ST[11]-.15,0),(ST[12],-14),(ST[13],8),(ST[14]-.1,-16),(E_(14),0),(FLW-.2,-16),(FLW+1.5,0),(ST[17],-8),(ST[18],0)]),.2+max(wv(6),ramp(t,FLW-.35,FLW+.6,.25)*1.8),.2+wv(7),s_+hs,0,max(ramp(t,E_(4)-.2,AR[2],.2),ramp(t,FLW+.5,E_(15)+.2,.2),hug))
    if t>AR[4]-.05:
        x_,y_,s_=come(t,AR[4],1260,912,70);hy,hs=bounce(t,[ST[8]+.1,OP+.18,OP+.68,ST[9]+.03,ST[13]+.02]+[q+.02 for q in dance]+[q+.03 for q in fin],40);sh(x_,1650,.40)
        friend(im,cam,'fw',x_,1640+y_+hy,.49,t,n,yawmix(t,[(0,-16),(ST[7]+.6,0),(ST[8],-15),(OP+.2,-10),(ST[9]-.1,0),(ST[9]+1.3,-12),(ST[13]-.15,0),(ST[14],-16),(E_(14),-4),(ST[15],-14),(ST[16]+.1,0),(ST[17],-14),(ST[18],0)]),.2+wv(8),.2+wv(9),s_+hs,0,max(ramp(t,E_(7)-.2,ST[8]+.3,.2),ramp(t,E_(13)+.1,E_(13)+.8,.2),hug),ph=3.0)
    if fu>0 and t<HT+60:   # the flower: from Laddu's wing to Pashmi's ear
        v=io(fu);ry,_=bounce(t,[FLW+1.0]+[q+.08 for q in fin],44);ay=ry if fu>=1 else 0;z=.34*back(min(1,(t-FLW)/.3));over(im,FL[0],I(A(590+(478-590)*v,1430+(1292-1430)*v-150*4*v*(1-v)*.8+ay+(3*math.sin(t*2.9+2.2) if fu>=1 else 0),z,z,-6*v+.05*math.sin(t*2),FL[0].shape[1]/2,FL[0].shape[0]/2)))
    TINT=BT;layer(im,'near',cx,cy,zm,1);TINT=None
    # ---- shapes in front
    if lidup>0:
        o=[i for i in range(5) if t>=OP+.62+.13*i];top=0 if t<ST[12]+.3 else 3 if t<ST[14]+.3 else 4
        for i in [q for q in o if q!=top]+[q for q in o if q==top]:shp(i)
        u=lidup/1.6
        if u<1:
            p=cam@np.array([BXX,BXY-280,1])
            for z in range(26):an=-pi*(.05+.90*z/25);r=(80+560*eo(u))*(.65+.4*((z*.618)%1));addspr(im,GP,p[0]+r*math.cos(an)*.9,p[1]+r*math.sin(an)+160*u*u,(.5+.5*((z*.37)%1))*zm,.95*(1-io((u-.45)/.55)))
    for q,(x,y) in((ST[11],(540,640)),(ST[13],(540,640)),(HT+.5,(540,628))):
        u=(t-q-.1)/1.3
        if 0<u<1:
            for z in range(18):an=z*pi/9+.4*u;r=(170+200*eo(u))*(.85+.3*((z*.618)%1));p=cam@np.array([x+r*math.cos(an),y+r*math.sin(an),1]);addspr(im,GP,p[0],p[1],(.45+.4*((z*.37)%1)),.95*(1-io((u-.4)/.6)))
    # ---- Jugnu
    jx,jy=jug(t);qx,_=jug(max(0,t-.05));vx=(jx-qx)/.05;TINT=None
    jugnu(im,cam,jx,jy,.40,t,n,yawmix(t,[(0,-24),(ST[1]-.15,0),(E_(1)-.9,-18),(ST[2],-8),(AR[0],0),(AR[3],-10),(ST[8],-24),(OP+.8,0),(ST[11],-10),(ST[12],0),(ST[13],14),(ST[14],-18),(E_(14),0),(ST[15],-16),(ST[16],0)]),max(-.25,min(.25,vx/1900)),.3*up+.35*ev)
    TINT=BT;layer(im,'fg',cx,cy,zm,1.7,dx=d[0],dy=d[1]+max(0,zm-1.02)*560);TINT=None
    for a,b,c,e in PT:
        x_=((a*1200+t*(10+26*c)+40*math.sin(t*.6+e*9))%1200)-60;y_=((b*2000-t*(16+30*e))%2000)-40;addspr(im,GP,x_,y_,.16+.5*c**3,(.35+.4*e)*(.6+.4*math.sin(t*2+e*20)))
    if 0<lidup<3.2:   # confetti out of the box
        for a,c,e,f,k in CRX:
            x_=BXX+a*560*eo(lidup/1.3)+20*math.sin(t*3+e);y_=BXY-270-980*c*lidup+430*lidup*lidup*(1 if lidup<1.14*c else 1)+0;q=1-io((lidup-2.0)/1.1);p=cam@np.array([x_,y_,1])
            if q>.02:over(im,cv2.convertScaleAbs(CONF[k],alpha=q),A(p[0],p[1],1.05*math.cos(t*f+e),1.05,t*f*.5+e,11,15))
    if t>HT:
        for a,b,c,e,f,k in CP_:
            y_=-60-b*1500+(t-HT)*c*1.15
            if -50<y_<1500:q=1-io((y_-1000)/400);M=A(a+34*math.sin(t*f*.6+e),y_,1.05*math.cos(t*f+e),1.05,t*f*.5+e,11,15);over(im,CONF[k] if q>.99 else cv2.convertScaleAbs(CONF[k],alpha=q),M)
    im=finish(im,t,tuple(1+(q-1)*ev for q in(.99,.97,1.0)),1-.6*ev)
    def tx(k,a,b):
        if a<=t<b+.3:put(im,TX[k],.6+.4*back((t-a)/.45),eo((t-a)/.2)*(1-io((t-b)/.3)))
    tx('title',ST[1]+.05,E_(1)+.15)
    # ---- five stars that fill up as the friends arrive
    a0=ST[2]+.35;al=eo((t-a0)/.3)*(1-io((t-OP+.35)/.3))
    if al>.01 and t>a0:
        for i,(x,y) in enumerate(SL):
            b=back((t-a0-.07*i)/.4);q=ST[3+i]+.05;on=io((t-q)/.18);k=.175*b*(1+.45*math.sin(pi*cl((t-q)/.45)))
            if k>.01:
                for S_,o_ in((STAR0,(1-on)*al),(STAR,on*al)):
                    if o_>.01:over(im,S_ if o_>.99 else cv2.convertScaleAbs(S_,alpha=o_),A(x,y+5*math.sin(t*2.2+i),k,k,.08*math.sin(t*1.8+i),299,299))
                if on>.01:addspr(im,GP,x,y,2.0,.30*on*al)
    for i in range(5):tx('n%d'%i,ST[3+i],E_(3+i)+.30)
    tx('red',ST[10]+.1,ST[11]-.25);tx('circle',ST[11]+.15,E_(11)+.50);tx('col',ST[12]+.2,ST[13]-.25);tx('yellow',ST[13]+.15,E_(13)+.50);tx('jump',BK[0]-.05,E_(14)+.55);tx('share',ST[15]+.35,E_(15)+.15);tx('fr',ST[16]+.25,E_(16)+.55);tx('end',ST[17]+.35,DUR+9)
    capdraw(im,t)
    fo=1-io((t-DUR+.35)/.35);return im if fo>.99 else cv2.convertScaleAbs(im,alpha=fo)
if __name__=='__main__':run()

CAST=('pa',)
exec(open('eng.py').read())
exec(open('lines03.py').read())
NL=len(L);D=[len(sf.read(f'au/{i}.wav')[0])/R for i in range(NL)]
PITCH=2.35   # seconds from one number to the next, so that the child can answer
G={0:.7,1:.55,2:.75,13:.85,14:1.1,15:1.7,16:.65,17:1.05,18:.6,19:1.6}
ST=[];x=.3
for i in range(NL):
    ST.append(x);x+=PITCH if 3<=i<=12 else D[i]+G[i]
DUR=59.0;print('natural end',round(x,2)) if 'build' in sys.argv else 0;N=int(DUR*F)
E_=lambda i:ST[i]+D[i]
C0=[ST[3+i]-.08 for i in range(10)];FLY=1.45
DAWN=ST[15]+1.75;WAVE=ST[13]+.2
fx=[[ST[1]+2.2,'sparkle'],[WAVE,'sparkle'],[WAVE+.7,'sparkle'],[ST[14]+.3,'pop'],[DAWN+.4,'sparkle'],[DAWN+1.3,'sparkle'],[E_(16),'sparkle'],[E_(19),'sparkle']]+[[q,'pop'] for q in C0]+[[q+FLY+.5,'sparkle'] for q in C0]+[[ST[13],'hop'],[ST[16]+1.2,'hop']]
json.dump(dict(dur=DUR,st=ST,fx=fx,mystery=[999,999],bpm=84,tr=-3,lead=10,gain={}),open('tl.json','w'))
envs()
YE=((1,.86,.25),(1,.55,.08));OL=(.42,.17,.04,1);NV=(.10,.10,.35,1);WH=((1,1,1),(1,.93,.75));LB=((.80,.90,1),(.42,.62,1))
def texts():
    return dict(title=textlayer([('Zuzu & Jugnu',250,84,*YE,NV),("Let's Count the Stars!",352,90,*WH,NV)]),ten=textlayer([('10 stars!',560,136,*YE,NV)]),
     far=textlayer([('Far away!',610,112,*LB,NV)]),sun=textlayer([('The Sun is',270,128,*WH,OL),('a star!',420,160,*YE,OL)]),near=textlayer([('Our closest star',345,112,*YE,OL)]),
     end=textlayer([('Next episode',270,76,*WH,OL),('The Rainbow',392,126,(1,.62,.76),(.95,.3,.52),OL),('Adventure!',524,132,(.55,.95,.95),(.08,.58,.72),(.02,.2,.28,1))]))
STAR=None
def num(k):
    a=np.zeros((300,300,4),np.uint8);c=C.Context(C.ImageSurface.create_for_data(memoryview(a).cast('B'),C.FORMAT_ARGB32,300,300,1200));c.select_font_face('Comic Relief',0,1);sz=210 if k<10 else 170;c.set_font_size(sz);e=c.text_extents(str(k));X,Y=150-e[0]-e[2]/2,150-e[1]-e[3]/2;c.set_line_join(1)
    c.move_to(X,Y);c.text_path(str(k));c.set_line_width(sz*.17);c.set_source_rgba(.50,.20,.02,1);c.stroke();c.move_to(X,Y);c.text_path(str(k));c.set_source_rgb(1,1,1);c.fill();return a
NUM=[num(k) for k in range(1,11)]
def sunspr(r=260):
    y,x=np.mgrid[-r:r,-r:r]/r*1.02;d=np.hypot(x,y);a=np.clip((1-d)*r/2.5,0,1)[...,None];c0,c1=np.array([150,238,255.]),np.array([40,176,255.]);k=np.clip(np.hypot(x+.22,y+.28)/1.25,0,1)[...,None]**1.5;return np.clip(np.dstack([(c0*(1-k)+c1*k)*a,255*a]),0,255).astype(np.uint8)
SUN=sunspr();r_=400;yy,xx=np.mgrid[-r_:r_,-r_:r_]/r_;dd=np.hypot(xx,yy);RAY=np.clip((np.clip(.5+.5*np.cos(np.arctan2(yy,xx)*14),0,1)**2)*np.clip(1-dd,0,1)**1.3,0,1)[...,None]*np.array([70,170,235.]);RAY=np.dstack([RAY,RAY[...,0]*0]).astype(np.uint8)
def grad(top,mid,bot):
    y=np.linspace(0,1,H)[:,None];t_,m_,b_=(np.array(q,float) for q in(top,mid,bot));g=np.where(y<.32,t_+(m_-t_)*(y/.32),m_+(b_-m_)*np.clip((y-.32)/.30,0,1));n=np.random.default_rng(3).normal(0,.7,(H,W,3));return np.clip(g[:,None,:]+n,0,255).astype(np.uint8)
GD=grad((128,62,74),(168,112,176),(130,170,250));GN=grad((66,24,14),(112,48,30),(158,92,62))
SL=[(150+195*(i%5),(185 if i<5 else 345)+[0,-22,-30,-22,0][i%5]) for i in range(10)]
CAMK=[(0,482,1075,1.30),(1.9,488,1060,1.27),(ST[1]+.7,540,970,1.03),(ST[2],540,970,1.05),(ST[3]-.2,540,965,1.0),(E_(12),540,965,1.04),(ST[13]+.6,540,960,1.02),(E_(13),540,960,1.03),(ST[14]+.5,540,965,1.0),(DAWN,540,960,1.02),(ST[16]-.25,540,955,1.0),(ST[16]+.5,485,1040,1.17),(E_(16),482,1045,1.20),(ST[17]+.6,540,960,1.0),(DUR,540,960,1.05)]
# light keys: (time, night-sky alpha, dusk share, background tint bgr, character tint bgr)
LK=[(0,.80,1,.74,.60,.80,.90,.82,.93),(1.6,.80,1,.74,.60,.80,.90,.82,.93),(ST[2]-.3,.90,0,.56,.36,.30,.88,.72,.69),(DAWN,.90,0,.56,.36,.30,.88,.72,.69),(DAWN+2.6,0,0,.80,.92,1.0,.90,.96,1.0),(DUR,0,0,.92,.98,1.0,.97,.99,1.0)]
def jug(t):
    K=[(0,690,760),(1.4,700,775),(ST[1]+.2,700,800),(ST[1]+2.0,700,800),(ST[1]+3.0,840,640),(ST[2]+.8,825,790)]
    for q in C0:K+=[(q-.25,825,790),(q+.12,775,715),(q+.75,825,790)]
    K+=[(ST[13],825,790),(ST[13]+.9,700,820),(ST[14]-.1,810,850),(E_(14),810,850),(ST[15]+.7,770,840),(DAWN,770,840),(DAWN+1.3,835,820),(DUR,835,820)]
    q=keyp(t,K);return q[0]+13*math.sin(t*1.5),q[1]+15*math.sin(t*2.3)
def star(im,x,y,s,a,rot,k,gl=1,nr=0):
    if s<.012 or a<.02:return
    addspr(im,GW,x,y,s*3.0,.55*a*gl);q=STAR if a>.99 else cv2.convertScaleAbs(STAR,alpha=a);over(im,q,A(x,y,s,s,rot,299,299))
    if k:q=NUM[k-1] if a>.99 else cv2.convertScaleAbs(NUM[k-1],alpha=a);over(im,q,A(x,y+s*14,s*.86,s*.86,nr,150,150))
def frame(n):
    global TINT,STAR
    if STAR is None:STAR=np.clip(L_('p_star'),0,255).astype(np.uint8);globals()['MOON']=np.clip(L_('p_moon'),0,255).astype(np.uint8)
    t=n/F;im=np.zeros((H,W,3),np.uint8);cx,cy,zm=keyp(t,CAMK);d=(math.sin(t*.7)*3,math.sin(t*.9)*2);lk=keyp(t,LK);na,du=lk[:2];bt,ct=tuple(lk[2:5]),tuple(lk[5:8]);day=1-na/.9 if t>DAWN else 0
    TINT=(.90+.10*day,.92,1.) if t>DAWN else None
    layer(im,'sky',cx,cy,zm,.12,dx=-t*2.4+60);TINT=None
    if na>.004:g=GN if du<.004 else GD if du>.996 else cv2.addWeighted(GD,du,GN,1-du,0);cv2.addWeighted(im,1-na,g,na,0,im)
    # ---- moon, then the ten stars, then the Sun, all behind the mountains
    ni=io((t-2.2)/2.6)*(1-io((t-DAWN)/1.5));sf_=1-io((t-DAWN-.1)/1.7)
    if ni>.02:
        mx,my=165,515+(1-io((t-2.2)/2.8))*110;addspr(im,GW,mx,my,2.0,.38*ni);over(im,cv2.convertScaleAbs(MOON,alpha=ni),A(mx,my,.36,.36,.38+.03*math.sin(t*.7),253,253))
    if t>DAWN:
        u=eo((t-DAWN)/3.4);sx=600-(cx-540)*.25*zm;sy=960+(1120-545*u-960)*zm-(cy-960)*.25*zm;p=1+.02*math.sin(t*2.2);q=io((t-DAWN)/1.2)
        addspr(im,GW,sx,sy,5.0*zm*p,.34*q);c_,s_=math.cos(t*.12),math.sin(t*.12);k=1.55*zm*p;M=np.array([[c_*k,-s_*k,sx-(c_-s_)*400*k],[s_*k,c_*k,sy-(s_+c_)*400*k]]);cv2.add(im,cv2.convertScaleAbs(cv2.warpAffine(RAY,M,(W,H))[...,:3],alpha=.6*q),im)
        over(im,SUN,A(sx,sy,.62*zm*p,.62*zm*p,0,260,260))
    TINT=bt;layer(im,'mt',cx,cy,zm,.25);layer(im,'pines',cx,cy,zm,.55);layer(im,'ground',cx,cy,zm,1);TINT=None
    cam=np.array([[zm,0,540-cx*zm],[0,zm,960-cy*zm]],float);jx,jy=jug(t);jc=cam@np.array([jx,jy+125,1])
    addspr(im,GW,jc[0],jc[1]+430*zm,5.2*zm,.20*(1-day))   # his light on the grass
    TINT=ct
    # ---- Zuzu and Pashmi
    hy=sq=0
    for q,h in((ST[0]-.1,40),(C0[0],70),(C0[3],70),(C0[6],70),(C0[9],95),(ST[13],70),(ST[13]+.75,70),(ST[16]+1.2,95),(ST[19],60)):a,b=hop(t,q,h,.45);hy+=a;sq+=b
    yw=yawmix(t,[(0,-14),(.8,14),(ST[0]+1.5,0),(ST[1]+.1,18),(ST[1]+3.0,8),(ST[2]+.1,20),(ST[3]-.3,0)]+[(q-.2+.0,[0,16][i%2]) for i,q in enumerate(C0)]+[(ST[13]-.1,14),(ST[14]-.1,16),(ST[15],18),(DAWN+.5,12),(ST[16]-.15,0),(ST[17]-.1,18),(ST[18]+.2,14),(ST[19]-.15,0)])
    wa=max(ramp(t,ST[13]+.0,E_(13)+.2,.3)*.8,ramp(t,ST[16]+1.1,E_(16)+.4,.3)*.9,*[ramp(t,C0[i],C0[i]+.7,.25)*.8 for i in(0,3,6,9)])
    zuzu(im,cam,300,1645+hy,.80,t,n,yw,ramp(t,ST[19]-.2,DUR+3),sq,-.05*ramp(t,.2,2.0,.4),wa)
    ph=ps=0
    for q,h in((ST[2],55),(C0[1],65),(C0[4],65),(C0[7],65),(C0[9],80),(ST[13],60),(ST[13]+.8,60),(ST[16]+1.3,70),(ST[19]+.1,50)):a,b=hop(t,q,h,.42);ph+=a;ps+=b
    pu=max(ramp(t,ST[2],E_(2),.3),ramp(t,ST[13],E_(13)+.2,.3),ramp(t,C0[9],C0[9]+.8,.25),*[ramp(t,C0[i],C0[i]+.7,.25) for i in(1,4,7)])*2.0;wv=ramp(t,ST[19]-.15,DUR+3)
    bunny(im,cam,'pa',800,1650+ph,.60,t,n,yawmix(t,[(0,-14),(ST[1],-6),(ST[2]-.2,0),(ST[3]-.2,-14),(C0[1]-.25,0),(C0[2]-.25,-12),(C0[4]-.25,0),(C0[5]-.25,-12),(C0[7]-.25,0),(C0[8]-.25,-12),(ST[13]-.25,0),(ST[14],-8),(ST[15],-10),(ST[16],-15),(ST[17],-4),(ST[19]-.2,0)]),.25+pu,.25+max(pu,wv*(2.2+.35*math.sin(t*9))),ps,0,0,0,.14,.14,2.2,ramp(t,E_(13)-.1,ST[14]+.2,.3))
    TINT=bt;layer(im,'near',cx,cy,zm,1);TINT=None
    # ---- stars: each one pops up big with its number, then flies to its place in two rows of five
    order=[i for i in range(10) if i!=7]+[7]
    for i in order:
        q=t-C0[i]
        if q<0:continue
        u=io((q-FLY)/.65);s=.60*back(q/.42)*(1-u)+.235*u;xs,ys=SL[i];x_=540+(xs-540)*u;y_=585+(ys-585)*u-60*math.sin(pi*u);tw=1+.035*math.sin(t*3+i*1.7);rot=.10*math.sin(t*1.6+i)*(1-.4*u)+2*pi/5*u*(1 if xs>540 else -1)
        w=(t-WAVE-.09*i)/.55;s*=1+.35*(math.sin(pi*w) if 0<w<1 else 0);y_-=26*(math.sin(pi*w) if 0<w<1 else 0)
        if i==7 and t>ST[14]-.2:   # star 8 comes near, then goes very far away
            a=io((t-ST[14]+.15)/.85);b=io((t-ST[14]-1.0)/1.75);c=io((t-E_(14)-.15)/.7);s=s*(1-a)+.66*a;s=s*(1-b)+.035*b;s=s*(1-c)+.235*c;x_=x_*(1-a)+540*a;y_=y_*(1-a)+(600-125*b)*a;x_=x_*(1-c)+xs*c;y_=y_*(1-c)+ys*c
        fl=1+.8*math.exp(-max(0,q-FLY-.6)*3)*(q>FLY+.6)
        star(im,x_,y_,s*tw,sf_,rot,i+1,fl,.07*math.sin(t*1.6+i))
        if 0<q<1.3:
            for z in range(10):
                an=z*2*pi/10+i;r=(110+190*eo(q/1.1));addspr(im,GP,x_+r*math.cos(an),y_+r*math.sin(an),.34*(1-q/1.3)+.04,.85*(1-q/1.3))
    # ---- Jugnu
    qx,_=jug(max(0,t-.05));vx=(jx-qx)/.05;gl=.35*ramp(t,ST[1]+1.9,ST[2],.35)+.5*max([ramp(t,q-.1,q+.5,.2) for q in C0]);TINT=tuple(min(1,c+.10) for c in ct)
    jugnu(im,cam,jx,jy,.50,t,n,yawmix(t,[(0,-20),(ST[1]-.1,-22),(ST[1]+1.9,0),(ST[2],-10),(C0[0]-.3,-22),(C0[2]-.25,0),(C0[3]-.3,-22),(C0[5]-.25,0),(C0[6]-.3,-22),(C0[8]-.25,0),(C0[9]-.3,-22),(ST[13],-8),(ST[14]-.2,0),(DAWN-.1,-24),(ST[17]-.2,0)]),max(-.25,min(.25,vx/1900)),gl);TINT=None
    addspr(im,GP,jc[0],jc[1],3.6*zm,.55*(1-day))   # his tail stays bright at night
    TINT=bt;layer(im,'fg',cx,cy,zm,1.7,dx=d[0],dy=d[1]+max(0,zm-1.02)*560);TINT=None
    for a,b,c,e in PT:   # small glowing dust, only low over the grass, so it is never taken for a star
        x_=((a*1200+t*(10+26*c)+40*math.sin(t*.6+e*9))%1200)-60;y_=((b*2000-t*(16+30*e))%2000)-40;addspr(im,GP,x_,y_,.16+.45*c**3,(.35+.4*e)*(.6+.4*math.sin(t*2+e*20))*io((y_-1000)/200))
    im=finish(im,t,(1,1,1),day*.55)
    def tx(k,a,b):
        if a<=t<b+.3:put(im,TX[k],.6+.4*back((t-a)/.45),eo((t-a)/.2)*(1-io((t-b)/.3)))
    tx('title',ST[1]+.1,ST[2]+.2);tx('ten',ST[13]+.1,E_(13)+.2);tx('far',ST[14]+1.35,E_(14)+.35);tx('sun',ST[15]+2.0,ST[16]-.1);tx('near',ST[17]+.45,E_(17)+.3);tx('end',ST[18]+.5,DUR+9)
    capdraw(im,t)
    fo=1-io((t-DUR+.35)/.35);return im if fo>.99 else cv2.convertScaleAbs(im,alpha=fo)
if __name__=='__main__':run()

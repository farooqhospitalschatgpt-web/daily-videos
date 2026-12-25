CAST=('pa','ma')
exec(open('eng.py').read())
exec(open('lines02.py').read())
NL=len(L);D=[len(sf.read(f'au/{i}.wav')[0])/R for i in range(NL)]
# gap after each line; lines 6-7 and 8-9 are said together
G={0:.8,1:1.7,2:.7,3:.65,4:.75,5:.4,6:0,7:2.2,8:0,9:1.4,10:.85,11:.45,12:3.0,13:1.3,14:.8,15:.95,16:.6,17:1.6}
ST=[];x=.35
for i in range(NL):
    ST.append(x);x=x+.02 if i in(6,8) else x+D[i]+G[i]
DUR=59.5;print('natural end',round(x,2)) if 'build' in sys.argv else 0;N=int(DUR*F)
E_=lambda i:ST[i]+D[i]
PUP=E_(1)-.55;PHOP=E_(1)+.35;CALL=ST[6];RISE=ST[11]-.25;MGO=E_(12)+.15;MH=[MGO+q*.62 for q in range(4)];MIN=MH[3]+.55;SIDE=MGO+.25;HUG=MIN+.15
hz=[PHOP]+MH+[SIDE,HUG,ST[13]-.0]
fx=[[.15,'rustle'],[1.35,'rustle'],[PUP,'pop'],[PHOP,'hop'],[E_(2)+.1,'sparkle'],[ST[4]+.9,'pop'],[ST[4]+1.7,'pop'],[ST[5]+.8,'pop'],[RISE,'pop'],[RISE+.5,'sparkle'],[HUG+.4,'sparkle'],[HUG+1.1,'sparkle'],[E_(17),'sparkle']]+[[q,'hop'] for q in MH+[SIDE]]+[[ST[15]+q,'pop'] for q in(.75,2.0)]
json.dump(dict(dur=DUR,st=ST,fx=fx,mystery=[999,999],bpm=96,tr=5,lead=11,gain={'11':.8,'7':.55,'9':.55}),open('tl.json','w'))
envs()
YE=((1,.86,.25),(1,.55,.08));OL=(.42,.17,.04,1);PK=((1,.62,.76),(.95,.3,.52));TE=((.45,.95,.9),(.05,.62,.6));WH=((1,1,1),(1,.93,.75))
def texts():
    return dict(title=textlayer([('Zuzu & Jugnu',250,84,*YE,OL),('The Lost Baby Bunny',352,92,*WH,OL)]),name=textlayer([('Pashmi',330,160,*TE,(.02,.2,.25,1))]),mama=textlayer([('MAMA!',420,230,*PK,OL)]),
     stop=textlayer([('1. Stop',225,112,*YE,OL)]),stay=textlayer([('2. Stay in one place',345,96,*WH,OL)]),call=textlayer([('3. Call out loud',470,104,*PK,OL)]),
     stay2=textlayer([('Stay in one place',345,108,*WH,OL)]),call2=textlayer([('Call out loud',480,120,*PK,OL)]),
     end=textlayer([('Next episode',300,76,*WH,OL),("Let's Count",422,124,*YE,OL),('the Stars!',556,132,(.75,.85,1),(.35,.5,1),(.10,.10,.35,1))]))
def heart():
    a=np.zeros((120,120,4),np.uint8);c=C.Context(C.ImageSurface.create_for_data(memoryview(a).cast('B'),C.FORMAT_ARGB32,120,120,480));c.move_to(60,102);c.curve_to(-20,45,25,0,60,36);c.curve_to(95,0,140,45,60,102);g=C.LinearGradient(0,10,0,105);g.add_color_stop_rgb(0,1,.62,.74);g.add_color_stop_rgb(1,.95,.26,.45);c.set_source(g);c.fill();return a
HE=heart();HR=random.Random(4);HP=[(HR.uniform(-190,190),HR.uniform(.35,.8),HR.random()*6,.13*i) for i in range(12)]
MX0,MY0=665,1108   # far side of the hill
PX0,PX1,PX2=905,835,858
CAMK=[(0,665,1100,1.34),(2.6,680,1100,1.42),(ST[1]+.6,650,1010,1.12),(PHOP,650,1010,1.12),(ST[2]-.1,700,1120,1.30),(E_(2),715,1125,1.38),(ST[3]+.45,560,1000,1.10),(E_(3),560,1000,1.13),(ST[4]+.45,620,960,1.16),(E_(4),620,965,1.20),(ST[5]+.6,540,985,1.05),(CALL-.3,550,1000,1.09),(CALL+.35,560,1010,1.16),(E_(9)+.2,560,1005,1.12),(ST[10]+.75,800,1235,1.62),(E_(10)+.1,795,1230,1.70),(RISE+.75,700,1075,1.52),(E_(11)+.1,700,1075,1.52),(ST[12]+.9,700,1110,1.42),(E_(12),695,1105,1.40),(MGO+1.0,560,1000,1.06),(MIN,570,1000,1.06),(ST[13]+.6,665,1090,1.28),(E_(13),668,1090,1.33),(ST[14]+.8,555,990,1.06),(E_(14),555,990,1.08),(ST[15]+.5,540,970,1.0),(DUR,540,960,1.04)]
def jug(t):
    q=keyp(t,[(0,560,800),(1.2,600,800),(ST[1],640,810),(PHOP-.1,640,800),(PHOP+.7,540,850),(ST[2]+.8,540,860),(ST[4]-.3,620,805),(E_(5),620,805),(ST[10]-.1,620,790),(ST[10]+1.0,560,1010),(RISE-.1,560,1010),(RISE+.8,425,900),(MGO-.75,425,850),(MGO+.05,690,560),(MGO+.95,905,775),(DUR,905,800)]);return q[0]+13*math.sin(t*1.5),q[1]+15*math.sin(t*2.3)
def frame(n):
    t=n/F;im=np.zeros((H,W,3),np.uint8);cx,cy,zm=keyp(t,CAMK);d=(math.sin(t*.7)*3,math.sin(t*.9)*2)
    layer(im,'sky',cx,cy,zm,.12,dx=-t*2.4+60);layer(im,'mt',cx,cy,zm,.25);layer(im,'pines',cx,cy,zm,.55)
    cam=np.array([[zm,0,540-cx*zm],[0,zm,960-cy*zm]],float)
    # ---- Mama: ears rise behind the hill, then she hops over to Pashmi
    mhy=msq=0;w=0
    for i,q in enumerate(MH):
        a,b=hop(t,q,[200,100,105,95][i],.55);mhy+=a;msq+=b;w+=io((t-q)/.55)/4
    up=io((t-RISE)/.8)*.62+io((t-ST[11]-.55)/.7)*.38;peek=(1-up)*360
    mx=MX0+(566-MX0)*w;msc=.30+(.77-.30)*w;my=MY0+150*(1-min(1,w*4))+(1618-MY0)*w+peek
    front=t>MH[0]+.27
    def mama():
        if t<RISE-.05:return
        hug=io((t-HUG)/.5);tk=ENV['M'][n]
        wv=ramp(t,ST[11]+.6,MGO,.4);wl=ramp(t,ST[17]-.1,DUR+3)
        bunny(im,cam,'ma',mx,my+mhy,msc,t,n,yawmix(t,[(0,8),(MGO,10),(MIN,16),(ST[14]+.1,-8),(ST[15]-.1,0)]),.25+wl*(2.25+.3*math.sin(t*8)),.25+max(wv*(2.2+.3*math.sin(t*8.5)),hug*.75),msq,.05*hug*(1-io((t-ST[15]+.3)/.6)),0,18*hug,.14,.14,1.1,ramp(t,HUG+.35,ST[13]-.15,.3))
    if not front:mama()
    layer(im,'ground',cx,cy,zm,1)
    # ---- Pashmi
    ph,ps=hop(t,PHOP,430,.8);w1=io((t-PHOP)/.8);b_,c_=hop(t,HUG,70,.42);ph+=b_;ps+=c_
    for q in(E_(12)-.75,E_(12)-.3):b_,c_=hop(t,q,60,.38);ph+=b_;ps+=c_
    pu=io((t-PUP)/.6);px=PX0+(PX1-PX0)*w1+(PX2-PX1)*io((t-HUG)/.42);py=1560+(1-pu)*85+90*w1+ph;psc=.54
    sad=ramp(t,PUP,ST[5],.8)*(1-.55*io((t-ST[3]-.6)/1.0));hap=io((t-ST[12])/.5);wig=ramp(t,.2,2.4,.3)
    eL=keyp(t,[(0,0),(.3,0),(.8,-60),(1.3,-60),(1.8,10),(2.3,0),(ST[10]+1.6,0),(ST[10]+2.2,-62),(E_(10)-.8,-62),(RISE,-20),(ST[11]+.3,-66),(E_(12),-60),(MIN,0),(DUR,0)])[0]
    eR=keyp(t,[(0,0),(.9,0),(1.4,60),(1.9,60),(2.4,0),(ST[10]+2.3,0),(ST[10]+2.9,64),(E_(10)-.2,64),(ST[11]+.1,30),(ST[11]+.55,-62),(E_(12),-58),(MIN,0),(DUR,0)])[0]
    cal=max(ramp(t,CALL-.15,E_(7)+.1,.2),ramp(t,ST[8]-.15,E_(9)+.1,.2));wv=ramp(t,ST[2]+.05,ST[2]+1.1,.3);wv2=ramp(t,ST[17]-.1,DUR+3)
    def pash():bunny(im,cam,'pa',px,py,psc,t,n,yawmix(t,[(0,-10),(ST[2]-.2,0),(ST[3]+.1,-15),(ST[4]+.1,-9),(ST[5]+.1,-15),(CALL-.35,0),(ST[10]+.1,-12),(ST[10]+1.0,0),(ST[11]+.3,-14),(ST[12]+.2,0),(E_(12)-.1,-14),(ST[14]-.1,-16),(ST[15]-.1,0)]),.25+cal*1.95,.25+cal*1.95+max(wv,wv2)*(2.2+.35*math.sin(t*9)),ps,-.03*io((t-HUG-.2)/.5)*(1-io((t-ST[14]+.2)/.4)),eL,eR,.13+.30*sad-.05*hap,.13+.30*sad-.05*hap,2.2,ramp(t,HUG+.35,ST[13]-.3,.3))
    sh=sum(math.sin((t-q)*36)*math.exp(-(t-q)*4)*(1 if t>q else 0) for q in(.15,1.35,PHOP));bx,by,bs=940,1560,.86
    inb=t<PHOP+.4
    if inb:   # nothing of her may show under the bush
        yc=max(0,min(H,int(960+(1400-cy)*zm)));keep=im[yc:].copy();pash();im[yc:]=keep
    over(im,BUSH,mul(cam,A(bx+sh*5,by,bs*(1+.02*sh),bs*(1-.02*sh),.010*sh,460,500)))
    # ---- Zuzu
    zx=318+(188-318)*io((t-SIDE)/.5);hy,sq=hop(t,SIDE,80,.5)
    for q,h in((ST[0]-.2,45),(CALL,60),(ST[8],60),(ST[15],70)):a,b=hop(t,q,h,.42);hy+=a;sq+=b
    yw=yawmix(t,[(0,18),(.9,4),(ST[0]+D[0]*.7,20),(ST[2]+.1,22),(ST[3]+1.4,10),(ST[4],16),(ST[5]-.05,0),(ST[5]+.9,18),(CALL-.35,0),(ST[10],16),(ST[11]+.4,20),(ST[13]-.2,20),(ST[14]+.2,18),(ST[15]-.15,0),(ST[16],14),(ST[17]-.15,0)])
    zuzu(im,cam,zx,1645+hy,.80,t,n,yw,max(ramp(t,ST[3]+.6,ST[3]+1.7),ramp(t,ST[17]-.2,DUR+3)),sq,.05*ramp(t,.1,2.2,.5),max(cal*.8,ramp(t,HUG+.1,HUG+1.5,.35)*.7))
    if front:mama()
    if not inb:pash()
    layer(im,'near',cx,cy,zm,1)
    # ---- Mama's call travels to the ears
    for k in range(4):
        u=(t-ST[11]-.12-.28*k)/1.0
        if 0<u<1:
            r=int((40+165*u)*zm);c0=cam@np.array([MX0,1040,1]);al=.75*math.sin(pi*u)**.7;o=im.copy();cv2.ellipse(o,(int(c0[0]),int(c0[1])),(r,r),0,-15,75,(150,90,30),max(5,int(17*zm*(1-.3*u))),cv2.LINE_AA);cv2.ellipse(o,(int(c0[0]),int(c0[1])),(r,r),0,-15,75,(215,245,255),max(3,int(10*zm*(1-.3*u))),cv2.LINE_AA);cv2.addWeighted(o,al,im,1-al,0,im)
    # ---- hearts
    if HUG+.3<t<HUG+5:
        for a,b,c,e in HP:
            u=(t-HUG-.35-e)/2.3
            if 0<u<1:k=b*zm*1.15*back(u/.2);M=mul(cam,A(560+a*1.1+22*math.sin(t*2+c),1010-330*u,k/zm,k/zm,.2*math.sin(t*2+c),60,60));q=1-io((u-.65)/.35);over(im,HE if q>.99 else cv2.convertScaleAbs(HE,alpha=q),M)
    # ---- Jugnu
    jx,jy=jug(t);qx,_=jug(max(0,t-.05));vx=(jx-qx)/.05;gl=.6*ramp(t,ST[4]+.1,E_(4),.35)+.5*ramp(t,HUG,HUG+2,.4)
    for k in range(1,18):
        if t-k*.035>0 and abs(vx)>40:
            x_,y_=jug(t-k*.035);p=cam@np.array([x_+10*math.sin(k*3.1),y_+130+k*4+8*math.cos(k*5),1]);addspr(im,GP,p[0],p[1],.5*(1-k/18)+.08,.75*(1-k/18)*min(1,(abs(vx)-40)/80))
    jugnu(im,cam,jx,jy,.50,t,n,yawmix(t,[(0,20),(ST[1]-.1,24),(ST[2],28),(ST[4]-.2,0),(ST[5],-20),(CALL-.35,0),(ST[10]-.2,0),(ST[10]+1.2,30),(ST[11]+.3,20),(MGO,0),(MIN,-24),(ST[15],-14),(ST[16]-.15,0)]),max(-.25,min(.25,vx/1900)),gl)
    layer(im,'fg',cx,cy,zm,1.7,dx=d[0],dy=d[1]+max(0,zm-1.02)*560)
    for a,b,c,e in PT:
        x_=((a*1200+t*(10+26*c)+40*math.sin(t*.6+e*9))%1200)-60;y_=((b*2000-t*(16+30*e))%2000)-40;addspr(im,GP,x_,y_,.16+.55*c**3,(.35+.4*e)*(.6+.4*math.sin(t*2+e*20)))
    s=io((t-ST[10])/(DUR-ST[10]-6));im=finish(im,t,(1-.26*s,1-.13*s,1))   # the light slowly turns to sunset
    def tx(k,a,b):
        if a<=t<b+.3:put(im,TX[k],.6+.4*back((t-a)/.45),eo((t-a)/.2)*(1-io((t-b)/.3)))
    tx('title',ST[1]+.1,PHOP+.35);tx('name',ST[2]+.55,E_(2)-.6);tx('stop',ST[4]+.85,CALL-.45);tx('stay',ST[4]+1.55,CALL-.45);tx('call',ST[5]+.05,CALL-.45);tx('mama',CALL-.02,E_(9)+.15)
    tx('stay2',ST[15]+.75,E_(15)+.1);tx('call2',ST[15]+1.9,E_(15)+.1);tx('end',ST[16]+.55,DUR+9)
    capdraw(im,t)
    fo=1-io((t-DUR+.35)/.35);return im if fo>.99 else cv2.convertScaleAbs(im,alpha=fo)
if __name__=='__main__':run()

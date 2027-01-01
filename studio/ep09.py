CAST=('ma','du')
exec(open('eng.py').read())
exec(open('lines09.py').read())
captions.__defaults__=(20,)
NL=len(L);D=[len(sf.read(f'au/{i}.wav')[0])/R for i in range(NL)]
G={0:.85,1:.45,2:1.45,3:1.25,4:.95,5:1.40,6:1.75,7:.45,8:1.55,9:1.95,10:2.25,11:2.55,12:1.45,13:1.15,14:1.65,15:.90,16:1.6}
ST=[];x=.60
for i in range(NL):ST.append(x);x+=D[i]+G[i]
DUR=59.0;print('natural end',round(x,2)) if 'build' in sys.argv else 0;N=int(DUR*F)
E_=lambda i:ST[i]+D[i]
def words(i,n,fall):
    """start times of n words with pauses between them (one, two, three / the five shapes)"""
    a=np.abs(sf.read(f'au/{i}.wav')[0]);e=np.convolve(a,np.ones(1300)/1300,'same')>.02;on=[k/R for k in range(1,len(e)) if e[k] and not e[max(0,k-4200):k].any()]
    return [ST[i]+q for q in (on if len(on)==n else [D[i]*f for f in fall])]
W3=words(8,3,(.02,.34,.66));W5=words(14,5,(.02,.20,.40,.66,.84))
SL=(5,6,7,9,10)                                    # the line in which each shape is shown
IN=[ST[i]-.55 for i in SL];OUT=[E_(5)+.75,E_(6)+1.20,E_(8)+.85,E_(9)+1.35,E_(10)+.75]   # comes to the middle / goes to its place
SW_=E_(10)+1.0;RV=ST[12]-.30                       # clouds sweep by, the star hides; the star is found
SQ=[ST[6]+D[6]*.55+.30*i for i in range(4)];SP=[ST[9]+D[9]*.62+.27*i for i in range(5)]
fx=[[.10,'sparkle'],[ST[2]+.2,'sparkle'],[E_(3)-.3,'rustle'],[ST[3]+.2,'rustle'],[SW_+.1,'rustle'],[SW_+.5,'rustle'],[RV,'pop'],[RV+.1,'sparkle'],[ST[13]-.1,'pop'],[E_(14)+.1,'sparkle'],[ST[15]+.4,'sparkle'],[E_(16),'sparkle'],[E_(10)+.1,'sparkle'],[ST[5]+.5,'sparkle']]+[[q+.25,'pop'] for q in IN]+[[q,'pop'] for q in W3+W5+SQ+SP]
json.dump(dict(dur=DUR,st=ST,fx=fx,mystery=[999,999],bpm=112,tr=4,lead=71,gain={},amb=[[0,DUR,'breeze'],[0,DUR,'birds']]),open('tl.json','w'))
envs()
YE=((1,.86,.25),(1,.55,.08));OL=(.42,.17,.04,1);NV=(.10,.10,.35,1);WH=((1,1,1),(1,.93,.75));LB=((.75,.92,1),(.22,.60,1));PK=((1,.72,.84),(1,.32,.58));RD=((1,.62,.58),(.95,.16,.24));BL=((.62,.82,1),(.10,.44,1));GN=((.80,1,.50),(.20,.70,.22));DP=(.35,.04,.12,1);DG=(.05,.24,.08,1)
NAM=('Circle','Square','Triangle','Star','Heart');SC=((RD,DP),(BL,NV),(GN,DG),(YE,OL),(PK,DP));RGB=((240,52,74),(43,134,255),(63,191,69),(255,200,30),(255,95,162))
def texts():
    d=dict(title=textlayer([('Zuzu & Jugnu',235,80,*YE,NV),('The Great Balloon',350,110,*LB,NV),('Adventure',490,136,*YE,OL)]),who=textlayer([('Who is hiding?',255,118,*LB,NV)]),
     warm=textlayer([('Warm air rises',235,112,*YE,OL)]),end=textlayer([('Next episode',235,76,*WH,OL),('The Big Friendship',345,104,*PK,DP),('Celebration',475,130,*YE,OL)]))
    for i,n in enumerate(NAM):d['s%d'%i]=textlayer([(n,240,150,*SC[i][0:1][0],SC[i][1])])
    for i in range(3):d['n%d'%i]=textlayer([(str(i+1),435,190,*WH,DG)])
    return d
def shape(i,n=240):   # same outlines as in balloon.py
    if i==0:return[(math.cos(a),math.sin(a)) for a in np.linspace(0,2*pi,n,False)]
    if i==4:return []
    if i==1:P=[(-.92,-.92),(.92,-.92),(.92,.92),(-.92,.92)]
    if i==2:P=[(-1.12,-.86),(1.12,-.86),(0,1.08)]
    if i==3:P=[(r*math.sin(k*pi/5),r*math.cos(k*pi/5)-.06) for k in range(10) for r in((1.18 if k%2==0 else .56),)]
    return P
_load=load
def load():
    global ENV_,WBF,WBB,SHP,SBK,CL
    _load();u=lambda f:np.clip(L_(f),0,255).astype(np.uint8);ENV_,WBF,WBB,SBK=[u(f) for f in('p_env','p_wbf','p_wbb','p_sbk')];SHP=[u(f'p_shp{i}') for i in range(5)];CL=[u(f'p_cl{i}') for i in range(3)];CL=[np.dstack([cv2.multiply(c[...,:3],(.99,.95,.92,0)),c[...,3]]) for c in CL]
# ---------- background: the meadow falls away below us, far hills and clouds stay
ALT=lambda t:-20+560*io((t-.1)/6.5)+900*io((t-1.2)/9)
def plate(im,k,x,y,s):h,w=BG[k].shape[:2];over(im,BG[k],A(x,y,s,s,0,w/2,h/2))
def cloud(im,i,x,y,s,a=1):
    if a>.01:over(im,CL[i] if a>.99 else cv2.convertScaleAbs(CL[i],alpha=a),A(x,y,s,s,0,CL[i].shape[1]/2,CL[i].shape[0]/2))
RC=random.Random(4);CB=[(RC.randrange(3),RC.uniform(0,1),y,s,v) for y,s,v in((330,.42,9),(620,.55,13),(190,.33,7),(900,.48,11),(760,.36,8),(1090,.62,15))]
_g=np.linspace(0,1,H)[:,None,None]
def backdrop(im,t,zm,cx,cy):
    a=ALT(t);z=1+(max(zm,.5)-1)*.12;oy=-(cy-800)*.10;up=io(a/1400)
    h,w=BG['sky'].shape[:2];s=1.34*W/w*z;over(im,BG['sky'],A(540-30*math.sin(t*.05),min(h*s/2-2,960+.04*a+oy*.3),s,s,0,w/2,h/2))
    yy=960+.20*a+oy*.6;plate(im,'mt',540-18*math.sin(t*.06),yy,z*1.02)
    for i,u,y,s,v in CB:x=((u*1700-v*t*(1+1.6*WN(t)))%1700)-310;cloud(im,i,x,y+.10*a*(.5+s)-60+oy*s,s*1.25,.35+.6*up)
    # far green valley under the hills
    yh=int(1135+.20*a+oy*.6)
    if yh<H:
        v=np.clip((np.arange(max(0,yh-60),H)-yh+60)/120,0,1)[:,None,None];d=np.clip((np.arange(max(0,yh-60),H)-yh)/700,0,1)[:,None,None];col=np.array((150,205,165))*(1-d)+np.array((70,170,110))*d;q=im[max(0,yh-60):];q[:]=(q*(1-v)+col*v).astype(np.uint8)
    for k,p in(('pines',.96),('ground',1.)):
        if a*p<1250:plate(im,k,540,960+a*p+oy,z*1.02)
def front(im,t,zm,cy):
    a=ALT(t);z=1+(max(zm,.5)-1)*.12;oy=-(cy-800)*.10
    for k,p in(('near',1.15),('fg',1.5)):
        if a*p<1000:plate(im,k,540,960+a*p+oy+(70 if k=='fg' else 0),z*1.05)
    for i,u,y,s,v in((0,.15,1800,1.15,30),(2,.65,1870,1.25,42),(1,.98,1790,1.05,34)):x=((u*2200-v*t)%2200)-560;cloud(im,i,x,y+620*(1-io((t-2.5)/4)),s,.96)
WN=lambda t:ramp(t,ST[3]-.2,E_(3)+.9,.5)
CAMK=[(0,540,560,.50),(.9,540,600,.53),(E_(0)+.35,540,1010,1.02),(E_(1),540,1005,1.05),(ST[2]+.9,540,770,.70),(E_(2)+.5,540,760,.72),(ST[3]+.9,540,930,.92),(E_(3)+.4,540,940,.95),(ST[4]+.5,545,1000,1.06),(E_(4),548,1000,1.08),(IN[0]+1.2,540,985,1.0),(OUT[0],540,985,1.03),(IN[1]+1.1,540,985,1.0),(OUT[1],540,985,1.03),(IN[2]+1.1,540,985,1.0),(OUT[2],540,985,1.04),(IN[3]+1.1,540,985,1.0),(OUT[3],540,985,1.03),(IN[4]+1.1,540,985,1.0),(OUT[4],540,985,1.03),(SW_+1.0,540,975,1.0),(RV,540,978,1.03),(E_(12),540,978,1.03),(ST[13]+.7,540,990,1.02),(E_(14)+.4,540,985,1.05),(ST[15]+1.3,540,665,.60),(DUR,540,665,.625)]
# ---------- shape balloons, in screen coordinates: x, y, scale
STG=(540,505,.74);SLOT=((118,655,.36),(962,655,.36),(125,390,.36),(955,390,.36),(540,500,.50));HID=(540,505,.80)
REC=((190,330,.50),(540,285,.50),(890,330,.50),(330,640,.50),(750,640,.50));FIN=((118,600,.34),(962,690,.34),(135,900,.34),(945,985,.34),(150,1190,.30))
def spos(i,t):
    a,b=IN[i],OUT[i];s=(1180,330,.55) if i%2==0 else (-110,330,.55);K=[(a,*s),(a+1.15,*STG),(b,*STG),(b+.95,*SLOT[i])]
    if i==4:K=[(a,*s),(a+1.15,*STG),(SW_+.15,*STG),(SW_+1.15,*SLOT[3])]
    if i==3:K+=[(SW_+.15,*SLOT[3]),(SW_+.16,*SLOT[3])];K=K[:-1]+[(SW_+1.15,*HID),(E_(12)+.6,*HID)]
    K+=[(ST[13]-.35+.05*i,*K[-1][1:]),(ST[13]+.75+.05*i,*REC[i]),(E_(14)+.35,*REC[i]),(ST[15]+1.35,*FIN[i]),(DUR,*FIN[i])]
    x,y,s=keyp(t,K);u=t-W5[i];p=.22*math.sin(pi*cl(u/.5)) if u>0 else 0;p+=.10*math.sin(pi*cl((t-a-1.0)/.4))
    if i==3:p+=.08*math.sin(pi*cl((t-RV-.1)/.5))
    return x+9*math.sin(t*1.3+i*1.7),y+11*math.sin(t*1.9+i*2.3)-18*math.sin(pi*cl(u/.5)),s*(1+p),.045*math.sin(t*1.5+i)
def glowline(im,pts,col,w):
    p=np.round(np.array(pts)*8).astype(np.int32);x0,y0=(p.min(0)//8-w*2-4).clip(0);x1,y1=p.max(0)//8+w*2+4;r=im[y0:y1,x0:x1]
    if r.size==0:return
    o=np.zeros_like(r);cv2.polylines(o,[p-[x0*8,y0*8]],False,col,w*2,cv2.LINE_AA,3);r[:]=cv2.add(r,cv2.convertScaleAbs(cv2.GaussianBlur(o,(0,0),w*.8),alpha=.45));cv2.polylines(r,[p-[x0*8,y0*8]],False,(120,245,255),w,cv2.LINE_AA,3)
def shapeb(im,i,t):
    if t<IN[i]:return
    x,y,s,r=spos(i,t)
    if x<-260 or x>1340:return
    base=A(x,y,s,s,r,0,0);lo=(1.0,.92,.86,.78,.92)[i]*230
    over(im,SBK,mul(base,A(0,lo-8,1.06,1.06,-r*1.5,130,40)));over(im,SHP[i],mul(base,A(0,0,1,1,0,310,310)))
    P=[base@np.array([px*230,-py*230,1]) for px,py in shape(i)];w=max(5,int(17*s))
    def seg(a,b,k,col):
        if k>.01:glowline(im,[a,a+(b-a)*k],col,w)
    if i==0:
        k=io((t-ST[5]-D[5]*.45)/1.25);al=1-io((t-E_(5)-.45)/.3)
        if k>.01 and al>.02:
            n=max(2,int(240*k));Q=[P[(60-j)%240] for j in range(n+1)]
            if al>.99:glowline(im,Q,(40,150,255),w)
            else:o=im.copy();glowline(o,Q,(40,150,255),w);cv2.addWeighted(o,al,im,1-al,0,im)
            p=Q[-1];addspr(im,GP,p[0],p[1],1.5,al)
    if i in(1,2):
        T_s=SQ if i==1 else W3;e=(E_(6)+.95) if i==1 else E_(8)+.60;al=1-io((t-e)/.25);order=((3,2),(2,1),(1,0),(0,3)) if i==1 else ((2,1),(1,0),(0,2))
        if t>T_s[0] and al>.02:
            o=im.copy() if al<.99 else im
            for q,(a,b) in zip(T_s,order):
                if t>q:
                    k=io((t-q)/.30)
                    if k>.01:glowline(o,[P[a],P[a]+(P[b]-P[a])*k],(40,150,255),w)
            if al<.99:cv2.addWeighted(o,al,im,1-al,0,im)
            if i==2:
                for j,(q,(a,b)) in enumerate(zip(T_s,order)):
                    if t>q:m=(P[a]+P[b])/2;c=np.array([x,y+20*s]);m=m+(m-c)/np.linalg.norm(m-c)*88*s/.78;k=.62*back((t-q)/.35);l=TX['n%d'%j];over(im,l if al>.99 else cv2.convertScaleAbs(l,alpha=al),A(m[0],m[1],k,k,0,540,372))
    if i==3:
        for q,j in zip(SP,(0,2,4,6,8)):
            k=ramp(t,q,E_(9)+1.0,.18)
            if k>.01:p=P[j]*.93+np.array([x,y])*.07;addspr(im,GP,p[0],p[1],(1.2+.2*math.sin(t*8+j))*s/.78,.6*k);z=(1+.5*math.sin(pi*cl((t-q)/.4)))*k;cv2.circle(im,(int(p[0]*16),int(p[1]*16)),int(13*s/.78*z*16),(255,255,255),-1,cv2.LINE_AA,4)
def jug(t):
    q=keyp(t,[(0,985,820),(ST[0]+.8,985,820),(E_(0)+.4,935,905),(E_(1),935,905),(ST[2]+.9,1010,860),(E_(3),1000,860),(ST[4]+.2,820,720),(E_(4),800,730),(IN[0]+1.0,935,965),(OUT[3],935,965),(ST[10]-.1,915,945),(E_(10),915,945),(SW_+.8,935,965),(E_(14),935,965),(ST[15]+1.2,900,1275),(DUR,905,1265)]);return q[0]+12*math.sin(t*1.5),q[1]+13*math.sin(t*2.3)
def bounce(t,ks,h,d=.4):
    y=s=0
    for q in ks:a,b=hop(t,q,h,d);y+=a;s+=b
    return y,s
RN3=random.Random(3);WA=[(RN3.uniform(-.9,.9),RN3.random(),RN3.uniform(.6,1.2),RN3.random()*6.3) for _ in range(34)]
def frame(n):
    t=n/F;im=np.zeros((H,W,3),np.uint8);cx,cy,zm=keyp(t,CAMK);backdrop(im,t,zm,cx,cy);wi=WN(t)
    rot=.011*math.sin(t*.9)+.022*wi*math.sin((t-ST[3])*2.0);cam=A(540+(540-cx)*zm,960+(130-cy)*zm+6*math.sin(t*1.1),zm,zm,rot,540,130)   # the basket swings from the mouth of the balloon
    joy=ramp(t,ST[14]-.1,E_(14)+.5,.3);bye=ramp(t,ST[16]-.15,DUR+3,.35);cheer=ramp(t,RV,RV+1.5,.25);hot=ramp(t,ST[2]-.1,E_(2)+.8,.5)
    # ---- big balloon, ropes
    k=1.2*(1+.006*math.sin(t*1.7)+.012*hot);over(im,ENV_,mul(cam,A(540,130,k,k,0,700,1462)))
    p=cam@np.array([540,150,1]);addspr(im,GW,p[0],p[1],2.4*zm*(1+.2*hot),.16+.20*hot+.04*math.sin(t*5))
    for x0,x1,y1 in((-215,-345,1302),(215,345,1302),(-262,-432,1338),(262,432,1338)):
        a_=cam@np.array([540+x0,142,1]);b_=cam@np.array([540+x1,y1,1])
        for c_,w_ in(((70,110,160),11),((190,228,250),6)):cv2.line(im,(int(a_[0]*16),int(a_[1]*16)),(int(b_[0]*16),int(b_[1]*16)),c_,max(2,int(w_*zm)),cv2.LINE_AA,4)
    over(im,WBB,mul(cam,A(540,1484,.88,.88,0,580,280)))
    if hot>.01:   # warm air goes up into the balloon
        for a,b,c,e in WA:u=((t*.42*c+b)%1);p=cam@np.array([540+a*(150+40*math.sin(u*5+e)),1230-1090*u,1]);addspr(im,GP,p[0],p[1],(.5+.5*c)*zm*1.3,.55*hot*math.sin(pi*u))
        o=im.copy()
        for j in(-1,0,1):
            u=(t*.55+j*.33)%1;c_=cam@np.array([540+j*175,1000-620*u,1]);w=62*zm*1.4;al=math.sin(pi*u)
            if al>.05:
                pts=np.array([(0,-1.5),(1,-.35),(.42,-.35),(.42,1.2),(-.42,1.2),(-.42,-.35),(-1,-.35)])*w*(.5+.5*al)+c_;q=np.round(pts*16).astype(np.int32);cv2.fillPoly(o,[q],(70,165,255),cv2.LINE_AA,4);cv2.polylines(o,[q],True,(215,240,255),max(2,int(7*zm)),cv2.LINE_AA,4)
        cv2.addWeighted(o,.85*hot,im,1-.85*hot,0,im)
    # ---- Mama in the middle, Zuzu on the left, Laddu on the right
    LK=lambda a,b:[(q,v) for i in range(5) for q,v in((IN[i]+.1,(b if i%2==0 else a)),(IN[i]+1.0,(a+b)/2))]
    hy,hs=bounce(t,[.5,ST[3]+.05,ST[5]-.05,E_(8)+.1,RV+.05]+W5+[E_(16)-.05],44)
    zuzu(im,cam,240,1532+hy,.61,t,n,yawmix(t,[(0,16),(.5,0),(ST[1]-.1,18),(ST[3]-.1,0),(ST[4]-.1,16),(ST[5]+.5,8),(ST[5]+1.4,0),(ST[6]-.3,18),(ST[7]-.2,12),(ST[8]-.1,14),(ST[9]-.3,16),(ST[10]-.1,4),(SW_+.3,14),(ST[11]-.1,0),(ST[11]+.9,16),(ST[12],18),(ST[13]-.1,16),(ST[14]-.15,0),(ST[15],16),(ST[16]-.1,0)]),ramp(t,ST[16]-.2,DUR+3),hs,0,max(joy*.9,cheer*.9,ramp(t,.35,1.9,.3)*.8,ramp(t,ST[5]+.1,E_(5),.3)*.6,ramp(t,ST[8]-.1,E_(8)+.2,.25)*.6))
    hy,hs=bounce(t,[E_(10)+.1,RV+.1,W5[1],W5[3],E_(16)-.0],34)
    bunny(im,cam,'ma',565,1458+hy,.60,t,n,yawmix(t,[(0,0),(ST[1]-.1,15),(ST[2]-.15,0),(ST[3]-.1,-14),(ST[4]+.2,10),(IN[0]+.2,14),(ST[5]+.5,-10),(ST[6]-.3,0),(OUT[1],6),(IN[2]+.2,14),(ST[7]+.3,-12),(ST[9]-.1,14),(ST[10],12),(SW_,0),(ST[11],-14),(ST[12]-.1,14),(ST[13]-.15,0),(ST[14]+.2,-12),(ST[15],12),(ST[16]-.1,0)]),.3+2.0*cheer+1.6*joy+bye*(1.9+.3*math.sin(t*8)),.3+ramp(t,ST[2]+.2,E_(2)+.4,.35)*2.1+ramp(t,ST[6]+.3,E_(6),.35)*1.9+2.0*cheer+1.6*joy+ramp(t,ST[13],E_(13),.3)*1.0,hs,.02*math.sin(t*1.2),10*wi,10*wi,.14+.10*wi,.14+.16*wi,1.1,max(ramp(t,E_(2)+.1,ST[3]-.1,.2),ramp(t,E_(6)+.1,E_(6)+1.0,.2),ramp(t,E_(12)+.1,ST[13]-.2,.2)))
    hy,hs=bounce(t,[ST[1]+.05,ST[9]+.05,ST[12]+.03,ST[12]+.5,W5[0],W5[2],W5[4],ST[16]+.05,E_(16)+.1],42,.38)
    fl=.55+.5*math.sin(t*12);wv=max(bye,cheer,joy*.9)
    duck(im,cam,830,1456+hy,.55,t,n,yawmix(t,[(0,-6),(ST[1]-.1,-4),(ST[2]-.1,-15),(ST[3],-8),(ST[4],-14),(ST[5],-14),(ST[6]-.2,-14),(ST[7],-14),(ST[9]-.15,0),(ST[9]+1.1,-12),(ST[10],-10),(SW_,0),(ST[11],-14),(ST[12]-.1,0),(ST[13],-14),(ST[14],-10),(ST[15],8),(ST[16]-.1,0)]),.25+wv*(1.5+fl),.25+wv*(1.5+fl)+ramp(t,ST[9]+.1,E_(9)+.6,.3)*1.5,hs,0,max(ramp(t,E_(1)+.05,ST[2]+.3,.2),ramp(t,E_(9)+.5,E_(9)+1.2,.2),ramp(t,E_(12)+.05,ST[13]-.1,.2)))
    over(im,WBF,mul(cam,A(540,1484,.88,.88,0,580,280)))
    # ---- wind
    if wi>.02:
        o=im.copy()
        for j in range(6):
            u=((t*.50+j*.19)%1.0);X=np.linspace(0,1,34);px=-420+X*360+u*1700;yb=(330,520,760,1010,1210,1640)[j];py=yb+22*np.sin(X*6+t*2+j)
            for q in range(33):cv2.line(o,(int(px[q]*8),int(py[q]*8)),(int(px[q+1]*8),int(py[q+1]*8)),(255,255,255),max(1,int(10*math.sin(pi*(q+.5)/33))),cv2.LINE_AA,3)
        cv2.addWeighted(o,.6*wi,im,1-.6*wi,0,im)
    front(im,t,zm,cy)
    # ---- shape balloons
    for i in(0,1,2,4,3) if t<SW_+.6 else (3,0,1,2,4):
        x,y,s,_=spos(i,t) if t>IN[i] else (0,0,0,0)
        if ramp(t,IN[i]+.9,OUT[i],.4)>.02 and i!=4 or i==4 and ramp(t,IN[4]+.9,SW_,.4)>.02:addspr(im,GP,x,y,7.5,.10)
        shapeb(im,i,t)
    if t>SW_+.55 and t<RV+2.2:   # the hiding place
        u=io((t-RV)/1.5);cloud(im,1,540-780*u+8*math.sin(t*1.2),560-30*u+6*math.sin(t*1.7),.86)
    if SW_<t<SW_+1.75:   # clouds sweep by and the friends change places behind them
        for i,y,s,d_ in((2,300,1.75,0),(0,560,2.1,.10),(1,640,1.9,.02),(2,560,1.9,.20),(0,330,2.0,.28)):u=(t-SW_-d_)/1.4;cloud(im,i,1900-2750*cl(u),y,s)
    if RV<t<RV+1.5:
        u=(t-RV)/1.5
        for z in range(20):an=z*pi/10+.4*u;r=(150+230*eo(u))*(.8+.3*((z*.618)%1));addspr(im,GP,540+r*math.cos(an),520+r*math.sin(an),(.5+.5*((z*.37)%1)),.95*(1-io((u-.4)/.6)))
    # ---- Jugnu (screen coordinates)
    jx,jy=jug(t);qx,_=jug(max(0,t-.05));vx=(jx-qx)/.05;js=.36+.05*io((zm-.6)/.4)
    for k in range(1,18):
        if t-k*.035>0 and abs(vx)>40:
            x_,y_=jug(t-k*.035);addspr(im,GP,x_+10*math.sin(k*3.1),y_+110+k*4,.5*(1-k/18)+.08,.75*(1-k/18)*min(1,(abs(vx)-40)/80))
    jugnu(im,np.array([[1,0,0],[0,1,0]],float),jx,jy,js,t,n,yawmix(t,[(0,-20),(ST[4]-.1,0),(ST[4]+1.1,-20),(ST[5],-18),(ST[6],-14),(ST[7],-20),(ST[10]-.15,0),(ST[10]+1.0,-20),(ST[11],-16),(ST[13],-18),(ST[14],-8),(ST[15]-.1,0)]),max(-.25,min(.25,vx/1900)),.4*joy+.4*ramp(t,ST[10],E_(10),.3))
    for a,b,c,e in PT:
        x_=((a*1200+t*(10+26*c)+40*math.sin(t*.6+e*9))%1200)-60;y_=((b*2000+t*(10+20*e))%2000)-40;addspr(im,GP,x_,y_,.16+.5*c**3,(.35+.4*e)*(.6+.4*math.sin(t*2+e*20)))
    im=finish(im,t)
    def tx(k,a,b):
        if a<=t<b+.3:put(im,TX[k],.6+.4*back((t-a)/.45),eo((t-a)/.2)*(1-io((t-b)/.3)))
    tx('title',E_(0)+.30,E_(1)+.05);tx('warm',ST[2]+.1,E_(2)+.55)
    for i in range(5):tx('s%d'%i,ST[SL[i]]+.10,OUT[i]-(.15 if i!=2 else .9))
    tx('who',ST[11]+.30,RV-.2);tx('end',ST[15]+.75,DUR+9)
    capdraw(im,t)
    fo=1-io((t-DUR+.35)/.35);return im if fo>.99 else cv2.convertScaleAbs(im,alpha=fo)
if __name__=='__main__':run()

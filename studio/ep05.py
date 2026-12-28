CAST=('du',)
exec(open('eng.py').read())
exec(open('lines05.py').read())
captions.__defaults__=(20,)   # slightly shorter caption lines
NL=len(L);D=[len(sf.read(f'au/{i}.wav')[0])/R for i in range(NL)]
G={0:.7,1:1.4,2:.9,3:2.2,4:.75,5:1.7,6:.8,7:2.2,8:1.5,9:1.2,10:2.2,11:2.1,12:.9,13:.55,14:1.1,15:.7,16:1.9}
ST=[];x=.55
for i in range(NL):ST.append(x);x+=D[i]+G[i]
DUR=59.0;print('natural end',round(x,2)) if 'build' in sys.argv else 0;N=int(DUR*F)
E_=lambda i:ST[i]+D[i]
H1=ST[1]+.55;H2=H1+.62;DOWN=H2+.62          # hops behind the bush
UP1=ST[4]-.35;DN1=E_(5)+.15                   # pops up behind the bush, ducks down again
UP2=ST[8]-.35;DN2=E_(8)+.55                   # umbrella up and down
UP3=ST[11]-.30;OUT=E_(11)+.45                 # out of the basket
S1=(ST[1]+.2,ST[2]-.25);S2=(E_(5)+.05,ST[6]-.15);S3=(DN2-.15,ST[9]-.1)   # Zuzu and Jugnu close their eyes
_a=np.abs(sf.read('au/12.wav')[0]);_e=np.convolve(_a,np.ones(1300)/1300,'same')>.02;_on=[i/R for i in range(1,len(_e)) if _e[i] and not _e[max(0,i-5000):i].any()]
WT=[ST[12]+q for q in ([0]+[q for q in _on if q>.3]+[D[12]*.35,D[12]*.68])[:3]]
QK=[.08,.32,UP1+.02,DN1+.1,UP2-.95,DN2+.15,DN2+.42,ST[10]-.5,UP3-.8,OUT+.75,ST[13]-.35,E_(16)+.15,E_(16)+.42]
fx=[[H1,'hop'],[H2,'hop'],[DOWN,'rustle'],[ST[3]-.35,'rustle'],[UP1,'pop'],[UP1+.4,'sparkle'],[DN1,'rustle'],[UP2,'pop'],[UP2+.4,'sparkle'],[DN2+.4,'pop'],[UP3,'pop'],[UP3+.3,'sparkle'],[UP3+.8,'sparkle'],[OUT,'hop'],[ST[13]+1.65,'pop'],[ST[15]+.4,'sparkle'],[E_(16),'sparkle']]+[[q,'pop'] for q in WT]+[[q,'quack'] for q in QK]
json.dump(dict(dur=DUR,st=ST,fx=fx,mystery=[999,999],bpm=112,tr=4,lead=71,gain={},amb=[[0,DUR,'breeze'],[0,DUR,'birds']]),open('tl.json','w'))
envs()
for q in QK:
    for k in range(int(q*F),min(N,int(q*F)+7)):ENV['D'][k]=max(ENV['D'][k],.95*math.sin(pi*min(1,(k/F-q+.02)/.23))) if k/F-q<.21 else ENV['D'][k]
YE=((1,.86,.25),(1,.55,.08));OL=(.42,.17,.04,1);NV=(.10,.10,.35,1);WH=((1,1,1),(1,.93,.75));GR=((.75,1,.55),(.22,.72,.25));PK=((1,.72,.78),(.98,.32,.42));LB=((.75,.92,1),(.22,.60,1))
FOOT=None
def texts():
    d=dict(title=textlayer([('Zuzu & Jugnu',250,84,*YE,NV),('Where Did the',345,84,*WH,NV),('Little Duck Go?',445,96,*WH,NV)]),
     name=textlayer([('Laddu',300,170,*YE,OL)]),w0=textlayer([('BEHIND',330,170,*GR,(.05,.25,.08,1))]),w1=textlayer([('UNDER',330,180,*PK,(.35,.04,.12,1))]),w2=textlayer([('INSIDE',330,180,*YE,OL)]),
     end=textlayer([('Next episode',270,76,*WH,OL),('The Magical',390,122,*GR,(.05,.22,.08,1)),('Forest',520,132,*GR,(.05,.22,.08,1))]))
    for i in range(3):d['c%d'%i]=card(i)
    d['pf']=panel();return d
def rr_(c,x,y,w,h,r):c.new_sub_path();c.arc(x+w-r,y+r,r,-pi/2,0);c.arc(x+w-r,y+h-r,r,0,pi/2);c.arc(x+r,y+h-r,r,pi/2,pi);c.arc(x+r,y+r,r,pi,1.5*pi);c.close_path()
def ctx():a=np.zeros((H,W,4),np.uint8);return a,C.Context(C.ImageSurface.create_for_data(memoryview(a).cast('B'),C.FORMAT_ARGB32,W,H,W*4))
CX=(195,540,885)
def tx_(c,s,x,y,sz,col):c.select_font_face('Comic Relief',0,1);c.set_font_size(sz);e=c.text_extents(s);c.move_to(x-e[4]/2,y);c.set_source_rgb(*col);c.show_text(s)
def card(i):
    """small picture of one hiding place with its word"""
    a,c=ctx();x=CX[i]
    im=np.zeros((H,W,3),np.uint8);im[:]=(250,226,176);im[470:]=(92,196,142);n=0;I=np.array([[1.,0,0],[0,1,0]])
    if i==0:duck(im,I,x,470,.27,1,n,0,.6,.6);over(im,BUSH,A(x,540,.30,.30,0,460,460))
    if i==1:over(im,SHA,A(x+22,436,.27,.42,0,69,402));duck(im,I,x,532,.235,1,n,0,.2,1.5);over(im,UMB,A(x+22,362,.29,.29,0,437,384))
    if i==2:over(im,BKI,A(x,535,.33,.33,0,322,430));duck(im,I,x,518,.27,1,n,0,1.6,1.6);im[536:]=(92,196,142);over(im,BKF,A(x,535,.33,.33,0,322,430))
    rr_(c,x-150,262,300,372,44);c.set_source_rgba(.13,.10,.35,.35);c.fill();b,e=ctx();rr_(e,x-150,250,300,372,44);e.set_source_rgb(1,1,1);e.fill()
    m=b[...,3:]/255.;a[:]=(a*(1-m)+np.dstack([im,np.full((H,W),255,np.uint8)])*m).clip(0,255).astype(np.uint8)
    rr_(c,x-150,540,300,82,40);c.set_source_rgb(1,.985,.93);c.fill();rr_(c,x-150,250,300,372,44);c.set_line_width(12);c.set_source_rgb(*((.35,.78,.35),(.98,.42,.50),(1,.70,.18))[i]);c.stroke();tx_(c,('behind','under','inside')[i],x,600,64,(.24,.18,.42));return a
def panel():
    """webbed foot = paddle"""
    a,c=ctx();rr_(c,56,262,968,372,64);c.set_source_rgba(.13,.10,.35,.35);c.fill();rr_(c,56,250,968,372,64);c.set_source_rgb(1,.985,.93);c.fill_preserve();c.set_line_width(12);c.set_source_rgb(.25,.62,1);c.stroke();K=(.24,.18,.42)
    # paddle
    c.save();c.translate(800,418);c.rotate(.30);c.set_line_cap(1);c.set_line_width(24);c.set_source_rgb(.70,.42,.18);c.move_to(0,-135);c.line_to(0,20);c.stroke();rr_(c,-46,0,92,130,42);c.set_source_rgb(.86,.55,.25);c.fill();c.set_line_width(24);c.set_source_rgb(.70,.42,.18);c.move_to(-28,-135);c.line_to(28,-135);c.stroke();c.restore()
    tx_(c,'webbed foot',290,598,54,K);tx_(c,'paddle',800,598,54,K);tx_(c,'like a',548,440,60,K)
    k=.60;s=cv2.resize(FOOT,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);y0,x0=402-s.shape[0]//2,290-s.shape[1]//2;y0=max(y0,258);s=s[:542-y0];r=a[y0:y0+s.shape[0],x0:x0+s.shape[1]];q=s[...,3:]/255.;r[:]=(r*(1-q)+s).clip(0,255).astype(np.uint8);return a
_load=load
def load():
    global UMB,SHA,BKF,BKI,TAIL,FOOT
    _load();u=lambda f:np.clip(L_(f),0,255).astype(np.uint8);UMB,SHA,BKF,BKI,TAIL,FOOT=[u(f) for f in('p_umb','p_shaft','p_bask','p_baskin','du_tail','p_foot')]
CAMK=[(0,545,1235,1.34),(E_(0),545,1225,1.28),(ST[1]+.75,545,990,1.05),(E_(1)+.5,545,985,1.05),(ST[2]+.6,540,965,1.0),(E_(2)+.1,540,965,1.0),
 (ST[3]+.6,570,1090,1.20),(UP1-.4,580,1100,1.24),(UP1+.5,610,1110,1.28),(E_(5)-.2,612,1110,1.31),(S2[0]+.75,380,960,1.42),(S2[1],380,960,1.44),
 (ST[6]+1.0,540,960,1.0),(ST[7]-.05,540,960,1.0),(ST[7]+.7,520,1210,1.30),(UP2-.4,530,1225,1.36),(UP2+.6,550,1200,1.30),(DN2,550,1200,1.32),(S3[0]+.95,380,960,1.42),(S3[1],380,960,1.44),
 (ST[9]+1.0,545,960,1.0),(ST[10]-.35,545,965,1.0),(ST[10]+.55,650,1255,1.28),(UP3-.3,652,1262,1.31),(UP3+.6,625,1195,1.24),(OUT,625,1190,1.26),(OUT+1.1,540,980,1.04),(ST[12],540,960,1.0),(E_(12),540,960,1.0),
 (ST[13]-.40,540,960,1.0),(ST[13]+.35,590,1270,1.30),(ST[13]+1.2,592,1272,1.32),(ST[13]+2.0,545,985,1.04),(E_(14),570,990,1.08),(ST[15]+.6,540,960,1.0),(DUR,540,960,1.05)]
JX,JY=590,815
def jug(t):
    q=keyp(t,[(0,860,980),(E_(0),860,980),(ST[1]+.4,600,840),(ST[2],JX,820),(ST[3]-.1,JX,820),(ST[3]+.6,520,830),(UP1,520,830),(UP1+.6,500,900),(E_(5),500,900),(S2[0]+.6,570,800),(ST[6]+.2,570,800),(ST[7],JX,830),(UP2-.3,JX,830),(UP2+.3,880,960),(DN2,880,960),(S3[0]+.9,570,800),(ST[9]+.2,570,800),(ST[10]-.1,620,900),(UP3-.4,605,960),(OUT,600,960),(OUT+.9,JX+30,830),(ST[15]-.1,JX+30,830),(ST[15]+.7,JX+40,850),(DUR,JX+40,850)]);return q[0]+13*math.sin(t*1.5),q[1]+15*math.sin(t*2.3)
BX,BY,BS=885,1505,.80;UX,UY,US=590,1532,.47;KX,KY,KS=880,1620,.50;DS=.50
def frame(n):
    t=n/F;im=np.zeros((H,W,3),np.uint8);cx,cy,zm=keyp(t,CAMK);d=(math.sin(t*.7)*3,math.sin(t*.9)*2)
    for k,p,x_ in(('sky',.12,-t*2.4+30),('mt',.25,0),('pines',.55,0),('ground',1,0)):layer(im,k,cx,cy,zm,p,dx=x_)
    cam=np.array([[zm,0,540-cx*zm],[0,zm,960-cy*zm]],float)
    def clip(y,fn):
        yc=max(0,min(H,int(960+(y-cy)*zm)));keep=im[yc:].copy();fn();im[yc:]=keep
    fl=lambda a,b,k=13:.9+.5*math.sin(t*k) if a<t<b else 0
    # ---- Laddu behind the bush
    air=t>H2+.31
    shk=sum(math.sin((t-q)*34)*math.exp(-(t-q)*4) if t>q else 0 for q in(DOWN-.1,ST[3]-.35,ST[3]+1.4,UP1,DN1+.2))
    ex=.45*ramp(t,UP1+.1,DN1-.1,.3)+1.3*ramp(t,UP1+.05,UP1+1.0,.25)
    if air and t<DOWN+.45:
        u=cl((t-H2)/.62);y0,_=hop(t,H2,330,.62);dn=io((t-DOWN)/.4)*380;clip(1460,lambda:duck(im,cam,745+(BX-745)*u,1590+(1420-1590)*u+y0+dn,DS*(1-.06*u),t,n,-6,1.5,1.5))
    if UP1-.05<t<DN1+.6:
        u=back((t-UP1)/.5)*(1-io((t-DN1)/.45));hp=hop(t,ST[5],45,.4);clip(1460,lambda:duck(im,cam,BX,1318+(1-u)*480+hp[0],DS*.94,t,n,yawmix(t,[(0,-10),(ST[5]-.1,0)]),.2+ex*1.2,.2+ex*1.2,hp[1],0,ramp(t,E_(4)+.05,ST[5]-.15,.2)))
    tl_=io((t-ST[2]-.2)/.5)*(1-io((t-UP1+.35)/.3))
    if tl_>.01:over(im,TAIL,mul(cam,A(705+60*(1-tl_),1262+50*(1-tl_),-.66,.66,-.12+.20*math.sin(t*11)*(.35+.65*ramp(t,ST[3]-.4,UP1,.3)),156,338)))
    over(im,BUSH,mul(cam,A(BX+shk*5,BY,BS*(1+.02*shk),BS*(1-.02*shk),.010*shk,460,460)))
    # ---- umbrella on the grass; Laddu's feet show below it, then he lifts it
    in2=ST[6]-.5<t<S3[1];up=back((t-UP2)/.55)*(1-io((t-DN2)/.5));sh2=sum(math.sin((t-q)*30)*math.exp(-(t-q)*3.5) if t>q else 0 for q in(ST[7]-.3,ST[7]+1.6,E_(7)+.8))
    wv2=ramp(t,UP2+.1,DN2-.1,.3);ux=UX+58*up;uy=UY-130*io((t-ST[6]+.45)/.35 if t<DN2+.5 else 1-(t-S3[1]+.4)/.35)-345*up;rt=.10*up+.035*sh2+.02*math.sin(t*2.2)*up
    if up>.02:sy=US*1.4*min(1,max(.02,up))**.8;over(im,SHA,mul(mul(cam,A(ux,uy,1,1,rt,0,0)),A(0,402*sy-172,US,sy,0,69,402)))   # the handle never hangs below his feet
    if in2:
        # nothing of him may show above the edge of the umbrella
        yc=max(0,min(H,int(960+(uy-22-cy)*zm)));keep=im[:yc].copy();hp=hop(t,E_(8)+.02,40,.4)
        duck(im,cam,UX,UY-32+hp[0],DS,t,n,yawmix(t,[(0,0),(UP2+1.2,-8),(E_(8),0)]),.2+wv2*(.9+.4*math.sin(t*8)),.2+wv2*1.5,hp[1]+.05*sh2,0,ramp(t,E_(8)-.02,E_(8)+.45,.2));im[:yc]=keep
    over(im,UMB,mul(cam,A(ux,uy,US,US,rt,437,384)))
    # ---- Zuzu
    hy=sq=0
    for q,h in((ST[1]-.15,45),(ST[3],45),(UP1+.15,75),(ST[7],45),(UP2+.15,75),(UP3+.15,85),(UP3+.65,65),(OUT+.8,60),(WT[0],50),(WT[1],50),(WT[2],50),(E_(16)-.1,60)):a,b=hop(t,q,h,.42);hy+=a;sq+=b
    sh=lambda S:io((t-S[0])/.22)*(1-io((t-S[1])/.22));SHUT['Z']=max(sh(S1),sh(S2),sh(S3));SHUT['J']=max(sh((S1[0]+.1,S1[1]+.08)),sh((S2[0]+.1,S2[1]+.08)),sh((S3[0]+.1,S3[1]+.08)))
    yw=yawmix(t,[(0,22),(ST[1]-.1,0),(ST[2]-.1,-14),(ST[2]+.7,16),(ST[3]+.3,20),(E_(3)-.1,0),(UP1,22),(S2[0]-.1,4),(ST[6],-14),(ST[6]+.7,14),(ST[7]+.2,18),(E_(7)-.1,0),(UP2,20),(S3[0]-.1,4),(ST[9]+.1,-14),(ST[9]+.8,8),(ST[10]-.2,20),(E_(10)+.5,0),(UP3,22),(ST[12]-.1,0),(ST[13],18),(ST[15]-.15,0),(ST[16],16),(E_(16)-.2,0)])
    ar=max(ramp(t,ST[3]+.7,E_(3)+.1,.3)*.55,ramp(t,ST[7]+.2,E_(7),.3)*.35,ramp(t,UP1+.1,UP1+1.0,.3)*.8,ramp(t,UP2+.1,UP2+1.0,.3)*.8,ramp(t,UP3+.1,UP3+1.4,.3)*.95,ramp(t,ST[12],E_(12),.3)*.8)
    zuzu(im,cam,245,1645+hy,.80,t,n,yw,ramp(t,ST[16]-.2,DUR+3),sq,0,ar)
    # ---- basket, Laddu inside
    wb=sum(math.sin((t-q)*22)*math.exp(-(t-q)*3) if t>q else 0 for q in(ST[10]-.5,ST[10]+.55,E_(10)+.35,UP3-.75))+.8*(math.sin((t-UP3)*20)*math.exp(-(t-UP3)*4) if t>UP3 else 0)
    K=mul(cam,A(KX,KY,KS*(1-.02*wb),KS*(1+.02*wb),.045*wb,322,430));over(im,BKI,K)
    pk=.20*ramp(t,ST[10]+.5,UP3-.35,.35);u=back((t-UP3)/.5);ot=cl((t-OUT)/.75);xo=KX+(640-KX)*io(ot)
    hap=ramp(t,UP3+.1,OUT+.2,.3)
    def star(y,s):   # Laddu with a flower on his head
        hp=[0,0]
        for q,h in((UP3+.75,45),(OUT+.95,45),(ST[13]+.15,55),(ST[13]+.7,55),(ST[14]+.2,45),(ST[14]+.95,45),(E_(16)+.12,70)):a_,b_=hop(t,q,h,.4);hp[0]+=a_;hp[1]+=b_
        fly=1.9*math.sin(pi*ot) if 0<ot<1 else 0;bye=ramp(t,ST[16]-.1,DUR+3,.3)
        a1=.2+hap*(1.0+.5*math.sin(t*12))+fly+.9*ramp(t,ST[14],E_(14),.3)*(1+math.sin(t*7))*.5
        duck(im,cam,xo,y+hp[0],s,t,n,yawmix(t,[(0,0),(UP3+.9,-14),(ST[12]-.2,0),(ST[13]+.9,-12),(ST[14]+.8,0),(ST[15]+.1,-16),(E_(15)-.2,0)]),a1,max(a1,.2+bye*(1.9+.4*math.sin(t*10))),hp[1],0,max(ramp(t,E_(11)+.03,OUT-.05,.15),ramp(t,E_(12)-.1,ST[13]-.2,.2)))
        fw=1-io((t-OUT-.35)/.5)
        if fw>.01:over(im,FL[0],mul(cam,A(xo+34,y+hp[0]-3.02*260*s*(1-hp[1])+3*math.sin(t*3.1)-260*(1-fw),.42*fw,.42*fw,.2+.05*math.sin(t*2),161,161)))
    if t>ST[10]-.7 and ot<.45:
        lift=(1-max(u,0) if t>UP3 else 1-pk)*345;hh=-330*4*ot*(1-ot) if ot>0 else 0;yy_=1600-lift+0 if False else 1600+lift
        if ot>0:star(yy_+hh+30*ot,DS)
        else:clip(1585,lambda:star(yy_,DS))
    over(im,BKF,K)
    # ---- first scene and last scene: Laddu in front
    if t<=H2+.31:
        a1,b1=hop(t,H1,110,.5);a2,b2=hop(t,H2,330,.62);u1=io((t-H1)/.5);u2=cl((t-H2)/.62);hp=[a1+a2,b1+b2]
        for q,h in((.05,45),(.9,60),(ST[0]+1.6,45),(ST[0]+2.1,45)):a_,b_=hop(t,q,h,.4);hp[0]+=a_;hp[1]+=b_
        w_=ramp(t,.4,1.6,.3);j=ramp(t,ST[0]+1.5,E_(0),.3)
        duck(im,cam,640+105*u1+(BX-745)*u2,1650-60*u1-170*u2+hp[0],DS*(1-.06*u2),t,n,yawmix(t,[(0,-6),(.5,0),(ST[0]+1.6,-15),(E_(0)-.4,0),(H1-.2,14)]),.2+j*(.9+.5*math.sin(t*11)),.2+w_*(1.9+.4*math.sin(t*10))+j*(.9+.5*math.sin(t*11)),hp[1])
    if ot>=.45:star(1600+30*ot-330*4*ot*(1-ot),DS)
    layer(im,'near',cx,cy,zm,1)
    # ---- Jugnu
    jx,jy=jug(t);qx,_=jug(max(0,t-.05));vx=(jx-qx)/.05
    jugnu(im,cam,jx,jy,.50,t,n,yawmix(t,[(0,-18),(ST[1],0),(ST[2]+.2,0),(ST[3]+.2,22),(S2[0],-6),(ST[6]-.1,0),(ST[6]+.9,12),(ST[7]+.2,0),(UP2,-26),(S3[0],-6),(ST[9]+.3,16),(ST[10]+.1,18),(ST[10]+.9,0),(UP3-.1,24),(ST[12]-.2,0),(ST[13]+.2,-6),(ST[14],0),(ST[15]-.1,-14),(ST[16]-.1,0)]),max(-.25,min(.25,vx/1900)),.4*ramp(t,ST[2],E_(2),.3)+.5*ramp(t,UP3,OUT,.3))
    layer(im,'fg',cx,cy,zm,1.7,dx=d[0],dy=d[1]+max(0,zm-1.02)*560)
    # ---- glitter when he is found
    for q,X,Y in((UP1,BX,1230),(UP2,UX,1300),(UP3,KX,1330)):
        u=(t-q-.1)/1.5
        if 0<u<1:
            p=cam@np.array([X,Y,1])
            for z in range(16):an=z*2*pi/16+.4*u;r=(90+210*eo(u))*zm*(.8+.3*((z*.618)%1));addspr(im,GP,p[0]+r*math.cos(an),p[1]+r*math.sin(an)*.9,(.35+.35*((z*.37)%1))*zm*.8,.95*(1-io((u-.4)/.6)))
    for a,b,c,e in PT:
        x_=((a*1200+t*(10+26*c)+40*math.sin(t*.6+e*9))%1200)-60;y_=((b*2000-t*(16+30*e))%2000)-40;addspr(im,GP,x_,y_,.16+.5*c**3,(.35+.4*e)*(.6+.4*math.sin(t*2+e*20)))
    im=finish(im,t)
    def tx(k,a,b):
        if a<=t<b+.3:put(im,TX[k],.6+.4*back((t-a)/.45),eo((t-a)/.2)*(1-io((t-b)/.3)))
    tx('name',ST[0]+.75,E_(0)-.2);tx('title',ST[2]-.35,ST[3]+.1);tx('w0',ST[4]+.2,E_(4)+.55);tx('w1',ST[8]+.75,E_(8)+.45);tx('w2',ST[11]+.95,OUT-.1)
    for i in range(3):
        a=WT[i];b=ST[13]-.45
        if a<=t<b+.3:
            k=(.5+.5*back((t-a)/.4))*(1+.05*math.sin(pi*cl((t-a-.4)/.4)));al=eo((t-a)/.15)*(1-io((t-b)/.3));l=TX['c%d'%i];over(im,l if al>.99 else cv2.convertScaleAbs(l,alpha=al),A(CX[i],436,k,k,0,CX[i],436))
    tx('pf',ST[13]+1.65,ST[15]-.45);tx('end',ST[15]+.55,DUR+9)
    capdraw(im,t)
    fo=1-io((t-DUR+.35)/.35);return im if fo>.99 else cv2.convertScaleAbs(im,alpha=fo)
if __name__=='__main__':run()

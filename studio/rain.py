"""python3 rain.py q : carrot (p_carrot), leaf (p_leaf), blue butterfly wing and body (p_wing, p_bfly), tall purple flower (p_purple) for Episode 4"""
exec(open('lib.py').read());exec(open('setup.py').read())
sm_=lambda o:o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
def new():
    global n0;n0=set(bpy.data.objects)
def done():
    for o in set(bpy.data.objects)-n0:o.hide_render=True
gr=mat('gr','4f9a22',.5,Subsurface_Weight=.15);gl_=mat('gl','7cc433',.4,Subsurface_Weight=.2,Coat_Weight=.4)
def setm(o,m):o.data.materials.clear();o.data.materials.append(m);sm_(o)
# carrot, tip down, origin at the top of the root
new();cm=mat('car','ff7a12',.42,Subsurface_Weight=.2,Coat_Weight=.3);P=[(0,0,-.95+1.0*i/30) for i in range(31)]
rs=[.05+.37*math.sin(min(1,(i/30)*1.12)*math.pi/2)**.85*(1-.55*max(0,(i-26)/4)**2)+.010*math.sin(i*1.3) for i in range(31)];o=tube('c',P,rs,cm,36)
dk=mat('dk','d85a08',.5)
for z,a,l in((-.12,-.5,.13),(-.3,.45,.12),(-.45,-.3,.1),(-.6,.25,.08)):sph('l',(a*.45,-.36-.32*z*-.12+.02+.18*(-z)*.55,z),(l,.02,.016),dk,(0,.1*a,0),16)
for a,l in((-.75,.55),(-.35,.75),(0,.85),(.38,.74),(.78,.52)):
    Q_=[(math.sin(a)*l*k/8*(1+.25*k/8),0,math.cos(a)*l*k/8) for k in range(9)];tube('s',Q_,[.035]*9,gr,12)
    for k in range(3,9):
        for s in(-1,1):sph('f',(Q_[k][0]+s*.07*math.cos(a),-.02*s,Q_[k][2]-s*.07*math.sin(a)),(.11,.05,.065),gl_,(0,-s*.6+a,0),16)
crop(0,0,1.7,2.2,230,40);shot('p_carrot');done()
# leaf with rain drops
new();n=40;vs=[];fs=[]
for i in range(n+1):
    u=i/n;wd=.52*math.sin(math.pi*u**.8)**.9
    for k in range(13):
        v=(k-6)/6;vs.append((v*wd,-.10*abs(v)*(1 if wd>.05 else 0)-.02*math.cos(u*34-abs(v)*5)*(abs(v)>.1),1.7*u-.85+.05*abs(v)))
fs=[(i*13+k,i*13+k+1,i*13+14+k,i*13+13+k) for i in range(n) for k in range(12)]
me=bpy.data.meshes.new('lf');me.from_pydata(vs,[],fs);o=obj('lf',me,mat('lfm','4fb32a',.35,Subsurface_Weight=.15,Coat_Weight=.5));m=o.modifiers.new('s','SOLIDIFY');m.thickness=.035
tube('r',[(0,-.02,-1.12+1.85*i/20) for i in range(21)],[.04-.028*i/20 for i in range(21)],mat('rib','a9e05e',.4),12)
for s in(-1,1):
    for k in range(5):
        z=-.5+.25*k;tube('v',[(s*(.36,.40,.36,.27,.15)[k]*q/6,-.03-.08*q/6,z+.20*q/6) for q in range(7)],[.016-.002*q for q in range(7)],bpy.data.materials['rib'],8)
wm=mat('wat','dff4ff',.03,Transmission_Weight=.7,IOR=1.33,Coat_Weight=1)
for x,z,q in((-.24,.1,.075),(.2,-.25,.06),(.22,.32,.05),(-.15,-.45,.05)):sph('w',(x,-.10,z),(q,.045,q*1.1),wm,seg=24)
crop(0,-.1,1.5,2.2,230,40);shot('p_leaf');done()
# butterfly: right wing (joint at the left edge) and body
new();b1=mat('b1','1f7bff',.35,Coat_Weight=.5);b2=mat('b2','0c2f9c',.45);b3=mat('b3','9fe0ff',.35)
def wing(c,r,a):
    for m,k,y in((b2,1.0,0),(b1,.86,-.035),(b3,.30,-.07)):
        sph('w',(c[0]+(.16*r[0] if m is b3 else 0),y,c[1]),(r[0]*k,.045,r[1]*k),m,(0,a,0))
wing((.55,.38),(.62,.40),-.62);wing((.42,-.30),(.42,.30),.65)
crop(.6,.05,1.3,1.7,230,30);shot('p_wing');done()
new();bb=mat('bb','2a2350',.4,Coat_Weight=.5)
for z,r in[(-.42+.04*q,.06+.005*q) for q in range(14)]:sph('b',(0,0,z),(r,r,r*1.15),bb,seg=32)
hd=mat('hd','4a3f8c',.4,Coat_Weight=.4);sph('h',(0,-.02,.36),.185,hd);wh=mat('wh','ffffff',.1,Coat_Weight=1);bk=mat('bk','08060c',.05,Coat_Weight=1)
for s in(-1,1):
    sph('e',(s*.075,-.16,.39),(.06,.04,.072),wh,seg=24);sph('e',(s*.072,-.195,.385),(.036,.02,.05),bk,seg=24);sph('e',(s*.06,-.214,.405),.012,wh,seg=12)
    tube('a',[(s*(.05+.16*q/8),0,.5+.26*math.sin(q/8*1.5)) for q in range(9)],[.014]*9,bb,10);sph('t',(s*.21,0,.77),.035,b3,seg=16)
crop(0,.15,.7,1.4,230,30);shot('p_bfly');done()
# tall purple flower with a stem, origin at the centre of the bloom
new();pm=mat('pm','9a4dff',.4,Subsurface_Weight=.2);p2=mat('p2','b983ff',.4,Subsurface_Weight=.2);ym=mat('ym','ffc21a',.6)
for ring,(rr,ln,off,m) in enumerate(((.42,.31,0,pm),(.28,.23,.35,p2))):
    for a in range(9):
        t=a*2*math.pi/9+off;sph('p',(rr*math.cos(t),-.06-.08*ring,rr*math.sin(t)),(ln,.05,.14),m,(0,-t,0),32)
sph('c',(0,-.17,0),(.18,.11,.18),ym)
tube('st',[(.05*math.sin(i/20*3),.03,-1.75+1.75*i/20) for i in range(21)],[.05]*21,gr,16)
for s,z in((-1,-1.25),(1,-1.0)):sph('l',(s*.24,.0,z),(.26,.04,.10),gl_,(0,-s*.6,0),24)
crop(0,-.5,1.7,2.7,230,36);shot('p_purple');done()

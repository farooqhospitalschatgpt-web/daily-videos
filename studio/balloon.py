"""python3 balloon.py q [names] : hot-air balloon for Episode 9: envelope (p_env), wide basket front/back (p_wbf, p_wbb), five shape balloons (p_shp0-4: circle, square, triangle, star, heart), small basket (p_sbk), clouds (p_cl0-2)"""
exec(open('lib.py').read());exec(open('setup.py').read())
WANT=sys.argv[3:] or ['env','basket','shapes','small','cloud']
n0=set()
def new():
    global n0;n0=set(bpy.data.objects)
def done():
    for o in set(bpy.data.objects)-n0:o.hide_render=True
K5=('f0344a','2b86ff','3fbf45','ffc81e','ff5fa2')   # the five shape colours, also on the big balloon
if 'env' in WANT:   # 20 puffy panels, zigzag band; origin at the mouth, 6.3 wide, 7 high
    new();NP=20;PS=40;sg=NP*PS;RG=260;cl_=[mat('e%d'%i,c,.42,Sheen_Weight=.25,Subsurface_Weight=.08,Coat_Weight=.15) for i,c in enumerate(('fff3d8','ff5a5f','ffc21a','36b6c9'))]
    def prof(u):   # u 0 mouth .. 1 top: radius, height
        a=u*math.pi*.86+.14*math.pi;r=3.1*math.sin(a) if a>math.pi/2 else 3.1*math.sin(a)**1.25;z=3.9-3.9*math.cos(a)*(1 if a<math.pi/2 else .80);return max(r,.0),z
    vs=[];fs=[];z0=prof(0)[1]
    for i in range(RG+1):
        r,z=prof(i/RG)
        for k in range(sg):
            f=(k%PS)/PS;b=1+.045*abs(math.sin(math.pi*f))**.7*min(1,(RG-i)/35);th=2*math.pi*k/sg;vs.append((r*b*math.cos(th),r*b*math.sin(th),z-z0))
    fs=[(i*sg+k,i*sg+(k+1)%sg,(i+1)*sg+(k+1)%sg,(i+1)*sg+k) for i in range(RG) for k in range(sg)];me=bpy.data.meshes.new('en');me.from_pydata(vs,[],fs)
    for m in cl_:me.materials.append(m)
    for p in me.polygons:
        i,k=divmod(p.index,sg);g=k//PS;f=(k%PS+.5)/PS;c=1 if g%2 else 0;tri=abs(f-.5)*2;h=i/RG
        if .40<h+.0*tri<.60:c=2 if (h-.40)/.20<(1-tri if g%2 else tri)*.999 else 3
        if h>.93 or h<.05:c=2
        p.material_index=c
    o=obj('en',me);o.rotation_euler=(.0,0,math.pi/NP)
    hp=prof(0)[0];tube('hoop',[(hp*1.03*math.cos(a),hp*1.03*math.sin(a),0) for a in np.linspace(0,2*math.pi,81)],[.07]*81,mat('hp','a5642a',.4,Coat_Weight=.4),12)
    gi=mat('gi','ffdf9a',.6,Emission_Color=lin('ffb950'),Emission_Strength=.9);sph('in',(0,0,.05),(hp*.97,hp*.97,.10),gi)
    print('mouth radius',hp,'height',prof(1)[1]-z0);C=camera((0,-26,.2),(0,0,3.4),200*26.1*36/1560,1400,1560,36);shot('p_env');done()
if 'basket' in WANT:   # rounded wide basket 4.2 x 1.5, woven, padded red rim with a rope pattern
    new();wv=[mat('w1','d2964f',.6),mat('w2','b97a35',.6)];rm=mat('rm','9a5a26',.55);pad=mat('pad','ff6b5e',.5,Sheen_Weight=.4,Coat_Weight=.15);ye=mat('ye','ffd23a',.5);Hb=1.55;NR,NS=13,64;front=[];back=[]
    def rx(z):return 1.86+.24*(z/Hb)**.8
    def pt(a,z,o=0):   # rounded box outline
        c,s=math.cos(a),math.sin(a);n=.62;return((rx(z)+o)*abs(c)**n*(1 if c>0 else -1),(rx(z)*.42+o)*abs(s)**n*(1 if s>0 else -1),z)
    AA=lambda s:[math.pi*(q/260) *s for q in range(261)]
    for i in range(NR):
        z=Hb*(i+.5)/NR
        for s,lst in((-1,front),(1,back)):lst.append(tube('r',[pt(a,z,.035*math.sin(NS*a+math.pi*i)) for a in AA(s)],[.066]*261,wv[i%2],10))
    for k in range(NS):
        a=2*math.pi*(k+.5)/NS;(front if math.sin(a)<0 else back).append(tube('st',[pt(a,z) for z in np.linspace(0,Hb,10)],[.036]*10,rm,8))
    for s,lst in((-1,front),(1,back)):
        lst.append(tube('pad',[pt(a,Hb+.07,.03) for a in AA(s)],[.135]*261,pad,18))
        for k in range(34):
            a=s*math.pi*(k+.5)/34;p=pt(a,Hb+.07,.03);lst.append(sph('d',(p[0],p[1]-.11*(1 if s<0 else 0),p[2]+.05),.042,ye,seg=14))
        lst.append(tube('bt',[pt(a,.02,.03) for a in AA(s)],[.09]*261,rm,12))
    C=camera((0,-22,4.2),(0,0,.80),240*22.3*36/560,1160,560,36)
    for o in back:o.hide_render=True
    shot('p_wbf')
    for o in back:o.hide_render=False
    for o in front:o.hide_render=True
    sph('in',(0,0,.5),(1.75,.66,.5),mat('dk','6b3d18',.9));shot('p_wbb');done()
def shape(i,n=240):
    """outline points of the five shapes, in units, centre 0,0 (ep09.py uses the same numbers)"""
    if i==0:return[(math.cos(a),math.sin(a)) for a in np.linspace(0,2*math.pi,n,False)]
    if i==4:
        o=[]
        for a in np.linspace(0,2*math.pi,n,False):o.append((1.10*math.sin(a)**3,(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))/15.0+.10))
        return o
    if i==1:P=[(-.92,-.92),(.92,-.92),(.92,.92),(-.92,.92)]
    if i==2:P=[(-1.12,-.86),(1.12,-.86),(0,1.08)]
    if i==3:P=[(r*math.sin(k*math.pi/5),r*math.cos(k*math.pi/5)-.06) for k in range(10) for r in((1.18 if k%2==0 else .56),)]
    o=[]
    for a,b in zip(P,P[1:]+P[:1]):o+=[(a[0]*(1-t)+b[0]*t,a[1]*(1-t)+b[1]*t) for t in np.linspace(0,1,n//len(P),False)]
    return o
if 'shapes' in WANT:   # puffy cushions: distance from the edge gives the thickness
    import cv2
    for i in range(5):
        new();P=np.array(shape(i));S_=400;g=np.zeros((1120,1120),np.uint8);cv2.fillPoly(g,[np.round(P*[S_,-S_]+560).astype(np.int32)],255);d=cv2.distanceTransform(g,cv2.DIST_L2,5)/S_
        h=np.where(d>0,np.sqrt(np.clip(1-(1-np.clip(d/.52,0,1))**2,0,1))*.44,0).astype(np.float32);h=cv2.GaussianBlur(h,(0,0),17)*(d>0);R0=.10
        # round the corners a little
        st=4;ys,xs=np.mgrid[0:1120:st,0:1120:st];rd=cv2.GaussianBlur((g>0).astype(np.float32),(0,0),16);lv=np.where(rd[ys,xs]>.5,h[ys,xs],-1)
        vs=[];idx=-np.ones(ys.shape,int)
        for a in range(ys.shape[0]):
            for b in range(ys.shape[1]):
                if lv[a,b]>=0:idx[a,b]=len(vs);vs.append(((xs[a,b]-560)/S_,-lv[a,b]-.02,(560-ys[a,b])/S_))
        m0=len(vs);vs+=[(x,-y,z) for x,y,z in vs];fs=[]
        for a in range(ys.shape[0]-1):
            for b in range(ys.shape[1]-1):
                q=(idx[a,b],idx[a+1,b],idx[a+1,b+1],idx[a,b+1])
                if min(q)>=0:fs+=[q,tuple(z+m0 for z in q[::-1])]
        from collections import Counter
        ec=Counter();ed={}
        for f in fs[::2]:
            for u,v in zip(f,f[1:]+f[:1]):ec[frozenset((u,v))]+=1;ed[frozenset((u,v))]=(u,v)
        fs+=[(v,u,u+m0,v+m0) for k,(u,v) in ed.items() if ec[k]==1]
        me=bpy.data.meshes.new('sh');me.from_pydata(vs,[],fs);o=obj('sh',me,mat('s%d'%i,K5[i],.28,Coat_Weight=.6,Subsurface_Weight=.10));m=o.modifiers.new('s','SMOOTH');m.factor=.5;m.iterations=18;m=o.modifiers.new('u','SUBSURF');m.render_levels=1;m.levels=1
        crop(0,0,2.7,2.7,230,36);shot(f'p_shp{i}');done()
if 'small' in WANT:   # little basket with four ropes, origin at the rim
    new();wv=[mat('w1','d2964f',.6),mat('w2','b97a35',.6)];Hb=.50
    for i in range(6):
        z=Hb*(i+.5)/6;r=.30+.06*z/Hb;tube('r',[((r+.014*math.sin(18*a+math.pi*i))*math.cos(a),(r+.014*math.sin(18*a+math.pi*i))*math.sin(a),z) for a in np.linspace(0,2*math.pi,160)],[.046]*160,wv[i%2],10)
    tube('p',[(.38*math.cos(a),.38*math.sin(a),Hb+.02) for a in np.linspace(0,2*math.pi,61)],[.055]*61,mat('pad','ff6b5e',.5),12);rp=mat('rp','fff0d0',.7)
    for s in(-1,1):
        for y in(-.12,.12):tube('l',[(s*.34,y,Hb),(s*.46,y,Hb+.75)],[.016,.016],rp,8)
    C=camera((0,-11.3,2.2),(0,0,.62),230*11.4*36/340,260,340,30);shot('p_sbk');done()
if 'cloud' in WANT:
    wm=mat('cl','ffffff',.95,Subsurface_Weight=.35,Emission_Color=lin('dfeaff'),Emission_Strength=.10)
    for k,(w,sd) in enumerate(((2.1,3),(1.5,8),(2.6,14))):
        new();R_=random.Random(sd);P=[sph('u',(0,0,.35),(w*.8,.45,.35),seg=32)]
        for j in range(15):x=-w+2*w*(j+.5)/15;e=1-(x/w)**2;P.append(sph('u',(x*.88,R_.uniform(-.25,.15),.28+.55*e*R_.uniform(.3,1)),R_.uniform(.30,.44)+.34*e*R_.uniform(.6,1),seg=28))
        o=fuse(P,.035,6);o.data.materials.clear();o.data.materials.append(wm);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
        crop(0,.62,2*w+.9,2.4,210,40);shot(f'p_cl{k}');done()

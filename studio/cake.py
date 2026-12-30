"""python3 cake.py q [names] : birthday props for Episode 7: p_cake (round cake on a plate, three star candles without flames), p_plate (plate with crumbs), p_soft (the same cake with icing that runs down), p_crumb0..2 (crumbs), p_table (round party table), p_gift (present), p_print (footprint of a duck)"""
exec(open('lib.py').read());exec(open('setup.py').read())
WANT=sys.argv[3].split(',') if len(sys.argv)>3 else ['cake','soft','plate','crumb','table','gift','print']
def new():
    global n0;n0=set(bpy.data.objects)
def done():
    for o in set(bpy.data.objects)-n0:o.hide_render=True
R=random.Random(4)
def noisy(n,a,b,sc,bump=.5,rough=.85):
    m=mat(n,a,rough);nt=m.node_tree;B=next(q for q in nt.nodes if q.type=='BSDF_PRINCIPLED');tc=nt.nodes.new('ShaderNodeTexCoord');w=nt.nodes.new('ShaderNodeTexNoise');w.inputs['Scale'].default_value=sc;w.inputs['Detail'].default_value=6;r=nt.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=lin(a);r.color_ramp.elements[1].color=lin(b);r.color_ramp.elements[0].position=.38;r.color_ramp.elements[1].position=.62
    nt.links.new(tc.outputs['Object'],w.inputs['Vector']);nt.links.new(w.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],B.inputs['Base Color']);bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=bump;bu.inputs['Distance'].default_value=.05;nt.links.new(w.outputs[0],bu.inputs['Height']);nt.links.new(bu.outputs[0],B.inputs['Normal']);return m
SPG=noisy('sponge','c9853c','f0be72',9.);PLT=mat('plate','eef6ff',.15,Coat_Weight=.8);RIM=mat('rim','4ab8ff',.25,Coat_Weight=.6)
IC=mat('icing','ff9fbe',.28,Subsurface_Weight=.25,Coat_Weight=.5);CR=mat('cream','fff3dc',.35,Subsurface_Weight=.25,Coat_Weight=.3);BL=[mat('bl%d'%i,c,.3,Coat_Weight=.6) for i,c in enumerate(('4ab8ff','ffc21a','8ad13c'))];CS=[mat('cs%d'%i,c,.35,Coat_Weight=.5) for i,c in enumerate(('38b7c9','ff7a3a','9a6bff'))];SM=mat('star','ffd23a',.25,Coat_Weight=.6,Emission_Color=lin('ffc020'),Emission_Strength=.35)
def disc(n,r,z0,z1,m,rd=.06,seg=96):
    """round slab with soft edges"""
    p=[(0,z0)]+[(r-rd+rd*math.sin(a),z0+rd-rd*math.cos(a)) for a in np.linspace(0,math.pi/2,7)]+[(r-rd+rd*math.cos(a),z1-rd+rd*math.sin(a)) for a in np.linspace(0,math.pi/2,7)]+[(0,z1)]
    vs=[(q*math.cos(2*math.pi*k/seg),q*math.sin(2*math.pi*k/seg),z) for q,z in p for k in range(seg)];fs=[(i*seg+k,i*seg+(k+1)%seg,(i+1)*seg+(k+1)%seg,(i+1)*seg+k) for i in range(len(p)-1) for k in range(seg)];me=bpy.data.meshes.new(n);me.from_pydata(vs,[],fs);return obj(n,me,m)
def ring(r,z,t,m):return tube('rg',[(r*math.cos(a),r*math.sin(a),z) for a in np.linspace(0,2*math.pi,97)],[t]*97,m,12)
def plate():disc('pl',1.30,0,.08,PLT,.035);ring(1.27,.085,.045,RIM)
def starm(x,y,z,s,rot):
    pts=[(s*(1 if i%2==0 else .50)*math.sin(i*math.pi/5),0,s*(1 if i%2==0 else .50)*math.cos(i*math.pi/5)) for i in range(10)];vs=[(0,-.32*s,0)]+pts+[(0,.32*s,0)];fs=[(0,1+i,1+(i+1)%10) for i in range(10)]+[(11,1+(i+1)%10,1+i) for i in range(10)];me=bpy.data.meshes.new('sm');me.from_pydata(vs,[],fs);o=obj('sm',me,SM);o.location=(x,y,z);o.rotation_euler=(0,rot,0)
    q=o.modifiers.new('b','BEVEL');q.width=.02;q.segments=3;q=o.modifiers.new('s','SUBSURF');q.levels=q.render_levels=2;q=o.modifiers.new('c','CAST');q.factor=0
def cake(soft):
    plate();disc('c1',1.02,.08,.50,SPG,.07);disc('cr',1.03,.46,.58,CR,.05);disc('c2',1.0,.55,.98,SPG,.07)
    P=[];sg=96;r_=random.Random(8);L_=[r_.uniform(.12,.30) for _ in range(15)]
    top=disc('ic',1.05,.93,1.09,IC,.075);P=[top]
    for i,l in enumerate(L_):   # drips all around
        a=2*math.pi*i/15+.1;l=l*(1.9+.6*(i%3)) if soft else l;rr=(.095 if soft else .085)
        for k in range(9):z=1.0-l*k/8;P.append(sph('d',((1.0+(.02 if k else 0))*math.cos(a),(1.0+.02)*math.sin(a),z),rr*(1 if k<8 else 1.22),seg=16))
        if soft and i%3==2:P.append(sph('d',(1.16*math.cos(a),1.16*math.sin(a),.12),(.17,.14,.05),seg=16))
    o=fuse(P,.022,6);o.data.materials.clear();o.data.materials.append(IC);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
    for i in range(12):   # cream dots with small sugar pearls
        a=2*math.pi*i/12;x,y=.86*math.cos(a),.86*math.sin(a);dz=-.03 if soft else 0
        for j,(q,h) in enumerate(((.125,.04),(.095,.12),(.055,.19))):sph('k',(x,y,1.09+(h if not soft else h*.5)),(q*(1.15 if soft else 1),q*(1.15 if soft else 1),q*.75),CR,seg=20)
        sph('b',(x,y,1.09+(.26 if not soft else .16)),.045,BL[i%3],seg=16)
    for i,(x,y) in enumerate(((-.46,.05),(0,-.22),(.46,.05))):   # candles with a star on top, no flame
        tl=.10*(i-1) if soft else 0
        for j in range(8):sph('w',(0,0,0),1,CS[i],seg=8).hide_render=True
        t=tube('cd',[(x+tl*k/10,y,1.05+.52*k/10) for k in range(11)],[.062]*11,CS[i],20);tube('sw',[(x+tl*k/60+.062*math.cos(k*.42),y+.062*math.sin(k*.42),1.07+.48*k/60) for k in range(61)],[.017]*61,CR,8);starm(x+tl*1.1,y-.02,1.67,.20,tl)
def cam(lookz,w,h,spp):return camera((0,-11.0,3.0),(0,0,lookz),230*11.3*36/h,w,h,spp)
if 'cake' in WANT:new();cake(0);cam(.86,660,600,40);shot('p_cake');done()
if 'soft' in WANT:new();cake(1);cam(.86,660,600,30);shot('p_soft');done()
if 'crumb' in WANT:
    for i in range(3):
        new();r_=random.Random(20+i)
        for k in range(9):
            q=r_.uniform(.05,.15) if k>1 else .19;x,y=r_.gauss(0,.26),r_.gauss(0,.20);P=[sph('u',(x+r_.uniform(-.5,.5)*q,y+r_.uniform(-.5,.5)*q,q*.6+r_.uniform(0,.5)*q),q*r_.uniform(.4,.75),seg=14) for _ in range(9)];o=fuse(P,.013,1);o.data.materials.clear();o.data.materials.append(SPG);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
        for k in range(2):sph('v',(r_.gauss(0,.25),-.25,.05),(.06,.05,.04),IC,seg=16)
        cam(.12,560,300,30);shot(f'p_crumb{i}');done()
if 'plate' in WANT:
    new();plate();r_=random.Random(31)
    for k in range(17):
        q=r_.uniform(.04,.12);a,b=r_.uniform(0,6.28),r_.uniform(.1,.85);P=[sph('u',(b*math.cos(a)+r_.uniform(-.5,.5)*q,b*math.sin(a)+r_.uniform(-.5,.5)*q,.10+q*.6),q*r_.uniform(.4,.75),seg=14) for _ in range(8)];o=fuse(P,.013,1);o.data.materials.clear();o.data.materials.append(SPG);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
    for x,y in((-.45,-.3),(.3,.2),(.55,-.45)):sph('v',(x,y,.10),(.13,.10,.045),IC,seg=20)
    cam(.10,660,260,30);shot('p_plate');done()
if 'table' in WANT:   # round table, cloth with soft folds and a yellow edge
    new();cl_=mat('cloth','fff6e6',.7,Subsurface_Weight=.1,Sheen_Weight=.3);ye=mat('ye','ffc21a',.6);dt=[mat('dt%d'%i,c,.6) for i,c in enumerate(('ff7fa6','4ab8ff','8ad13c'))];leg=mat('leg','a5642a',.5);sg=240
    rr=lambda a,u:1.62+.20*u+.075*u*math.sin(13*a);p=[(0,1.45)]+[(q,1.45) for q in(.8,1.4)]+[(1.62,1.44)]
    vs=[(q*math.cos(2*math.pi*k/sg),q*math.sin(2*math.pi*k/sg),z) for q,z in p for k in range(sg)]
    for i in range(1,15):
        u=i/14
        for k in range(sg):a=2*math.pi*k/sg;vs.append((rr(a,u**.7)*math.cos(a),rr(a,u**.7)*math.sin(a),1.44-.72*u-.03*math.sin(13*a)*u))
    n=len(p)+14;fs=[(i*sg+k,i*sg+(k+1)%sg,(i+1)*sg+(k+1)%sg,(i+1)*sg+k) for i in range(n-1) for k in range(sg)];me=bpy.data.meshes.new('tb');me.from_pydata(vs,[],fs);o=obj('tb',me,cl_);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.03
    tube('hem',[(rr(a,1)*math.cos(a),rr(a,1)*math.sin(a),.72-.03*math.sin(13*a)) for a in np.linspace(0,2*math.pi,241)],[.045]*241,ye,10)
    for i in range(26):
        for row,z in enumerate((1.20,.94)):
            a=2*math.pi*(i+.5*row)/26;u=(1.44-z)/.72;q=rr(a,u**.7)+.015;s=sph('dot',((q+.03)*math.cos(a),(q+.03)*math.sin(a),z),(.075,.03,.075),dt[(i+row)%3],(0,0,a+math.pi/2),20)
    for a in(-2.3,-.84,.84,2.3):tube('lg',[(.95*math.cos(a),.95*math.sin(a),1.4),(1.15*math.cos(a),1.15*math.sin(a),0)],[.10,.075],leg,16)
    C=camera((0,-11.0,3.2),(0,0,.80),230*11.2*36/520,940,520,30);shot('p_table');done()
if 'gift' in WANT:
    new();import bmesh
    def bx(c,h,m):
        b=bmesh.new();bmesh.ops.create_cube(b,size=2);me=bpy.data.meshes.new('g');b.to_mesh(me);b.free();o=obj('g',me,m);o.location=c;o.scale=h;q=o.modifiers.new('b','BEVEL');q.width=.05;q.segments=4;return o
    g1=mat('g1','35b9c4',.35,Coat_Weight=.4);g2=mat('g2','ffd23a',.35,Coat_Weight=.5);S_=[bx((0,0,.42),(.55,.5,.42),g1),bx((0,0,.90),(.62,.57,.10),g1),bx((0,0,.50),(.10,.585,.52),g2),bx((0,0,.50),(.635,.10,.52),g2)]
    for s in(-1,1):
        o=tube('bw',[(s*(.02+.30*math.sin(t)),-.05,1.04+.30*(1-math.cos(t))*.6+.10*math.sin(t)) for t in np.linspace(0,math.pi*1.95,30)],[.055]*30,g2,12)
    sph('kn',(0,-.06,1.08),.10,g2);cam(.72,360,400,24);shot('p_gift');done()
if 'print' in WANT:   # a duck's footprint pressed in soft earth, seen from a low angle
    new();er=noisy('earth','7a4a26','9a6436',5.,.4,.95);dk=mat('dkp','4a2a14',.95)
    for a in(-.55,0,.55):tube('t',[(0,-.30,0),(.95*math.sin(a),-.30+.95*math.cos(a),0)],[.10,.075],dk,12);sph('e',(.95*math.sin(a),-.30+.95*math.cos(a),0),(.10,.12,.06),dk,seg=20)
    me=bpy.data.meshes.new('wb');A3=[(0,-.32,0)]+[((.95-.16*abs(math.sin(q*5.7)))*math.sin(q),-.30+(.95-.16*abs(math.sin(q*5.7)))*math.cos(q),0) for q in np.linspace(-.55,.55,25)];me.from_pydata([(x,y,.02) for x,y,z in A3],[],[(0,i,i+1) for i in range(1,25)]);obj('wb',me,mat('wbm','6b3f20',.95),False)
    sph('h',(0,-.40,0),(.14,.16,.05),dk,seg=20);C=camera((0,-7.0,9.0),(0,.12,0),230*11.4*36/300,340,300,24);shot('p_print');done()

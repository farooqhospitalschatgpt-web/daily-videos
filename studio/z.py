import bpy,math,random,sys,time
import numpy as np
from mathutils import Vector as V,Matrix,noise
PCT=int(sys.argv[1]);SPP=int(sys.argv[2]);OUT=sys.argv[3];FUR=float(sys.argv[4]) if len(sys.argv)>4 else 1
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene;col=S.collection
def lin(h):return tuple(((int(h[i:i+2],16)/255)+.055)**2.4/1.055**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/255/12.92 for i in(0,2,4))+(1,)
def mat(n,c,rough=.5,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED');b.inputs['Base Color'].default_value=lin(c) if isinstance(c,str) else c;b.inputs['Roughness'].default_value=rough
    for q,v in k.items():b.inputs[q.replace('_',' ')].default_value=v
    return m
def obj(n,me,m=None,smooth=True):
    o=bpy.data.objects.new(n,me);col.objects.link(o)
    if m:me.materials.append(m)
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def sph(n,c,r,m=None,rot=(0,0,0),seg=48):
    import bmesh
    b=bmesh.new();bmesh.ops.create_uvsphere(b,u_segments=seg,v_segments=seg//2,radius=1);me=bpy.data.meshes.new(n);b.to_mesh(me);b.free()
    o=obj(n,me,m);o.location=c;o.scale=r if hasattr(r,'__len__') else(r,)*3;o.rotation_euler=rot;return o
def tube(n,pts,rs,m,seg=20,twist=None):
    P=[V(p) for p in pts];vs=[];fs=[]
    for i,p in enumerate(P):
        t=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized();a=t.cross(V((0,1,0)));a=a.normalized() if a.length>.01 else V((1,0,0));b=t.cross(a)
        for k in range(seg):
            u=2*math.pi*k/seg;r=rs[i]
            if twist:
                q=u-twist*i/len(P);r=r*(.72+.42*abs(math.cos(q))**1.5)*(1+.045*math.sin(i*1.9))
            vs.append(p+(a*math.cos(u)+b*math.sin(u))*r)
    for i in range(len(P)-1):
        for k in range(seg):fs.append((i*seg+k,i*seg+(k+1)%seg,(i+1)*seg+(k+1)%seg,(i+1)*seg+k))
    fs+=[tuple(range(seg))[::-1],tuple((len(P)-1)*seg+k for k in range(seg))]
    me=bpy.data.meshes.new(n);me.from_pydata(vs,[],fs);return obj(n,me,m)
def cap(a,b,r,r2=None,n=9):
    a,b=V(a),V(b);return [sph('c',a.lerp(b,i/(n-1)),r+(((r2 or r)-r)*i/(n-1)),seg=24) for i in range(n)]
def sel(os,act):
    bpy.ops.object.select_all(action='DESELECT')
    for o in os:o.select_set(True)
    bpy.context.view_layer.objects.active=act
def fuse(os,vox,sm=8):
    sel(os,os[0]);bpy.ops.object.join();o=os[0];bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    m=o.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=vox;m.use_smooth_shade=True;m2=o.modifiers.new('s','SMOOTH');m2.factor=.5;m2.iterations=sm
    for q in('r','s'):bpy.ops.object.modifier_apply(modifier=q)
    return o
def fur(o,n,L,child=14,rr=.0045,slot=1,down=-.012,rough=.03,dens=None,clump=.25):
    m=o.modifiers.new('f','PARTICLE_SYSTEM');ps=o.particle_systems[-1];s=ps.settings;s.type='HAIR';s.use_advanced_hair=True;s.count=int(n*FUR);s.hair_length=L;s.hair_step=4;s.render_step=3
    s.normal_factor=.01;s.object_align_factor=(0,0,down);s.factor_random=.003;s.child_type='INTERPOLATED';s.rendered_child_count=child;s.clump_factor=clump;s.roughness_1=rough*.4;s.roughness_2=rough;s.roughness_endpoint=rough
    s.root_radius=1;s.tip_radius=.15;s.radius_scale=rr;s.material=slot
    if dens:ps.vertex_group_density=dens
    return s
# ---------- fur material with painted colours
def furmat():
    m=bpy.data.materials.new('fur');m.use_nodes=True;t=m.node_tree;b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED');a=t.nodes.new('ShaderNodeAttribute');a.attribute_name='Col';b.inputs['Roughness'].default_value=.6;b.inputs['Specular IOR Level'].default_value=.25;b.inputs['Sheen Weight'].default_value=.15
    t.links.new(a.outputs['Color'],b.inputs['Base Color']);return m
FM=furmat()
sm=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
# ---------- Zuzu body
parts=[sph('b',(0,0,1.15),(.62,.52,.74)),sph('ch',(0,-.02,1.62),(.5,.42,.4)),sph('h',(0,0,2.78),(1.06,.93,.92)),sph('mz',(0,-.66,2.43),(.56,.5,.37)),sph('ck1',(.45,-.5,2.45),(.42,.38,.36)),sph('ck2',(-.45,-.5,2.45),(.42,.38,.36)),sph('nk',(0,0,2.0),(.38,.36,.4)),sph('tl',(-.15,.58,1.05),(.13,.25,.13))]
for s in(-1,1):parts+=cap((s*.3,-.02,.75),(s*.32,-.03,.12),.25,.2)
parts+=cap((-.45,-.05,1.62),(-.85,-.16,1.2),.2,.16)+cap((-.85,-.16,1.2),(-.92,-.42,.95),.16,.14)
parts+=cap((.45,-.05,1.62),(1.0,-.22,1.48),.2,.16)+cap((1.0,-.22,1.48),(1.3,-.42,1.92),.16,.14)
Z=fuse(parts,.032,7);Z.name='zuzu';me=Z.data
co=np.zeros(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3);x,y,z=co.T
# open smile
zc=2.36+.55*x**2;h=np.clip(1-(x/.36)**2,0,1);mo=sm(0,.06,h)*sm(-.03,.015,zc-z)*sm(-.03,.03,z-(zc-.27*np.sqrt(h)))*(y<-.6)
co[:,1]+=mo*.3;me.vertices.foreach_set('co',co.ravel());me.update()
tan,cream,pink,dark=[np.array(lin(q)[:3]) for q in('e39a55','fff0d6','ee8f78','4a0f1c')]
def mix(a,b,k):return a*(1-k[:,None])+b*k[:,None]
nz=np.array([noise.noise(V(p)*2.2) for p in co]);c=np.repeat(tan[None],len(co),0)*(1+.22*nz[:,None])
fm=sm(1.15,.8,np.sqrt((x/.62)**2+((z-2.42)/.43)**2))*(y<-.3);c=mix(c,cream,fm)
tm=sm(1.12,.8,np.sqrt((x/.43)**2+((z-1.12)/.62)**2))*(y<-.12);c=mix(c,cream,tm)
for s in(-1,1):
    c=mix(c,cream*.95,sm(1.15,.75,np.sqrt(((x-s*.42)/.42)**2+((z-2.9)/.44)**2))*(y<-.3)*.75);c=mix(c,pink,.55*sm(1,.1,np.sqrt(((x-s*.72)/.24)**2+((z-2.47)/.17)**2))*(y<0))
def paint(me,c):
    at=me.color_attributes.new('Col','BYTE_COLOR','CORNER');li=np.zeros(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',li);at.data.foreach_set('color',np.c_[c,np.ones(len(c))].astype(np.float32)[li].ravel());me.color_attributes.active_color=at;me.color_attributes.render_color_index=0
paint(me,c)
vg=Z.vertex_groups.new(name='d')
eyeC=[(s*.41,-.64,2.88) for s in(-1,1)]
d=(mo<.02).astype(float)
for e in eyeC:d*=(np.linalg.norm(co-np.array(e),axis=1)>.37)
d*=(np.linalg.norm((co-np.array((0,-1.13,2.62)))/np.array((.18,.2,.13)),axis=1)>1)
d=np.where((z>1.76)&(z<1.98)&(np.hypot(x,y)<.62),0,d)
for i,q in enumerate(d):
    if q>.02:vg.add([i],float(q),'REPLACE')
me.materials.clear();me.materials.append(FM);me.materials.append(mat('mouth','4a0f1c',.45))
for p in me.polygons:
    if min(mo[v] for v in p.vertices)>.12:p.material_index=1
fur(Z,16000,.085,16,dens='d')
# ears
pinkm=mat('ear','f3a08f',.7,Subsurface_Weight=.4);
for s in(-1,1):
    e=sph('ear',(s*1.42,.0,2.72),(.52,.11,.25),None,(0,s*.38,s*-.12));sel([e],e);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    paint(e.data,np.repeat(np.array(lin('e39a55')[:3])[None],len(e.data.vertices),0));e.data.materials.append(FM)
    g=e.vertex_groups.new(name='d')
    for v in e.data.vertices:
        if v.co.y>-.045 or (v.co.x/.4)**2+(v.co.z/.17)**2>1:g.add([v.index],1,'REPLACE')
    fur(e,2200,.07,14,dens='d')
    sph('in',(s*1.40,-.045,2.71),(.41,.085,.175),pinkm,(0,s*.38,s*-.12))
# hooves, nose, mouth inside
hoof=mat('hoof','3b2327',.35,Coat_Weight=.4)
for s in(-1,1):sph('hf',(s*.33,-.09,.09),(.25,.3,.13),hoof)
sph('hd',(-.93,-.47,.89),(.17,.18,.17),hoof);sph('hd',(1.33,-.45,1.99),(.17,.18,.18),hoof)
sph('nose',(0,-1.13,2.63),(.15,.1,.105),mat('nose','3a1f22',.22,Coat_Weight=.8))
sph('tongue',(0,-.86,2.13),(.19,.17,.1),mat('tg','e0566a',.3,Subsurface_Weight=.3))
# eyes
def eyemat(iris,ir2):
    m=bpy.data.materials.new('eye');m.use_nodes=True;t=m.node_tree;N=t.nodes;b=next(q for q in N if q.type=='BSDF_PRINCIPLED');b.inputs['Roughness'].default_value=.05;b.inputs['Coat Weight'].default_value=1;b.inputs['Coat Roughness'].default_value=.01
    tc=N.new('ShaderNodeTexCoord');vm=N.new('ShaderNodeVectorMath');vm.operation='DOT_PRODUCT';vm.inputs[1].default_value=(0,-1,0);nn=N.new('ShaderNodeVectorMath');nn.operation='NORMALIZE';r=N.new('ShaderNodeValToRGB');t.links.new(tc.outputs['Object'],nn.inputs[0]);t.links.new(nn.outputs[0],vm.inputs[0]);t.links.new(vm.outputs['Value'],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Base Color'])
    e=r.color_ramp.elements;e[0].position=.0;e[0].color=lin('f4efe9');e[1].position=.70;e[1].color=lin('f7f2ec')
    for p,q in((.715,'2a150c'),(.75,iris),(.83,ir2),(.865,'050305'),(.96,'020102')):
        k=e.new(p);k.color=lin(q)
    return m
EM=eyemat('5a2c10','c27a2c');lidm=mat('lid','b9763f',.6,Subsurface_Weight=.2)
def aim(o,tx,tz):o.rotation_euler=(tz,0,tx)
for s,e in zip((-1,1),eyeC):
    o=sph('eye',e,.335,EM,seg=64);aim(o,-s*.05-.05,-.02)
    l=sph('lid',e,.362,lidm,seg=64);import bmesh;b=bmesh.new();b.from_mesh(l.data);bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(0,0,.80),plane_no=(0,-.22,1),clear_inner=True);b.to_mesh(l.data);b.free()
    l2=sph('lid2',e,.352,lidm,seg=64);b=bmesh.new();b.from_mesh(l2.data);bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(0,0,-.72),plane_no=(0,.2,-1),clear_inner=True);b.to_mesh(l2.data);b.free()
hb=mat('hb','4b2817',.55,Sheen_Weight=.3)
def tuft(n,c,r,cnt,L,down,rot=(0,0,0),child=20,k=.0065):
    o=sph(n,c,r,hb,rot,24);sel([o],o);bpy.ops.object.transform_apply(location=False,rotation=True,scale=True);s=fur(o,cnt,L,child,k,1,down,.05,None,.55);return s
for s in(-1,1):tuft('brow',(s*.42,-.78,3.40),(.17,.04,.024),220,.045,0,(0,s*-.1,0),14,.005)
t=tuft('tuft',(0,-.42,3.56),(.27,.22,.13),420,.3,-.004);t.normal_factor=.02;t.object_align_factor=(0,-.018,-.004)
t=tuft('beard',(0,-.8,2.02),(.12,.09,.07),200,.26,-.05);t.object_align_factor=(0,-.008,-.04)
# horns
hm=mat('horn','a87446',.42,Coat_Weight=.15);nt=hm.node_tree;B=next(q for q in nt.nodes if q.type=='BSDF_PRINCIPLED');w=nt.nodes.new('ShaderNodeTexNoise');w.inputs['Scale'].default_value=14;r=nt.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=lin('6d4428');r.color_ramp.elements[1].color=lin('d3a470');r.color_ramp.elements[0].position=.35;r.color_ramp.elements[1].position=.65;nt.links.new(w.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],B.inputs['Base Color']);bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.35;nt.links.new(w.outputs[0],bu.inputs['Height']);nt.links.new(bu.outputs[0],B.inputs['Normal'])
for s in(-1,1):
    P=[];Rr=[]
    for i in range(90):
        u=i/89;P.append((s*(.4+.52*u-.12*math.sin(u*3)),.02+.12*u,3.42+1.12*u));Rr.append(.21*(1-u)**.75+.025)
    tube('horn',P,Rr,hm,40,twist=s*2*math.pi*1.7)
# scarf
sc=mat('scarf','c4161c',.85,Sheen_Weight=.6);nt=sc.node_tree;B=next(q for q in nt.nodes if q.type=='BSDF_PRINCIPLED');tc=nt.nodes.new('ShaderNodeTexCoord');vo=nt.nodes.new('ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=5.5;vo.inputs['Randomness'].default_value=.25;r=nt.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=lin('ffc93a');r.color_ramp.elements[1].color=lin('c4161c');r.color_ramp.elements[0].position=.2;r.color_ramp.elements[1].position=.23;nt.links.new(tc.outputs['Object'],vo.inputs['Vector']);nt.links.new(vo.outputs['Distance'],r.inputs[0]);nt.links.new(r.outputs[0],B.inputs['Base Color']);wv=nt.nodes.new('ShaderNodeTexNoise');wv.inputs['Scale'].default_value=60;bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.4;nt.links.new(wv.outputs[0],bu.inputs['Height']);nt.links.new(bu.outputs[0],B.inputs['Normal'])
A=[2*math.pi*i/60 for i in range(61)]
tube('sc1',[(.53*math.cos(a),.47*math.sin(a)-.02,1.84+.05*math.sin(2*a)) for a in A],[.15+.012*math.sin(a*9) for a in A],sc,20)
tube('sc2',[(.5*math.cos(a),.45*math.sin(a)-.04,1.95+.04*math.sin(a+1)) for a in A],[.115+.01*math.sin(a*7) for a in A],sc,20)
sph('knot',(-.2,-.56,1.82),(.16,.12,.15),sc)
vs=[];n=26
for i in range(n):
    u=i/(n-1);wd=.13+.08*u
    for k in range(11):
        q=k/5-1;vs.append((-.24-.12*u+q*wd,-.6-.05*math.sin(u*3)+.025*math.sin(q*6+u*4),1.76-.72*u))
mm=bpy.data.meshes.new('sct');mm.from_pydata(vs,[],[(i*11+k,i*11+k+1,(i+1)*11+k+1,(i+1)*11+k) for i in range(n-1) for k in range(10)]);o=obj('sct',mm,sc);q=o.modifiers.new('t','SOLIDIFY');q.thickness=.045;o.modifiers.new('ss','SUBSURF').render_levels=1
# ---------- Jugnu
J=bpy.data.objects.new('J',None);col.objects.link(J);J.location=(-1.32,-.9,4.22);J.scale=(.5,)*3;J.rotation_euler=(0,.12,.22)
bl=mat('jb','3f57e0',.38,Subsurface_Weight=.25,Coat_Weight=.35,Sheen_Weight=.3);lb=mat('jf','9fb2ff',.42,Subsurface_Weight=.35,Coat_Weight=.2);dk=mat('jd','232c86',.35,Coat_Weight=.5);ye=mat('jy','ffc21f',.3,Emission_Color=lin('ffc928'),Emission_Strength=2)
def jp(o):o.parent=J;return o
jp(sph('jh',(0,0,.3),(.86,.76,.76),bl));jp(sph('jf',(0,-.2,.18),(.7,.6,.56),lb));jp(sph('jt',(0,.05,-.6),(.42,.38,.42),dk))
gl=mat('glow','ffe25a',.4,Emission_Color=lin('ffd42e'),Emission_Strength=7);jp(sph('ja',(0,.1,-1.12),(.44,.42,.6),gl))
JE=eyemat('0f5148','35c49a')
for s in(-1,1):
    o=jp(sph('je',(s*.32,-.58,.34),.29,JE,seg=64));aim(o,.12-s*.05,0)
    jp(tube('an',[(s*(.25+.28*u),-.1-.1*u,.98+.62*u-.16*u*u) for u in np.linspace(0,1,14)],[.04]*14,dk,12));jp(sph('at',(s*.54,-.2,1.46),.12,ye))
    jp(tube('arm',[(s*(.36+.3*u),-.15-.1*u,-.45-.1*u+.22*u*u) for u in np.linspace(0,1,10)],[.075]*10,dk,12));jp(sph('ha',(s*.68,-.26,-.33),.1,dk))
    jp(sph('ch',(s*.5,-.62,.05),(.12,.05,.085),mat('jc','ff8f9f',.5)))
A=np.linspace(-1,1,17);jp(tube('sm',[(.2*a,-.785-.0*a*a,-.02-.1*(1-a*a)) for a in A],[.024]*17,mat('sm','1c1240',.4),10))
wg=bpy.data.materials.new('wing');wg.use_nodes=True;t=wg.node_tree;b=next(q for q in t.nodes if q.type=='BSDF_PRINCIPLED');b.inputs['Base Color'].default_value=lin('d9f4ff');b.inputs['Roughness'].default_value=.12;b.inputs['Alpha'].default_value=.42;b.inputs['Coat Weight'].default_value=1;b.inputs['Emission Color'].default_value=lin('bfe9ff');b.inputs['Emission Strength'].default_value=.15
for s in(-1,1):
    jp(sph('w1',(s*1.12,.42,.25),(.88,.025,.36),wg,(0,-s*.5,s*.25)));jp(sph('w2',(s*.92,.42,-.42),(.62,.025,.27),wg,(0,s*.22,s*.25)))
L=bpy.data.lights.new('jl','POINT');L.energy=28;L.color=(1,.75,.25);L.shadow_soft_size=.25;o=bpy.data.objects.new('jl',L);o.location=(-1.35,-1.25,3.45);col.objects.link(o)
# ---------- meadow
def ground():
    n=150;vs=[];fs=[]
    for j in range(n):
        for i in range(n):
            X=(i/(n-1)-.5)*34;Y=-9+j/(n-1)*44;vs.append((X,Y,gz(X,Y)))
    for j in range(n-1):
        for i in range(n-1):fs.append((j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i))
    me=bpy.data.meshes.new('g');me.from_pydata(vs,[],fs);return obj('g',me,mat('soil','3f6b22',.9))
def gz(X,Y):
    r=math.hypot(X,Y);f=min(1,max(0,(r-1.2)/3));return f*(.35*noise.noise(V((X*.16,Y*.16,3)))+.0)+max(0,Y-4)*.045*(1+.6*math.sin(X*.25+1))
g=ground()
def grassmat(a,b2):
    m=mat('grass',a,.55,Subsurface_Weight=.0);t=m.node_tree;b=next(q for q in t.nodes if q.type=='BSDF_PRINCIPLED');hi=t.nodes.new('ShaderNodeHairInfo');r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=lin(a);r.color_ramp.elements[1].color=lin(b2);t.links.new(hi.outputs['Intercept'],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Base Color']);b.inputs['Transmission Weight'].default_value=0
    return m
g.data.materials.append(grassmat('2f6418','a9d64a'))
near=g.vertex_groups.new(name='n')
for v in g.data.vertices:
    X,Y,_=v.co;w=max(.0,min(1,1.25-abs(Y+1)/11))*(1 if abs(X)<4+max(0,Y+9)*.3 else 0)
    if w>0:near.add([v.index],w,'REPLACE')
s=fur(g,30000,.42,12,.014,2,0,.09,'n',.1);s.normal_factor=.03;s.factor_random=.012;s.brownian_factor=.01;s.object_align_factor=(0,0,0)
R=random.Random(4);fc=[mat('fl%d'%i,q,.5,Subsurface_Weight=.2) for i,q in enumerate(('ffa200','ffffff','ffb300','ff7a00','ffc400'))];ym=mat('fy','ffb81c',.6)
def flower():
    X=R.uniform(-3.6,3.6);Y=R.uniform(-4.6,5)
    if abs(X)<.75 and -1.4<Y<1:return
    h=R.uniform(.3,.48);z0=gz(X,Y);m=R.choice(fc);tilt=R.uniform(-.3,.3);k=R.uniform(.8,1.25)
    for a in range(6):
        q=a*math.pi/3;e=sph('p',(X+.085*k*math.cos(q),Y+.085*k*math.sin(q)-.02,z0+h+.03*math.sin(q)),(.075*k,.05*k,.022),m,(0.5,tilt,q),12)
    sph('c',(X,Y-.02,z0+h+.02),(.045*k,.045*k,.035),ym,seg=12);tube('st',[(X,Y,z0),(X,Y,z0+h)],[.012,.01],hstem,6)
hstem=mat('stem','4e8c2c',.6)
for _ in range(150):flower()
def big(X,Y,h,k):
    z0=0;m=R.choice([fc[0],fc[2],fc[4]])
    for a in range(9):
        q=a*2*math.pi/9;sph('p',(X+.12*k*math.cos(q),Y+.1*k*math.sin(q),h+.02*math.sin(q)),(.1*k,.045*k,.02),m,(.45,0,q),12)
    sph('c',(X,Y,h+.03),(.06*k,.06*k,.04),ym,seg=12);tube('st',[(X,Y,0),(X,Y,h)],[.012,.01],hstem,6)
for X,Y,h in((-1.25,-7.6,1.32),(-.85,-8.0,1.36),(1.0,-7.7,1.26),(1.35,-7.2,1.3),(.7,-8.2,1.4),(-1.5,-6.8,1.12),(-.2,-7.9,1.2)):big(X,Y,h,1.25)
tm1=mat('pine','1d5a3c',.8);tk=mat('trunk','4a2f22',.9)
def pine(X,Y,k):
    z0=gz(X,Y);tube('tr',[(X,Y,z0-.2),(X,Y,z0+1.2*k)],[.16*k,.12*k],tk,10)
    for i in range(6):
        n=30;r0=(1.25-i*.19)*k;zb=z0+(.7+i*.55)*k;vs=[(X,Y,zb+1.0*k)]+[(X+r0*(1 if q%2 else .72)*math.cos(2*math.pi*q/n),Y+r0*(1 if q%2 else .72)*math.sin(2*math.pi*q/n),zb-(.12 if q%2 else -.05)*k) for q in range(n)]
        me=bpy.data.meshes.new('p');me.from_pydata(vs,[],[(0,q+1,(q+1)%n+1) for q in range(n)]);obj('p',me,tm1,False)
for X,Y,k in((-4.4,9,1.2),(-5.6,11,1.5),(4.6,10,1.35),(5.9,12.5,1.6),(-3.1,15,1.3),(3.0,16.5,1.2),(-8,16,2),(8.2,17,2)):pine(X,Y,k)
# mountains
mt=mat('mt','6a5a9c',.9);nt=mt.node_tree;B=next(q for q in nt.nodes if q.type=='BSDF_PRINCIPLED');ge=nt.nodes.new('ShaderNodeNewGeometry');sx=nt.nodes.new('ShaderNodeSeparateXYZ');no=nt.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=.35;ad=nt.nodes.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=5;r=nt.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=9.6;r.inputs[2].default_value=10.6;mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=lin('4f6f7d');mx.inputs[7].default_value=lin('fff4fa')
nt.links.new(ge.outputs['Position'],sx.inputs[0]);nt.links.new(ge.outputs['Position'],no.inputs['Vector']);nt.links.new(no.outputs[0],ad.inputs[0]);nt.links.new(sx.outputs[2],ad.inputs[2]);nt.links.new(ad.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],mx.inputs[0]);nt.links.new(mx.outputs[2],B.inputs['Base Color'])
n=170;vs=[];pk=[(-13,52,13),(-3,60,17),(9,55,14.5),(20,60,15),(-24,58,15),(3,50,9)]
for j in range(90):
    for i in range(n):
        X=(i/(n-1)-.5)*74;Y=38+j*.45;z=max([p[2]-1.15*math.hypot(X-p[0],(Y-p[1])*.8)*(1+.12*math.sin(math.atan2(Y-p[1],X-p[0])*9)) for p in pk]+[1.0]);z+=(1.6*noise.fractal(V((X*.28,Y*.28,1)),1,2,5) if z>1 else .3);vs.append((X,Y,z))
me=bpy.data.meshes.new('mt');me.from_pydata(vs,[],[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(89) for i in range(n-1)]);obj('mt',me,mt)
# floating pollen
pm=mat('pollen','fff0b0',.5,Emission_Color=lin('ffe89a'),Emission_Strength=5)
for _ in range(34):sph('po',(R.uniform(-2.6,2.6),R.uniform(-4,4),R.uniform(.4,5.2)),R.uniform(.007,.016),pm,seg=8)
# ---------- light
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;t=W.node_tree;bgn=next(q for q in t.nodes if q.type=='BACKGROUND');tc=t.nodes.new('ShaderNodeTexCoord');sx=t.nodes.new('ShaderNodeSeparateXYZ');r=t.nodes.new('ShaderNodeValToRGB');t.links.new(tc.outputs['Generated'],sx.inputs[0]);t.links.new(sx.outputs[2],r.inputs[0]);t.links.new(r.outputs[0],bgn.inputs[0]);e=r.color_ramp.elements;e[0].position=0;e[0].color=lin('ffe3b0');e[1].position=1;e[1].color=lin('2f7f9c')
for p,q in((.1,'e9dcc0'),(.2,'9ccbd0'),(.36,'5aa6b8')):
    k=e.new(p);k.color=lin(q)
bgn.inputs[1].default_value=.85
cn=t.nodes.new('ShaderNodeTexNoise');cn.inputs['Scale'].default_value=4.2;cn.inputs['Detail'].default_value=9;cn.inputs['Roughness'].default_value=.52;mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,1.9);mp.inputs['Location'].default_value=(.35,.2,.1);t.links.new(tc.outputs['Generated'],mp.inputs[0]);t.links.new(mp.outputs[0],cn.inputs['Vector'])
cr=t.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.47;cr.color_ramp.elements[0].color=(0,0,0,1);cr.color_ramp.elements[1].position=.56;t.links.new(cn.outputs[0],cr.inputs[0]);cm=t.nodes.new('ShaderNodeMix');cm.data_type='RGBA';cm.inputs[7].default_value=(1.5,1.28,1.02,1);t.links.new(cr.outputs[0],cm.inputs[0]);t.links.new(r.outputs[0],cm.inputs[6]);t.links.new(cm.outputs[2],bgn.inputs[0])
def light(ty,loc,to,en,c,size=1,name='l'):
    L=bpy.data.lights.new(name,ty);L.energy=en;L.color=c
    if ty=='AREA':L.size=size
    if ty=='SUN':L.angle=.05
    o=bpy.data.objects.new(name,L);col.objects.link(o);o.location=loc;o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler();return o
light('SUN',(6,8,8),(0,0,1.5),9,(1,.70,.38));light('AREA',(-4.5,-7,6.5),(0,0,2.2),760,(1,.86,.66),3.2);light('AREA',(5,-5,3),(0,0,2),130,(.75,.82,1),4);light('AREA',(-4,4.5,5),(0,0,2.8),700,(1,.8,.5),2.5)
cam=bpy.data.cameras.new('c');C=bpy.data.objects.new('c',cam);col.objects.link(C);S.camera=C;C.location=(-.05,-11.5,2.15);C.rotation_euler=(V((-.05,0,2.62))-C.location).to_track_quat('-Z','Y').to_euler();cam.sensor_fit='VERTICAL';cam.sensor_height=36;cam.lens=62;cam.dof.use_dof=True;cam.dof.focus_distance=10.6;cam.dof.aperture_fstop=.5
S.render.engine='CYCLES';cy=S.cycles;cy.samples=SPP;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.03;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=5;cy.diffuse_bounces=2;cy.glossy_bounces=2;cy.transparent_max_bounces=6;cy.sample_clamp_indirect=4;cy.use_light_tree=True
S.render.resolution_x=1080;S.render.resolution_y=1920;S.render.resolution_percentage=PCT;S.view_settings.view_transform='Khronos PBR Neutral'
try:pass
except Exception as ex:print(ex)
S.view_settings.exposure=.0;S.render.use_persistent_data=True
S.render.filepath=OUT;S.render.image_settings.file_format='PNG'
if len(sys.argv)>5:
    # speed test: characters only, background would be a pre-rendered plate
    for o in list(bpy.data.objects):
        if o.name.split('.')[0] in('g','p','c','st','mt','tr','po') and o is not C:o.hide_render=True
    S.render.film_transparent=True
if __name__=='__main__':
    t0=time.time();bpy.ops.render.render(write_still=True);print('RENDER',round(time.time()-t0,1))

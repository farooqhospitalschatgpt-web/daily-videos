exec(open('lib.py').read());exec(open('setup.py').read())
import bmesh
def paint(me,cc):
    at=me.color_attributes.new('Col','BYTE_COLOR','CORNER');at.data.foreach_set('color',list(lin(cc))*len(me.loops));me.color_attributes.active_color=at;me.color_attributes.render_color_index=0
n0=set(bpy.data.objects)
# flowers, facing camera
ym=mat('fy','ff9d0a',.6)
for i,q in enumerate(('ff5d8f','ffffff','ffc400','9a6bff','ff7a1a','4aa8ff')):
    X=i*4;m=mat('f%d'%i,q,.45,Subsurface_Weight=.2)
    for ring,(rr,ln,off) in enumerate(((.36,.27,0),(.25,.2,.3))):
        for a in range(9):
            t=a*2*math.pi/9+off;o=sph('p',(X+rr*math.cos(t),-.05-.07*ring,rr*math.sin(t)),(ln,.035,.115),m,(0,-t,0),24)
    c=sph('c',(X,-.14,0),(.17,.1,.17),ym,seg=32);k=fur(c,300,.05,8,.012,1,0,.02)
crop(0,0,1.4,1.4,230,12)
C=S.camera
for i in range(6):C.location.x=i*4;shot(f'p_f{i}')
for o in set(bpy.data.objects)-n0:o.hide_render=True
# bush
n1=set(bpy.data.objects);R=random.Random(2);P=[]
for i in range(16):
    a=R.uniform(-1,1);P.append(sph('b',(a*1.25,R.uniform(-.3,.4),.55+R.uniform(0,.75)*(1-a*a)),R.uniform(.42,.6),seg=24))
b=fuse(P,.07,3);bm_=mat('leafb','2f6418',.8);b.data.materials.append(bm_)
lf=sph('leaf',(0,0,-40),(1,1,1),None,(0,0,0),16);lf.data.materials.clear()
LM=mat('leaf','6fae2c',.5,Subsurface_Weight=.15);nt=LM.node_tree;B=next(q for q in nt.nodes if q.type=='BSDF_PRINCIPLED');oi=nt.nodes.new('ShaderNodeObjectInfo');rr=nt.nodes.new('ShaderNodeValToRGB');rr.color_ramp.elements[0].color=lin('3f7f1c');rr.color_ramp.elements[1].color=lin('a5cf3f');nt.links.new(oi.outputs['Random'],rr.inputs[0]);nt.links.new(rr.outputs[0],B.inputs['Base Color'])
vs=[(0,0,0),(.35,.05,.22),(.75,.0,.2),(1.1,-.05,0),(.75,0,-.2),(.35,.05,-.22)];me=bpy.data.meshes.new('lv');me.from_pydata(vs,[],[(0,1,2,3,4,5)]);lf.data=me;me.materials.append(LM)
m=b.modifiers.new('l','PARTICLE_SYSTEM');s=b.particle_systems[-1].settings;s.type='HAIR';s.use_advanced_hair=True;s.count=5200;s.hair_length=1;s.render_type='OBJECT';s.instance_object=lf;s.particle_size=.17;s.size_random=.5;s.use_rotations=True;s.rotation_mode='NOR';s.rotation_factor_random=.45;s.phase_factor_random=2
fl=[mat('bf%d'%i,q,.5) for i,q in enumerate(('ff7fae','ffffff'))]
for i in range(16):
    a=R.uniform(-1.3,1.3);sph('bf',(a,-.75+abs(a)*.18,R.uniform(.3,1.25)*(1-.25*a*a)),(.075,.05,.075),R.choice(fl),seg=12)
crop(0,.85,4,2.3,230,14);shot('p_bush')
for o in set(bpy.data.objects)-n1:o.hide_render=True
# bunny ears + top of head
n2=set(bpy.data.objects);wh='fbf4ee'
def furry(o,n,L):paint(o.data,wh);o.data.materials.clear();o.data.materials.append(FM);fur(o,n,L,14)
pk=mat('pk','f7a9b0',.7,Subsurface_Weight=.4)
for s in(-1,1):
    e=sph('e',(s*.3,0,1.25),(.2,.1,.72),None,(0,s*.16,0));sel([e],e);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);paint(e.data,wh);e.data.materials.append(FM)
    g=e.vertex_groups.new(name='d')
    for v in e.data.vertices:g.add([v.index],1.0 if v.co.y>-.04 or (v.co.x/.13)**2+(v.co.z/.55)**2>1 else 0.0,'REPLACE')
    fur(e,2200,.06,14,dens='d');sph('i',(s*.3,-.045,1.25),(.125,.075,.56),pk,(0,s*.16,0))
h=sph('h',(0,0,.0),(.8,.7,.68));sel([h],h);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);furry(h,6000,.07)
crop(0,.9,2.2,2.4,230,12);shot('p_ears')

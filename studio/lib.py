import bpy,math,random,sys,time
import numpy as np
from mathutils import Vector as V,Matrix,noise
Q=float(sys.argv[2]) if len(sys.argv)>2 else 1;FUR=1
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
def eyemat(iris,ir2):
    m=bpy.data.materials.new('eye');m.use_nodes=True;t=m.node_tree;N=t.nodes;b=next(q for q in N if q.type=='BSDF_PRINCIPLED');b.inputs['Roughness'].default_value=.05;b.inputs['Coat Weight'].default_value=1;b.inputs['Coat Roughness'].default_value=.01
    tc=N.new('ShaderNodeTexCoord');vm=N.new('ShaderNodeVectorMath');vm.operation='DOT_PRODUCT';vm.inputs[1].default_value=(0,-1,0);nn=N.new('ShaderNodeVectorMath');nn.operation='NORMALIZE';r=N.new('ShaderNodeValToRGB');t.links.new(tc.outputs['Object'],nn.inputs[0]);t.links.new(nn.outputs[0],vm.inputs[0]);t.links.new(vm.outputs['Value'],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Base Color'])
    e=r.color_ramp.elements;e[0].position=.0;e[0].color=lin('f4efe9');e[1].position=.70;e[1].color=lin('f7f2ec')
    for p,q in((.715,'2a150c'),(.75,iris),(.83,ir2),(.865,'050305'),(.96,'020102')):
        k=e.new(p);k.color=lin(q)
    return m
hb=mat('hb','4b2817',.55,Sheen_Weight=.3)
def tuft(n,c,r,cnt,L,down,rot=(0,0,0),child=20,k=.0065):
    o=sph(n,c,r,hb,rot,24);sel([o],o);bpy.ops.object.transform_apply(location=False,rotation=True,scale=True);s=fur(o,cnt,L,child,k,1,down,.05,None,.55);return s

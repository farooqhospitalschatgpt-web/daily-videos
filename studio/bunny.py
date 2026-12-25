# python3 bunny.py pashmi|mama Q [test]  -> sp/<p>_*.png   Pashmi (prefix pa) and her Mama (prefix ma)
exec(open('lib.py').read());exec(open('setup.py').read())
import bmesh
from mathutils.bvhtree import BVHTree
MA=sys.argv[1]=='mama';PX='ma' if MA else 'pa';TEST=len(sys.argv)>3
def paint(me,c):
    at=me.color_attributes.new('Col','BYTE_COLOR','CORNER');li=np.zeros(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',li);at.data.foreach_set('color',np.c_[c,np.ones(len(c))].astype(np.float32)[li].ravel());me.color_attributes.active_color=at;me.color_attributes.render_color_index=0
main,light_,pink,patch=[np.array(lin(q)[:3]) for q in(('c9a88a','fff3e2','f4a08f','a97f5e') if MA else ('fff6ee','ffffff','ffb0a8','f3bd8c'))]
def mix(a,b,k):return a*(1-k[:,None])+b*k[:,None]
def coords(me):
    a=np.zeros(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',a);return a.reshape(-1,3)
def base(co):
    nz=np.array([noise.noise(V(p)*2.2) for p in co]);return np.repeat(main[None],len(co),0)*(1+.08*nz[:,None])
def grp(o,n,d):
    g=o.vertex_groups.new(name=n)
    for i,q in enumerate(d):g.add([i],float(q),'REPLACE')
set0=set(bpy.data.objects)
def newobjs():
    global set0
    n=[o for o in bpy.data.objects if o not in set0];set0=set(bpy.data.objects);return n
def furry(o,c,n,L,d=None,l=None):
    paint(o.data,c);o.data.materials.clear();o.data.materials.append(FM)
    if d is not None:grp(o,'d',d)
    if l is not None:grp(o,'l',l)
    fur(o,n,L,16,dens='d' if d is not None else None)
    if l is not None:o.particle_systems[0].vertex_group_length='l'
# BODY: pear shape, round feet, fluffy tail not seen from the front
P=[sph('b',(0,0,.80),(.60,.52,.62)),sph('ch',(0,-.02,1.18),(.44,.38,.36))]
B0=fuse(P,.034,7);co=coords(B0.data);x,y,z=co.T;c=mix(base(co),light_,sm(1.12,.75,np.sqrt((x/.42)**2+((z-.78)/.5)**2))*(y<-.12));furry(B0,c,7500,.085,(z<1.5).astype(float))
for s in(-1,1):
    f=sph('ft',(s*.36,-.30,.17),(.25,.38,.18));sel([f],f);bpy.ops.object.transform_apply(location=True,rotation=False,scale=True);furry(f,base(coords(f.data)),1700,.06)
# neckerchief (Pashmi: teal, Mama: plum shawl)
k=mat('ker','7a3f86' if MA else '12a5a0',.8,Sheen_Weight=.6);A=[2*math.pi*i/60 for i in range(61)]
tube('k1',[(.47*math.cos(a),.42*math.sin(a)-.03,1.40+.03*math.sin(2*a)) for a in A],[.115+.012*math.sin(a*9) for a in A],k,20)
vs=[];n=20
for i in range(n):
    u=i/(n-1);wd=.40*(1-u)+.02
    for j in range(13):
        q=j/6-1;vs.append((q*wd,-.45-.17*math.sin(min(1,u*1.3)*1.6)+.10*q*q*(1-u)+.02*math.sin(q*7+u*3),1.42-.66*u))
mm=bpy.data.meshes.new('kt');mm.from_pydata(vs,[],[(i*13+j,i*13+j+1,(i+1)*13+j+1,(i+1)*13+j) for i in range(n-1) for j in range(12)]);o=obj('kt',mm,k);o.modifiers.new('t','SOLIDIFY').thickness=.05
for xx,zz in((-.13,1.12),(.13,1.12),(0,.94)):sph('dot',(xx,-.635,zz),(.045,.02,.045),mat('dot','fff2cf',.7),seg=16)
BODY=newobjs()
a0=fuse(cap((6,0,1.2),(6,0,.72),.15,.135,10)+[sph('pw',(6,-.02,.64),(.165,.17,.165))],.03,5);furry(a0,base(coords(a0.data)),1700,.065);ARM=newobjs()
# EAR, base at origin of x=9
e=sph('e',(0,0,.72),(.235,.13,.80));sel([e],e);bpy.ops.object.transform_apply(location=True,rotation=False,scale=True);co=coords(e.data);x,y,z=co.T
furry(e,mix(base(co),patch,sm(1.0,1.5,z)*(.75)),2600,.06,np.where((y>-.045)|((x/.165)**2+((z-.72)/.64)**2>1),1.,0.))
inn=sph('in',(0,-.055,.72),(.15,.095,.64),mat('pk','f79a9a',.7,Subsurface_Weight=.4));EH=bpy.data.objects.new('EH',None);col.objects.link(EH);e.parent=EH;inn.parent=EH;EH.location=(9,0,0);EAR=newobjs()
# HEAD
P=[sph('h',(0,0,2.12),(.98,.88,.84)),sph('mz',(0,-.62,1.86),(.40,.36,.28)),sph('c1',(.5,-.42,1.86),(.44,.38,.36)),sph('c2',(-.5,-.42,1.86),(.44,.38,.36))]
Z=fuse(P,.03,7);C0=coords(Z.data);x,y,z=C0.T;c=base(C0);c=mix(c,light_,sm(1.15,.75,np.sqrt((x/.56)**2+((z-1.86)/.40)**2))*(y<-.3))
eyeC=[(s*.42,-.62,2.20) for s in(-1,1)]
if MA:
    for s in(-1,1):c=mix(c,light_,sm(1.15,.75,np.sqrt(((x-s*.42)/.42)**2+((z-2.25)/.45)**2))*(y<-.3)*.75)
else:c=mix(c,patch,sm(1.2,.8,np.sqrt(((x-.44)/.46)**2+((z-2.30)/.50)**2))*(y<-.2)*.9)
for s in(-1,1):c=mix(c,pink,.7*sm(1,.1,np.sqrt(((x-s*.70)/.24)**2+((z-1.84)/.17)**2))*(y<0))
d=np.ones(len(C0))
for q in eyeC:d*=np.linalg.norm(C0-np.array(q),axis=1)>.35
d*=np.linalg.norm((C0-np.array((0,-1.0,1.99)))/np.array((.12,.2,.09)),axis=1)>1
ln=1-.9*sm(1.2,.8,np.sqrt((x/.27)**2+((z-1.72)/.20)**2))*(y<-.4)
furry(Z,c,9500,.08,d,ln)
bv=BVHTree.FromObject(Z,bpy.context.evaluated_depsgraph_get()) if False else BVHTree.FromPolygons([V(p) for p in C0],[tuple(p.vertices) for p in Z.data.polygons])
def fy(xx,zz):
    r=bv.ray_cast(V((xx,-5,zz)),V((0,1,0)));return r[0].y if r[0] else -.5
EM=eyemat('2b5a86','6fb2e0') if not MA else eyemat('4a2f16','a8743a');hl=mat('hl','ffffff',.3,Emission_Color=(1,1,1,1),Emission_Strength=2.2);HL=[];LID={1:[],2:[]};lm=mat('lid','e8cdb2' if MA else 'fbe3d6',.6,Subsurface_Weight=.2);dk=mat('dk','3a1a1c',.5)
for s,q in zip((-1,1),eyeC):
    o=sph('eye',q,.315,EM,seg=64);o.rotation_euler=(-.02,0,-s*.05);HL+=[sph('hl',(q[0]-.095,q[1]-.29,q[2]+.12),(.05,.018,.055),hl),sph('hl',(q[0]+.10,q[1]-.305,q[2]-.085),(.024,.01,.026),hl)]
    for kk,h in((1,.11),(2,-.97)):
        l=sph('lid',q,.345,lm,seg=64);b=bmesh.new();b.from_mesh(l.data);bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(0,0,h),plane_no=(0,-.05,1),clear_inner=True);b.to_mesh(l.data);b.free();LID[kk].append(l)
        if kk==2:LID[2].append(tube('lash',[(q[0]+.26*a,q[1]-.352*math.sqrt(max(0,1-.25-.5*a*a)),q[2]-.175+.05*a*a) for a in np.linspace(-1,1,15)],[.013]*15,dk,8))
    if MA:
        for a in(.55,.78,1.0):tube('ls',[(q[0]+s*.33*math.cos(a*.9),q[1]-.12,q[2]+.33*math.sin(a*.9)),(q[0]+s*.45*math.cos(a*.9),q[1]-.17,q[2]+.43*math.sin(a*.9))],[.016,.004],dk,8)
    tube('br',[(s*(.30+.09*j),-.72+.03*j,2.60+.035*math.sin(j*.8)) for j in range(4)],[.012,.02,.02,.010],mat('brw','8b6448' if MA else 'd9a37a',.8),8)
sph('nose',(0,fy(0,1.98)-.02,1.985),(.095,.07,.066),mat('nose','ee7f8b',.3,Coat_Weight=.6))
fu=sph('tf',(0,-.35,2.86),(.2,.17,.1));sel([fu],fu);bpy.ops.object.transform_apply(location=True,rotation=False,scale=True);paint(fu.data,np.repeat((patch if MA else light_)[None],len(fu.data.vertices),0));fu.data.materials.append(FM);t=fur(fu,420,.2,18,.0055,1,-.004,.05,None,.5)
md=mat('md','6a1826',.4);tg=mat('tg','ee7083',.35);te=mat('te','fffaf4',.3,Coat_Weight=.4);MO={0:[],1:[],2:[],3:[]};ZM=1.80
pi_=math.pi
MO[0].append(tube('sm',[(a*.19,fy(a*.19,ZM-.055*math.sin(min(1,abs(a))*pi_)+.03*a*a)-.045,ZM-.055*math.sin(min(1,abs(a))*pi_)+.03*a*a) for a in np.linspace(-1,1,25)],[.006+.012*math.cos(a*1.4) for a in np.linspace(-1,1,25)],dk,10))
tube('ph',[(0,fy(0,z_)-.045,z_) for z_ in(1.925,1.87,1.81)],[.012]*3,dk,8)
def grid(fn,mt,off,k):
    n,m=24,10;vs=[]
    for j in range(m+1):
        for i in range(n+1):
            a=i/n*2-1;x2,z2=fn(a,j/m);vs.append((x2,fy(x2,z2)-off,z2))
    me=bpy.data.meshes.new('mo');me.from_pydata(vs,[],[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(m) for i in range(n)]);MO[k].append(obj('mo',me,mt))
for k_,(w,h) in {1:(.135,.075),2:(.165,.16),3:(.19,.25)}.items():
    top=lambda a:ZM+.035*a*a
    grid(lambda a,u:(w*a,top(a)-u*h*math.sqrt(max(0,1-a*a))),md,.035,k_)
    grid(lambda a,u:(w*.62*a,top(a*.62)-h*math.sqrt(max(0,1-(a*.62)**2))+.006+u*.42*h*math.sqrt(max(0,1-a*a))),tg,.045,k_)
    if k_>1:
        for s in(-1,1):grid(lambda a,u:(s*.034+.031*a,ZM-u*(.062+.0*a)*(1-.25*a*a*u)),te,.055,k_)
if MA:  # flower beside the ear
    for a in range(6):
        q=a*2*math.pi/6;sph('pf',(-.62+.12*math.cos(q),-.50,2.72+.12*math.sin(q)),(.085,.04,.085),mat('pf','ff8fb5',.5,Subsurface_Weight=.2),seg=20)
    sph('pf',(-.62,-.55,2.72),(.07,.05,.07),mat('py','ffb81c',.6),seg=20)
HEAD=newobjs();H=bpy.data.objects.new('H',None);col.objects.link(H)
for o in HEAD:o.parent=H
def lids(k):
    for q,os in LID.items():
        for o in os:o.hide_render=q!=k
    for o in HL:o.hide_render=k>0
def mouth(k):
    for q,os in MO.items():
        for o in os:o.hide_render=q!=k
ALL=BODY+ARM+EAR+HEAD
def only(os):
    for o in ALL:o.hide_render=o not in os
PP=260
if not TEST or 'b' in sys.argv[3]:
    only(BODY);crop(0,.85,1.8,2.0,PP,24);shot(PX+'_body')
    only(ARM);crop(6,.85,.8,1.2,PP,24);shot(PX+'_arm')
    only(EAR);crop(9,.75,1.2,1.9,PP,24)
    for a in((0,25,50,75) if not TEST else (0,)):EH.rotation_euler=(0,0,math.radians(a));shot(f'{PX}_ear{a}')
only(HEAD);cam=crop(0,2.15,2.8,2.2,PP,22);R_=S.render
def border(x0,x1,z0,z1):R_.use_border=True;R_.use_crop_to_border=False;R_.border_min_x=x0/2.8+.5;R_.border_max_x=x1/2.8+.5;R_.border_min_y=(z0-1.05)/2.2;R_.border_max_y=(z1-1.05)/2.2
for a in((-16,0,16) if not TEST else (0,)):
    H.rotation_euler=(0,0,math.radians(a));sh=.9*math.sin(math.radians(a));R_.use_border=False;lids(0);mouth(0);shot(f'{PX}_h{a}_m0')
    for m in((1,2,3) if not TEST else(3,)):mouth(m);border(sh-.5,sh+.5,1.3,2.1);shot(f'{PX}_h{a}_m{m}')
    mouth(0)
    for k_ in((1,2) if not TEST else(2,)):lids(k_);border(sh-.95,sh+.95,1.75,2.7);shot(f'{PX}_h{a}_e{k_}')

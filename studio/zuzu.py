exec(open('lib.py').read());exec(open('setup.py').read())
sfx=None
def vis(os,cam):
    for o in os:o.visible_camera=cam
def paint(me,c):
    at=me.color_attributes.new('Col','BYTE_COLOR','CORNER');li=np.zeros(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',li);at.data.foreach_set('color',np.c_[c,np.ones(len(c))].astype(np.float32)[li].ravel());me.color_attributes.active_color=at;me.color_attributes.render_color_index=0
tan,cream,pink,dark=[np.array(lin(q)[:3]) for q in('e39a55','fff0d6','f2917c','4a0f1c')]
def mix(a,b,k):return a*(1-k[:,None])+b*k[:,None]
def coords(me):
    a=np.zeros(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',a);return a.reshape(-1,3)
def base(co):
    nz=np.array([noise.noise(V(p)*2.2) for p in co]);return np.repeat(tan[None],len(co),0)*(1+.2*nz[:,None])
def groups(o,**k):
    for n,d in k.items():
        g=o.vertex_groups.get(n) or o.vertex_groups.new(name=n)
        for i,q in enumerate(d):g.add([i],float(q),'REPLACE')
hoof=mat('hoof','3b2327',.35,Coat_Weight=.4)
set0=set(bpy.data.objects)
def newobjs():
    global set0
    n=[o for o in bpy.data.objects if o not in set0];set0=set(bpy.data.objects);return n
# BODY
P=[sph('b',(0,0,1.15),(.62,.52,.74)),sph('ch',(0,-.02,1.62),(.5,.42,.4)),sph('nk',(0,0,1.95),(.36,.34,.35)),sph('tl',(-.15,.58,1.05),(.13,.25,.13))]
for s in(-1,1):P+=cap((s*.3,-.02,.75),(s*.32,-.03,.12),.25,.2)
B0=fuse(P,.034,7);me=B0.data;co=coords(me);x,y,z=co.T;c=mix(base(co),cream,sm(1.12,.8,np.sqrt((x/.43)**2+((z-1.12)/.62)**2))*(y<-.12));paint(me,c)
groups(B0,d=((z<1.76)).astype(float));me.materials.clear();me.materials.append(FM);fur(B0,9000,.085,16,dens='d')
for s in(-1,1):sph('hf',(s*.33,-.09,.09),(.25,.3,.13),hoof)
exec(open('part_scarf.py').read())
BODY=newobjs()
# ARMS: upper + fore, hanging straight down from pivot, centred at x=6/9
def seg(n,X,a,b,r1,r2,hand):
    o=fuse(cap((X,0,a),(X,0,b),r1,r2,12),.03,5);paint(o.data,base(coords(o.data)));o.data.materials.clear();o.data.materials.append(FM);groups(o,d=np.ones(len(o.data.vertices)));fur(o,1900,.075,16,dens='d')
    if hand:sph('hd',(X,-.03,b-.1),(.175,.18,.19),hoof)
    return newobjs()
UP=seg('up',6,2,1.5,.2,.165,False);FO=seg('fo',9,2,1.52,.165,.145,True)
# HEAD, pivot at origin z axis
H=bpy.data.objects.new('H',None);col.objects.link(H);newobjs()
P=[sph('h',(0,0,2.78),(1.06,.93,.92)),sph('mz',(0,-.66,2.43),(.58,.5,.38)),sph('ck1',(.45,-.5,2.45),(.44,.38,.38)),sph('ck2',(-.45,-.5,2.45),(.44,.38,.38))]
Z=fuse(P,.03,7);me=Z.data;C0=coords(me).copy();x,y,z=C0.T
c=base(C0);fm=sm(1.15,.8,np.sqrt((x/.64)**2+((z-2.42)/.45)**2))*(y<-.3);c=mix(c,cream,fm)
for s in(-1,1):
    c=mix(c,cream,sm(1.15,.75,np.sqrt(((x-s*.42)/.44)**2+((z-2.92)/.48)**2))*(y<-.3)*.8);c=mix(c,pink,.6*sm(1,.1,np.sqrt(((x-s*.74)/.25)**2+((z-2.47)/.18)**2))*(y<0))
paint(me,c);eyeC=[(s*.41,-.64,2.88) for s in(-1,1)]
d=np.ones(len(C0))
for e in eyeC:d*=(np.linalg.norm(C0-np.array(e),axis=1)>.37)
d*=(np.linalg.norm((C0-np.array((0,-1.13,2.62)))/np.array((.18,.2,.13)),axis=1)>1)
me.materials.clear();me.materials.append(FM);me.materials.append(mat('mouth','5a1220',.4))
TG=sph('tongue',(0,0,0),1,mat('tg','ec6076',.3,Subsurface_Weight=.3))
TE=sph('teeth',(0,0,0),1,mat('te','fffaf2',.25,Coat_Weight=.5))
def mouth(open_,w=.36):
    """smile mouth; open_ 0..1"""
    zc=2.33+.62*x**2*(.36/w)**1;hh=np.clip(1-(x/w)**2,0,1);dep=.035+.29*open_
    up=sm(-.012,.014,zc-z);lo=sm(-.012,.014,z-(zc-dep*np.sqrt(hh)));mo=sm(0,.05,hh)*up*lo*(y<-.55)
    co=C0.copy();jaw=sm(2.36,2.16,z)*sm(-.35,-.8,y)*sm(.62,.2,abs(x));co[:,2]-=jaw*.10*open_;co[:,1]+=mo*(.10+.26*open_)
    me.vertices.foreach_set('co',co.ravel());near=np.clip(sm(.0,.03,hh)*sm(-.05,-.02,zc-z)*sm(-.045,-.015,z-(zc-dep*np.sqrt(hh)))*(y<-.55)*1.0,0,1)
    groups(Z,d=d,l=1-near)
    for p in me.polygons:p.material_index=1 if min(mo[v] for v in p.vertices)>.3 else 0
    TG.scale=(w*.58,.17,.02+.11*open_);TG.location=(0,-.84,2.33-dep+.035-.05*open_);TG.hide_render=open_<.15
    TE.scale=(w*.62,.06,.05*min(1,open_*2));TE.location=(0,-.90,2.335);TE.hide_render=open_<.3
    me.update()
mouth(0);f=fur(Z,11000,.08,16,dens='d');Z.particle_systems[0].vertex_group_length='l'
pinkm=mat('ear','f3a08f',.7,Subsurface_Weight=.4)
for s in(-1,1):
    e=sph('ear',(s*1.33,.0,2.74),(.44,.11,.225),None,(0,s*.38,s*-.12));sel([e],e);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);paint(e.data,np.repeat(tan[None],len(e.data.vertices),0));e.data.materials.append(FM);ec=coords(e.data)
    groups(e,d=((ec[:,1]>-.045)|((ec[:,0]/.33)**2+(ec[:,2]/.15)**2>1)).astype(float));fur(e,1800,.065,14,dens='d');sph('in',(s*1.31,-.045,2.73),(.35,.085,.155),pinkm,(0,s*.38,s*-.12))
sph('nose',(0,-1.13,2.63),(.15,.1,.105),mat('nose','3a1f22',.22,Coat_Weight=.8))
EM=eyemat('4a2410','b56a24');lidm=mat('lid','eeb06c',.6,Subsurface_Weight=.2);LID={0:[],1:[],2:[]}
import bmesh
for s,e in zip((-1,1),eyeC):
    o=sph('eye',e,.335,EM,seg=64);o.rotation_euler=(-.02,0,-s*.05)
    hl=mat('hl','ffffff',.3,Emission_Color=(1,1,1,1),Emission_Strength=2.2);sph('hl',(e[0]-.10,e[1]-.31,e[2]+.13),(.05,.018,.055),hl);sph('hl',(e[0]+.11,e[1]-.325,e[2]-.09),(.024,.01,.026),hl)
    for k,(h,n) in enumerate(((.90,-.1),(.12,-.12),(-.52,-.0))):
        l=sph('lid',e,.372 if k else .36,lidm,seg=64);b=bmesh.new();b.from_mesh(l.data);bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(0,0,h),plane_no=(0,n,1),clear_inner=True);b.to_mesh(l.data);b.free();q=l.modifiers.new('t','SOLIDIFY');q.thickness=.06;LID[k].append(l)
        if k==2:
            A=np.linspace(-1,1,15);LID[k].append(tube('lash',[(e[0]+.27*a,e[1]-.372*math.sqrt(max(0,1-.27-.5*a*a)) -.0,e[2]-.19+.05*a*a) for a in A],[.013]*15,hb,8))
for s in(-1,1):t=tuft('brow',(s*.43,-.70,3.40),(.15,.05,.026),170,.05,0,(0,s*.22,0),14,.005)
t=tuft('tuft',(0,-.40,3.58),(.24,.2,.12),420,.3,-.004);t.normal_factor=.02;t.object_align_factor=(0,-.018,-.004)
t=tuft('beard',(0,-.80,2.01),(.10,.07,.06),170,.2,-.05);t.object_align_factor=(0,-.006,-.04);BE=[o for o in bpy.data.objects if o.name.startswith('beard')][0]
exec(open('part_horn.py').read().replace("(1-u)**.75","(1-u)**.8").replace(".21*",".22*"))
pt=[]
for xx in np.linspace(-.33,.33,25):
    zz=2.315+.62*xx*xx+.0;k=(abs(x-xx)<.035)&(abs(z-zz)<.035)&(y<-.5);pt.append((xx,float(y[k].min())-.045,zz))
yy=np.convolve(np.pad([p[1] for p in pt],3,mode='edge'),np.ones(7)/7,'valid')
SML=tube('sml',[(p[0],q,p[2]) for p,q in zip(pt,yy)],[.010+.012*math.cos(a) for a in np.linspace(-1.5,1.5,25)],mat('smm','4a1a1c',.5),10)
HEAD=newobjs()
for o in HEAD+[Z,TG,TE]:
    if o.parent is None and o is not H:o.parent=H
def lids(k):
    for q,os in LID.items():
        for o in os:o.hide_render=(q!=k)
lids(0)
ALL=set(BODY+HEAD+UP+FO+[Z,TG,TE])
def only(os,shadow=()):
    os=set(os);sh=set(shadow)
    for o in ALL:
        if o.type=='EMPTY' or any(o in v for v in LID.values()):continue
        if o in(TG,TE) and o in os:continue
        o.hide_render=not(o in os or o in sh);o.visible_camera=o in os
part=sys.argv[1];PP=240
if part in('body','all'):
    only(BODY,HEAD);lids(0);crop(0,1.12,2.0,2.5,PP,28);shot('z_body')
    only(UP);crop(6,1.75,.9,1.3,PP,28);
    for q in LID.values():
        for o in q:o.hide_render=True
    TG.hide_render=TE.hide_render=True;shot('z_up');only(FO);crop(9,1.7,.9,1.4,PP,28);shot('z_fo')
if part in('head','test'):
    only(HEAD)
    for o in LID.values():
        for q in o:q.visible_camera=True
    cam=crop(0,3.05,4.0,3.2,PP,22);R_=S.render;W0,H0=R_.resolution_x,R_.resolution_y
    def border(x0,x1,z0,z1):
        R_.use_border=True;R_.use_crop_to_border=False;R_.border_min_x=x0/4+.5;R_.border_max_x=x1/4+.5;R_.border_min_y=(z0-1.45)/3.2;R_.border_max_y=(z1-1.45)/3.2
    yaws=[-24,-16,-8,0,8,16,24] if part=='head' else [0]
    if len(sys.argv)>3:yaws=[int(q) for q in sys.argv[3].split(',')]
    MS=[(0,.36),(.22,.35),(.5,.35),(.8,.36),(.5,.2)]
    for a in yaws:
        H.rotation_euler=(0,0,math.radians(a));sh=.95*math.sin(math.radians(a))
        for i,(o_,w_) in enumerate(MS):
            if part=='test' and i not in(0,3):continue
            mouth(o_,w_);SML.hide_render=i>0;BE.location.z=2.01-.09*o_
            if i==0:
                R_.use_border=False;lids(0);shot(f'h_{a}')
                for k in(1,2):
                    if part=='test' and k==1:continue
                    lids(k)
                    for q in HEAD:
                        if q.name.startswith('hl') and k:q.hide_render=True
                    border(sh-.95,sh+.95,2.4,3.4);shot(f'h_{a}_e{k}')
                lids(0)
                for q in HEAD:
                    if q.name.startswith('hl'):q.hide_render=False
            else:border(sh-.75,sh+.75,1.6,2.75);shot(f'h_{a}_m{i}')

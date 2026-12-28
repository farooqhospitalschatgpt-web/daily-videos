# python3 duck.py laddu Q [test: any of b,h]  -> sp/du_*.png   Laddu the duckling (Episode 5). Pattern: bunny.py
exec(open('lib.py').read());exec(open('setup.py').read())
import bmesh
from mathutils.bvhtree import BVHTree
PX='du';TEST=sys.argv[3] if len(sys.argv)>3 else ''
def paint(me,c):
    at=me.color_attributes.new('Col','BYTE_COLOR','CORNER');li=np.zeros(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',li);at.data.foreach_set('color',np.c_[c,np.ones(len(c))].astype(np.float32)[li].ravel());me.color_attributes.active_color=at;me.color_attributes.render_color_index=0
main,light_,pink=[np.array(lin(q)[:3]) for q in('ffe033','fff4cc','ff9a6a')]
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
def furry(o,c,n,L,d=None):
    paint(o.data,c);o.data.materials.clear();o.data.materials.append(FM)
    if d is not None:grp(o,'d',d)
    fur(o,n,L,16,dens='d' if d is not None else None)
def app(o):sel([o],o);bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);return o
OR=mat('or','ff8a12',.38,Subsurface_Weight=.2,Coat_Weight=.35);OR2=mat('or2','ffa53a',.42,Subsurface_Weight=.25,Coat_Weight=.3)
def foot(c,k,fw,up):
    """webbed foot: three toes with skin between them; c heel, k size, fw toe direction, up normal"""
    fw=V(fw).normalized();up=V(up).normalized();rt=fw.cross(up);c=V(c);P_=lambda u,v,w=0:tuple(c+(rt*u+fw*v+up*w)*k)
    vs=[P_(0,-.05,.0)];n=48
    for i in range(n+1):
        a=(i/n*2-1);th=math.radians(38*a);r=.97-.12*abs(math.sin(math.pi*a))**.8;vs.append(P_(r*math.sin(th),r*math.cos(th)))
    me=bpy.data.meshes.new('web');me.from_pydata(vs,[],[(0,i,i+1) for i in range(1,n+1)]);o=obj('web',me,OR2);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.07*k;m.offset=0
    for a in(-38,0,38):
        th=math.radians(a);tube('toe',[P_(math.sin(th)*q,math.cos(th)*q,.02) for q in np.linspace(0,.95,12)],[k*(.058+.015*math.sin(q*3)) for q in np.linspace(0,1,12)],OR,16);sph('tip',P_(math.sin(th)*.95,math.cos(th)*.95,.02),.082*k,OR,seg=24)
    sph('heel',P_(0,0,.02),.12*k,OR,seg=24)
# BODY
P=[sph('b',(0,.02,.86),(.60,.52,.56)),sph('ch',(0,-.02,1.20),(.44,.38,.36))]
B0=fuse(P,.034,7);co=coords(B0.data);x,y,z=co.T;furry(B0,mix(base(co),light_,sm(1.12,.7,np.sqrt((x/.42)**2+((z-.82)/.46)**2))*(y<-.12)),7500,.095,(z<1.5).astype(float))
for s in(-1,1):
    tube('leg',[(s*.27,-.12,.50),(s*.29,-.20,.30)],[.075,.07],OR,16);foot((s*.29,-.20,.30),.52,(s*.25,-.80,-.55),(0,-.55,.80))
bt=mat('bt','2f7df0',.7,Sheen_Weight=.5);wd=mat('wd','ffffff',.7)
tube('col',[(.45*math.cos(a),.40*math.sin(a)-.03,1.43) for a in [2*math.pi*i/60 for i in range(61)]],[.06]*61,bt,16)
for s in(-1,1):
    vs=[];n=14   # bow wing: a soft fan
    for i in range(n):
        u=i/(n-1);h=.07+.17*u**.8*(1-.12*u)
        for j in range(12):
            q=2*math.pi*j/12;vs.append((s*(.03+.36*u),-.60-.02*u+math.sin(q)*(.05+.05*math.sin(u*3)),1.20+math.cos(q)*h*1.25))
    f=[(i*12+j,i*12+(j+1)%12,(i+1)*12+(j+1)%12,(i+1)*12+j) for i in range(n-1) for j in range(12)]+[tuple((n-1)*12+j for j in range(12))]
    me=bpy.data.meshes.new('bw');me.from_pydata(vs,[],f);obj('bw',me,bt)
    for dx,dz in((.19,.06),(.31,-.09),(.31,.13)):sph('dt',(s*dx,-.70,1.20+dz),(.035,.018,.035),wd,seg=16)
sph('kn',(0,-.64,1.20),(.095,.09,.115),bt,seg=24);BODY=newobjs()
# WING (used as an arm), shoulder at z=1.2, x=0
P=cap((0,0,1.18),(.03,-.02,.80),.13,.17,8)+cap((.03,-.02,.80),(-.02,-.02,.52),.15,.085,6)+cap((.05,-.02,.85),(.13,-.02,.60),.11,.06,6)
a0=fuse(P,.028,5);c=coords(a0.data);furry(a0,mix(base(c),light_,sm(.75,.45,c[:,2])*.5),2000,.075);ARM=newobjs()
# TAIL tuft at x=0 (seen behind the bush)
P=cap((0,0,.0),(.14,0,.5),.32,.22,8)+cap((.14,0,.5),(.50,0,1.0),.19,.06,8)+cap((.05,0,.4),(.12,0,.98),.17,.06,7)+cap((.16,0,.35),(.62,0,.66),.17,.06,7);a0=fuse(P,.03,5);c=coords(a0.data);furry(a0,mix(base(c),light_,sm(.5,1.0,c[:,2])*.6),2600,.11);TAIL=newobjs()
# big webbed foot, seen from the front, for the picture card
foot((0,0,-.5),1.25,(0,0,1),(0,-1,0));tube('lg',[(0,.03,-1.05),(0,.03,-.5)],[.13,.13],OR,20);FOOT=newobjs()
# HEAD
P=[sph('h',(0,0,2.14),(.93,.85,.82)),sph('c1',(.44,-.40,1.92),(.44,.40,.38)),sph('c2',(-.44,-.40,1.92),(.44,.40,.38))]
Z=fuse(P,.03,7);C0=coords(Z.data);x,y,z=C0.T;c=base(C0);c=mix(c,light_,sm(1.2,.7,np.sqrt((x/.60)**2+((z-1.80)/.34)**2))*(y<-.3)*.8)
for s in(-1,1):c=mix(c,pink,.75*sm(1,.1,np.sqrt(((x-s*.68)/.23)**2+((z-1.90)/.17)**2))*(y<0))
eyeC=[(s*.41,-.60,2.30) for s in(-1,1)];d=np.ones(len(C0))
for q in eyeC:d*=np.linalg.norm(C0-np.array(q),axis=1)>.33
d*=np.sqrt((x/.36)**2+((z-1.93)/.13)**2+(y>-.4)*9)>1
furry(Z,c,9500,.09,d)
EM=eyemat('3b2416','7a5228');hl=mat('hl','ffffff',.3,Emission_Color=(1,1,1,1),Emission_Strength=2.2);HL=[];LID={1:[],2:[]};lm=mat('lid','ffdc55',.6,Subsurface_Weight=.2);dk=mat('dk','4a2410',.5)
for s,q in zip((-1,1),eyeC):
    o=sph('eye',q,.295,EM,seg=64);o.rotation_euler=(-.02,0,-s*.05);HL+=[sph('hl',(q[0]-.09,q[1]-.27,q[2]+.11),(.05,.018,.055),hl),sph('hl',(q[0]+.095,q[1]-.285,q[2]-.08),(.024,.01,.026),hl)]
    for kk,h in((1,.11),(2,-.97)):
        l=sph('lid',q,.323,lm,seg=64);b=bmesh.new();b.from_mesh(l.data);bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(0,0,h),plane_no=(0,-.05,1),clear_inner=True);b.to_mesh(l.data);b.free();LID[kk].append(l)
        if kk==2:LID[2].append(tube('lash',[(q[0]+.24*a,q[1]-.33*math.sqrt(max(0,1-.25-.5*a*a)),q[2]-.165+.05*a*a) for a in np.linspace(-1,1,15)],[.013]*15,dk,8))
    tube('br',[(s*(.28+.09*j),-.70+.03*j,2.70+.035*math.sin(j*.8)) for j in range(4)],[.012,.02,.02,.010],mat('brw','d08a12',.8),8)
# three soft curls on top
for a,l in((-.55,.30),(0,.42),(.5,.32)):
    pts=[(math.sin(a)*l*q+.10*math.sin(q*2.6)*(1 if a>=0 else -1),-.20-.05*q,2.90+l*q*math.cos(a)) for q in np.linspace(0,1,12)];t_=tube('cu',pts,[.075*(1-q)**.6+.012 for q in np.linspace(0,1,12)],FM,14);cc=coords(t_.data);furry(t_,base(cc),500,.06)
# beak: upper part fixed, lower part turns down with the mouth
def beak(w,l,h,c,mt,smile):
    o=sph('bk',(0,0,0),(w,l,h),mt,seg=64);app(o)
    for v in o.data.vertices:
        X,Y=v.co.x/w,v.co.y/l;v.co.z+=smile*X*X+.05*max(0,-Y)**2;v.co.x*=1+.10*max(0,-Y)
    for v in o.data.vertices:v.co+=V(c)
    o.data.update();return o
UP=beak(.375,.42,.115,(0,-.90,1.965),OR,.085)
for s in(-1,1):sph('ns',(s*.085,-1.115,2.055),(.026,.03,.016),dk,seg=16)
MO={0:[],1:[],2:[],3:[]};md=mat('md','7a1a24',.4);tg=mat('tg','f27a86',.35)
for k_,an in {0:0,1:13,2:27,3:41}.items():
    lo=beak(.31,.36,.065,(0,-.30,-.03),OR2,.075);g=[lo]
    if k_:g.append(beak(.27,.31,.05,(0,-.30,.022),md,.075));t_=sph('tg',(0,-.36,.05),(.15,.19,.04),tg,seg=32);g.append(app(t_))
    for o in g:
        o.data.transform(Matrix.Rotation(math.radians(an),4,'X'));o.location=(0,-.58,1.885)
    if k_:g.append(sph('in',(0,-.66,1.885-.03*k_),(.27,.12,.03+.04*k_),md,seg=32))
    MO[k_]=g
HEAD=newobjs();H=bpy.data.objects.new('H',None);col.objects.link(H)
for o in HEAD:o.parent=H
def lids(k):
    for q,os in LID.items():
        for o in os:o.hide_render=q!=k
    for o in HL:o.hide_render=k>0
def mouth(k):
    for q,os in MO.items():
        for o in os:o.hide_render=q!=k
ALL=BODY+ARM+TAIL+FOOT+HEAD
def only(os):
    for o in ALL:o.hide_render=o not in os
PP=260
if not TEST or 'b' in TEST:
    only(BODY);crop(0,.85,1.8,2.0,PP,24);shot(PX+'_body')
    only(ARM);crop(0,.85,.8,1.2,PP,24);shot(PX+'_arm')
    only(TAIL);crop(.15,.45,1.5,1.7,PP,24);shot(PX+'_tail')
    only(FOOT);crop(0,0,2.2,2.3,PP,24);shot('p_foot')
only(HEAD);cam=crop(0,2.25,2.8,2.4,PP,22);R_=S.render
def border(x0,x1,z0,z1):R_.use_border=True;R_.use_crop_to_border=False;R_.border_min_x=x0/2.8+.5;R_.border_max_x=x1/2.8+.5;R_.border_min_y=(z0-1.05)/2.4;R_.border_max_y=(z1-1.05)/2.4
for a in((-16,0,16) if not TEST else (0,)):
    H.rotation_euler=(0,0,math.radians(a));sh=.9*math.sin(math.radians(a));R_.use_border=False;lids(0);mouth(0);shot(f'{PX}_h{a}_m0')
    for m in((1,2,3) if not TEST else(3,)):mouth(m);border(sh*1.15-.62,sh*1.15+.62,1.2,2.12);shot(f'{PX}_h{a}_m{m}')
    mouth(0)
    for k_ in((1,2) if not TEST else(2,)):lids(k_);border(sh-.95,sh+.95,1.85,2.8);shot(f'{PX}_h{a}_e{k_}')

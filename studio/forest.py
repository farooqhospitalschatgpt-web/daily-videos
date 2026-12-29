# python3 forest.py owl|squirrel|fawn Q [test: any of b,h,t]  -> sp/ow_*, sq_*, fw_*   Noori, Pista and Boondi (Episode 6). Pattern: duck.py
exec(open('lib.py').read());exec(open('setup.py').read())
import bmesh
from mathutils.bvhtree import BVHTree
WHO=sys.argv[1];PX=dict(owl='ow',squirrel='sq',fawn='fw')[WHO];TEST=sys.argv[3] if len(sys.argv)>3 else ''
def paint(me,c):
    at=me.color_attributes.new('Col','BYTE_COLOR','CORNER');li=np.zeros(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',li);at.data.foreach_set('color',np.c_[c,np.ones(len(c))].astype(np.float32)[li].ravel());me.color_attributes.active_color=at;me.color_attributes.render_color_index=0
main,light_,pink,dark=[np.array(lin(q)[:3]) for q in dict(owl=('b3a6d6','fff3e0','f7a6b4','7f70b0'),squirrel=('e2763a','fff0dc','ff9a84','a94a1c'),fawn=('e8b57a','fff8ec','ffa596','b57a45'))[WHO]]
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

def spots(co,c,L_,r):
    """soft white spots at given centres"""
    for q in L_:c=mix(c,light_,sm(r*1.25,r*.75,np.linalg.norm(co-np.array(q),axis=1)))
    return c
def ap(o,rot=False):sel([o],o);bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);return o
dk=mat('dk','3a1d1c',.5);NECK=dict(owl='19b38a',squirrel='4aa32c',fawn='ffc52e')[WHO]
# ---------- BODY
if WHO=='owl':
    P=[sph('b',(0,.02,.82),(.64,.54,.62)),sph('ch',(0,-.02,1.18),(.50,.42,.38))]
    B0=fuse(P,.034,7);co=coords(B0.data);x,y,z=co.T;c=mix(base(co),light_,sm(1.12,.8,np.sqrt((x/.44)**2+((z-.78)/.50)**2))*(y<-.12))
    for zz,n_ in((1.02,3),(.84,4),(.66,3),(.48,2)):   # rows of small feather marks on the tummy
        for i in range(n_):
            X=(i-(n_-1)/2)*.20;c=mix(c,dark,.75*sm(1.2,.7,np.sqrt(((x-X)/.055)**2+((z-zz+2.2*np.abs(x-X)**1.5)/.045)**2))*(y<-.12))
    furry(B0,c,7500,.075,(z<1.5).astype(float));OR=mat('or','ffa22a',.4,Subsurface_Weight=.2,Coat_Weight=.3)
    for s in(-1,1):
        for a in(-.5,0,.5):tube('toe',[(s*.26,-.30,.20),(s*.26+.14*math.sin(a),-.52,.17),(s*.26+.22*math.sin(a),-.62,.08)],[.075,.075,.055],OR,16);sph('tip',(s*.26+.22*math.sin(a),-.62,.08),.057,OR,seg=20)
else:
    P=[sph('b',(0,0,.80),(.54,.48,.60)),sph('ch',(0,-.02,1.18),(.41,.36,.36))]
    B0=fuse(P,.034,7);co=coords(B0.data);x,y,z=co.T;c=mix(base(co),light_,sm(1.12,.75,np.sqrt((x/.35)**2+((z-.80)/.50)**2))*(y<-.12))
    if WHO=='fawn':c=spots(co,c,[(s*a,b_,z_) for s in(-1,1) for a,b_,z_ in((.40,-.30,1.02),(.45,-.27,.78),(.42,-.30,.54),(.52,-.05,.90))],.085)
    furry(B0,c,7000,.075 if WHO=='squirrel' else .055,(z<1.5).astype(float))
    for s in(-1,1):
        if WHO=='squirrel':f=sph('ft',(s*.32,-.30,.17),(.21,.34,.16));ap(f);furry(f,base(coords(f.data)),1500,.055)
        else:
            l_=fuse(cap((s*.27,-.16,.50),(s*.29,-.24,.24),.18,.135,8),.03,5);furry(l_,base(coords(l_.data)),1200,.05)
            for d_ in(-1,1):sph('hf',(s*.29+d_*.062,-.27,.11),(.080,.14,.115),mat('hoof','5b3524',.35,Coat_Weight=.5),seg=32)
k=mat('ker',NECK,.8,Sheen_Weight=.6);AA=[2*math.pi*i/60 for i in range(61)];wt=mat('wt','fff6dc',.75)
if WHO=='owl':   # knitted scarf ring: mint and cream stripes
    for i in range(20):
        a0,a1=2*math.pi*i/20,2*math.pi*(i+1.12)/20;tube('sc',[(.50*math.cos(a),.43*math.sin(a)-.03,1.40+.02*math.sin(3*a)) for a in np.linspace(a0,a1,8)],[.125]*8,k if i%2 else wt,18)
    for j in range(5):tube('sc',[(.20+.02*j,-.50-.03*j,1.36-.10*j),(.22+.02*j,-.53-.03*j,1.25-.10*j)],[.10,.10],k if j%2 else wt,18)
else:
    tube('k1',[(.45*math.cos(a),.40*math.sin(a)-.03,1.40+.03*math.sin(2*a)) for a in AA],[.10+.010*math.sin(a*9) for a in AA],k,20)
    if WHO=='squirrel':   # leaf-shaped green kerchief
        vs=[];n=20
        for i in range(n):
            u=i/(n-1);wd=.34*math.sin(math.pi*min(1,.28+.72*u))**.8+.01
            for j in range(13):q=j/6-1;vs.append((q*wd,-.45-.16*math.sin(min(1,u*1.3)*1.6)+.10*q*q*(1-u)-.03*(1-abs(q)),1.42-.62*u))
        me=bpy.data.meshes.new('kt');me.from_pydata(vs,[],[(i*13+j,i*13+j+1,(i+1)*13+j+1,(i+1)*13+j) for i in range(n-1) for j in range(12)]);o=obj('kt',me,k);o.modifiers.new('t','SOLIDIFY').thickness=.05
        tube('vein',[(0,-.52-.155*math.sin(min(1,u*1.3)*1.6),1.42-.60*u) for u in np.linspace(.05,1,14)],[.018]*14,mat('vn','bfe88a',.6),10)
    else:   # small golden bell-shaped flower bow
        for s in(-1,1):
            for j,(dx,dz,r) in enumerate(((.17,.06,.14),(.17,-.06,.14),(.28,0,.10))):sph('bw',(s*dx,-.56,1.27+dz),(r,.07,r*.8),k,seg=28)
        sph('kn',(0,-.62,1.27),(.075,.07,.085),wt,seg=24)
BODY=newobjs()
# ---------- ARM / WING, shoulder at z=1.2
if WHO=='owl':P=cap((0,0,1.18),(.05,-.02,.80),.14,.19,8)+cap((.05,-.02,.80),(-.02,-.02,.44),.17,.07,7)+cap((.06,-.02,.80),(.14,-.02,.52),.12,.06,6)
else:P=cap((0,0,1.2),(0,0,.74),.135,.115,10)+([sph('pw',(0,-.02,.66),(.135,.14,.14))] if WHO=='squirrel' else [])
a0=fuse(P,.03,5);c=coords(a0.data);q_=base(c)
if WHO=='owl':q_=mix(q_,dark,sm(.75,.5,c[:,2])*.6)
if WHO=='fawn':q_=spots(c,q_,[(.02,-.14,1.10),(-.05,-.14,.93),(.06,-.13,.82)],.052)
furry(a0,q_,1800,.06 if WHO!='fawn' else .045)
if WHO=='fawn':
    for d_ in(-1,1):sph('hf',(d_*.055,-.02,.64),(.072,.12,.10),mat('hoof2','5b3524',.35,Coat_Weight=.5),seg=32)
ARM=newobjs();TAIL=[]
if WHO=='squirrel':   # big curled tail, root at x=0 z=0
    pts=[V((0,.0,0)),V((.45,0,.10)),V((.78,0,.55)),V((.80,0,1.10)),V((.62,0,1.62)),V((.80,0,1.98)),V((1.12,0,1.95))];P=[]
    def cr(i,u):p=[pts[max(0,min(len(pts)-1,i+j))] for j in(-1,0,1,2)];return .5*((2*p[1])+(p[2]-p[0])*u+(2*p[0]-5*p[1]+4*p[2]-p[3])*u*u+(3*p[1]-p[0]-3*p[2]+p[3])*u**3)
    for i in range(6):
        for u in np.linspace(0,1,7)[:-1]:w=(i+u)/6;P.append(sph('t',tuple(cr(i,u)),.14+.27*math.sin(math.pi*min(1,w**.9*.93))**.9,seg=20))
    a0=fuse(P,.04,6);c=coords(a0.data);furry(a0,mix(base(c),light_,sm(1.45,2.2,c[:,2])*.8),7000,.17);TAIL=newobjs()
# ---------- HEAD
if WHO=='owl':P=[sph('h',(0,0,2.18),(1.02,.86,.86)),sph('d1',(.42,-.42,2.20),(.48,.36,.50)),sph('d2',(-.42,-.42,2.20),(.48,.36,.50))]+[q for s in(-1,1) for q in cap((s*.58,-.10,2.74),(s*.84,-.12,3.12),.25,.09,8)]
if WHO=='squirrel':P=[sph('h',(0,0,2.16),(.88,.82,.80)),sph('mz',(0,-.62,1.88),(.36,.34,.26)),sph('c1',(.48,-.42,1.90),(.42,.38,.35)),sph('c2',(-.48,-.42,1.90),(.42,.38,.35))]+[q for s in(-1,1) for q in cap((s*.56,.02,2.66),(s*.72,.02,3.14),.25,.08,8)]
if WHO=='fawn':P=[sph('h',(0,0,2.24),(.80,.76,.80)),sph('mz',(0,-.66,1.86),(.36,.44,.29)),sph('c1',(.34,-.36,1.98),(.44,.40,.38)),sph('c2',(-.34,-.36,1.98),(.44,.40,.38))]
Z=fuse(P,.03,7);C0=coords(Z.data);x,y,z=C0.T;c=base(C0)
eyeC=[(s*.41,-.60,2.30) for s in(-1,1)]
if WHO=='fawn':eyeC=[(s*.42,-.53,2.34) for s in(-1,1)]
if WHO=='owl':
    eyeC=[(s*.42,-.62,2.30) for s in(-1,1)]
    for s in(-1,1):
        r_=np.sqrt(((x-s*.42)/.50)**2+((z-2.20)/.54)**2);c=mix(c,dark,sm(1.22,1.10,r_)*sm(.92,1.02,r_)*(y<-.2)*.8);c=mix(c,light_,sm(1.05,.95,r_)*(y<-.2))
        c=mix(c,dark,sm(2.90,3.08,z)*(x*s>0)*.9)
else:
    c=mix(c,light_,sm(1.15,.75,np.sqrt((x/.52)**2+((z-1.84)/.36)**2))*(y<-.3))
    for s in(-1,1):c=mix(c,light_,sm(1.15,.75,np.sqrt(((x-s*.42)/.42)**2+((z-2.32)/.44)**2))*(y<-.3)*.65)
    if WHO=='squirrel':
        for s in(-1,1):c=mix(c,pink*.8+light_*.2,sm(1.1,.7,np.sqrt(((x-s*.64)/.12)**2+((z-2.88)/.20)**2))*(y<-.02)*.8);c=mix(c,dark,sm(3.02,3.2,z)*.9)
    if WHO=='fawn':
        c=mix(c,dark,sm(.16,.05,np.abs(x))*sm(2.35,2.75,z)*.45);c=spots(C0,c,[(s*a,b_,z_) for s in(-1,1) for a,b_,z_ in((.17,-.52,2.80),(.36,-.40,2.86),(.26,-.22,2.98),(.55,-.18,2.80))],.075)
for s in(-1,1):c=mix(c,pink,.7*sm(1,.1,np.sqrt(((x-s*.70)/.22)**2+((z-1.90)/.16)**2))*(y<0))
d=np.ones(len(C0))
for q in eyeC:d*=np.linalg.norm(C0-np.array(q),axis=1)>.345
bv=BVHTree.FromPolygons([V(p) for p in C0],[tuple(p.vertices) for p in Z.data.polygons])
def fy(xx,zz):
    r=bv.ray_cast(V((xx,-5,zz)),V((0,1,0)));return r[0].y if r[0] else -.5
if WHO=='owl':d*=np.sqrt((x/.17)**2+((z-1.98)/.17)**2+(y>-.4)*9)>1;ln=None
else:d*=np.linalg.norm((C0-np.array((0,fy(0,2.0),2.0)))/np.array((.13,.2,.09)),axis=1)>1;ln=1-.9*sm(1.2,.8,np.sqrt((x/.27)**2+((z-1.74)/.20)**2))*(y<-.4)
furry(Z,c,9500,.08 if WHO!='fawn' else .055,d)
if ln is not None:grp(Z,'l',ln);Z.particle_systems[0].vertex_group_length='l'
EM=dict(owl=lambda:eyemat('e08a10','ffd04a'),squirrel=lambda:eyemat('2f5a2a','7fbf4a'),fawn=lambda:eyemat('4a2a16','a56a38'))[WHO]();hl=mat('hl','ffffff',.3,Emission_Color=(1,1,1,1),Emission_Strength=2.2);HL=[];LID={1:[],2:[]};lm=mat('lid',dict(owl='d9cdf0',squirrel='f3b585',fawn='f0cfa2')[WHO],.6,Subsurface_Weight=.2);ER=.315 if WHO=='owl' else .305
for s,q in zip((-1,1),eyeC):
    o=sph('eye',q,ER,EM,seg=64);o.rotation_euler=(-.02,0,-s*.05);HL+=[sph('hl',(q[0]-.095,q[1]-ER+.025,q[2]+.12),(.05,.018,.055),hl),sph('hl',(q[0]+.10,q[1]-ER+.01,q[2]-.085),(.024,.01,.026),hl)]
    for kk,h in((1,.11),(2,-.97)):
        l=sph('lid',q,ER+.03,lm,seg=64);b=bmesh.new();b.from_mesh(l.data);bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(0,0,h),plane_no=(0,-.05,1),clear_inner=True);b.to_mesh(l.data);b.free();LID[kk].append(l)
        if kk==2:LID[2].append(tube('lash',[(q[0]+.25*a,q[1]-(ER+.037)*math.sqrt(max(0,1-.25-.5*a*a)),q[2]-.17+.05*a*a) for a in np.linspace(-1,1,15)],[.013]*15,dk,8))
    if WHO=='fawn':
        for a in(.35,.60,.85):tube('ls',[(q[0]+s*.32*math.cos(a),q[1]-.10,q[2]+.32*math.sin(a)),(q[0]+s*.44*math.cos(a),q[1]-.15,q[2]+.42*math.sin(a))],[.016,.004],dk,8)
    if WHO!='owl':tube('br',[(s*(.29+.09*j),q[1]-.10+.03*j,2.70+.035*math.sin(j*.8)) for j in range(4)],[.012,.02,.02,.010],mat('brw','8a4a26',.8),8)
MO={0:[],1:[],2:[],3:[]};md=mat('md','6a1826',.4);tg=mat('tg','ee7083',.35);te=mat('te','fffaf4',.3,Coat_Weight=.4)
if WHO=='owl':
    BK=mat('bk','ffb02e',.35,Subsurface_Weight=.2,Coat_Weight=.4);BK2=mat('bk2','f09018',.4)
    def beak(w,l,h,m):   # rounded beak that points down
        o=sph('bk',(0,0,0),(w,l,h),m,seg=48);ap(o)
        for v in o.data.vertices:
            u=max(0,-v.co.z/h);v.co.x*=1-.55*u;v.co.y+=-.05*u
        o.data.update();return o
    beak(.155,.17,.20,BK).location=(0,-.86,2.02)
    for k_,(h,w) in {0:(0,0),1:(.05,.09),2:(.10,.12),3:(.16,.14)}.items():
        lo=beak(.105,.11,.10,BK2);lo.location=(0,-.84,1.90-h*1.15);MO[k_].append(lo)
        if k_:MO[k_].append(sph('in',(0,-.82,1.90-h*.55),(w,.09,.05+h*.62),md,seg=32));MO[k_].append(sph('tg',(0,-.875,1.885-h*.85),(w*.6,.05,.03+h*.2),tg,seg=24))
else:
    sph('nose',(0,fy(0,2.0)-.02,2.005),(.10,.07,.07) if WHO=='squirrel' else (.135,.08,.088),mat('nose','8a3f3a' if WHO=='squirrel' else '4a2a2a',.25,Coat_Weight=.7));ZM=1.81;pi_=math.pi
    MO[0].append(tube('sm',[(a*.19,fy(a*.19,ZM-.055*math.sin(min(1,abs(a))*pi_)+.03*a*a)-.045,ZM-.055*math.sin(min(1,abs(a))*pi_)+.03*a*a) for a in np.linspace(-1,1,25)],[.006+.012*math.cos(a*1.4) for a in np.linspace(-1,1,25)],dk,10));tube('ph',[(0,fy(0,z_)-.045,z_) for z_ in(1.935,1.88,1.82)],[.012]*3,dk,8)
    def grid(fn,mt,off,k):
        n,m=24,10;vs=[]
        for j in range(m+1):
            for i in range(n+1):a=i/n*2-1;x2,z2=fn(a,j/m);vs.append((x2,fy(x2,z2)-off,z2))
        me=bpy.data.meshes.new('mo');me.from_pydata(vs,[],[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(m) for i in range(n)]);MO[k].append(obj('mo',me,mt))
    for k_,(w,h) in {1:(.125,.07),2:(.155,.145),3:(.175,.22)}.items():
        top=lambda a:ZM+.035*a*a
        grid(lambda a,u:(w*a,top(a)-u*h*math.sqrt(max(0,1-a*a))),md,.035,k_);grid(lambda a,u:(w*.62*a,top(a*.62)-h*math.sqrt(max(0,1-(a*.62)**2))+.006+u*.42*h*math.sqrt(max(0,1-a*a))),tg,.045,k_)
        if k_>1 and WHO=='squirrel':
            for s in(-1,1):grid(lambda a,u:(s*.030+.027*a,ZM-u*.058*(1-.25*a*a*u)),te,.055,k_)
if WHO=='squirrel':   # acorn cap worn as a hat
    cm=mat('cap','8f5a2b',.7);o=sph('hat',(0,-.02,2.86),(.47,.43,.30),cm,(-.08,0,0),64)
    for r_ in range(6):
        ph=.15+r_*.24;m_=max(6,int(26*math.sin(min(1.57,ph+.12))))
        for i in range(m_):
            a=2*math.pi*(i+.5*(r_%2))/m_;sph('sc',(.47*math.sin(ph)*math.cos(a),-.02+.43*math.sin(ph)*math.sin(a),2.86+.30*math.cos(ph)),(.065,.065,.04),mat('cs%d'%(r_%2),('a86c34','c08244')[r_%2],.65) if i==0 else bpy.data.materials['cs%d'%(r_%2)],seg=12)
    tube('stk',[(0,-.02,3.12),(.02,-.02,3.24),(.07,-.02,3.33)],[.05,.045,.05],mat('stk','6d4120',.7),14)
if WHO=='fawn':
    for s in(-1,1):   # big soft ears to the sides
        e=sph('e',(0,0,0),(.42,.10,.225));ap(e);e.data.transform(Matrix.Rotation(-s*.42,4,'Y')@Matrix.Translation((s*.36,0,0)));e.data.transform(Matrix.Translation((s*.62,.02,2.62)));cc=coords(e.data);X,Y_,Z_=cc.T;u=((X-s*.62)*s*math.cos(.42)+(Z_-2.62)*math.sin(.42));w_=(-(X-s*.62)*s*math.sin(.42)+(Z_-2.62)*math.cos(.42));furry(e,mix(base(cc),dark,sm(.58,.80,u)*.6),2400,.05,np.where((Y_>-.035)|(((u-.36)/.30)**2+(w_/.15)**2>1),1.,0.))
        i_=sph('in',(0,-.045,0),(.30,.07,.14),mat('pk','f9b3a0',.7,Subsurface_Weight=.4));ap(i_);i_.data.transform(Matrix.Rotation(-s*.42,4,'Y')@Matrix.Translation((s*.36,0,0)));i_.data.transform(Matrix.Translation((s*.62,.02,2.62)))
    fu=sph('tf',(0,-.28,2.98),(.17,.16,.09));ap(fu);paint(fu.data,np.repeat(dark[None],len(fu.data.vertices),0));fu.data.materials.append(FM);fur(fu,380,.17,18,.0055,1,-.004,.05,None,.5)
HEAD=newobjs();H=bpy.data.objects.new('H',None);col.objects.link(H)
for o in HEAD:o.parent=H
def lids(k):
    for q,os in LID.items():
        for o in os:o.hide_render=q!=k
    for o in HL:o.hide_render=k>0
def mouth(k):
    for q,os in MO.items():
        for o in os:o.hide_render=q!=k
ALL=BODY+ARM+TAIL+HEAD
def only(os):
    for o in ALL:o.hide_render=o not in os
PP=260
if not TEST or 'b' in TEST:
    only(BODY);crop(0,.85,1.8,2.0,PP,24);shot(PX+'_body')
    only(ARM);crop(0,.85,.8,1.2,PP,24);shot(PX+'_arm')
    if TAIL:only(TAIL);crop(.55,1.0,2.1,3.0,PP,24);shot(PX+'_tail')
only(HEAD);cam=crop(0,2.25,2.8,2.4,PP,22);R_=S.render
def border(x0,x1,z0,z1):R_.use_border=True;R_.use_crop_to_border=False;R_.border_min_x=x0/2.8+.5;R_.border_max_x=x1/2.8+.5;R_.border_min_y=(z0-1.05)/2.4;R_.border_max_y=(z1-1.05)/2.4
for a in((-16,0,16) if not TEST else (0,)):
    H.rotation_euler=(0,0,math.radians(a));sh=.9*math.sin(math.radians(a));R_.use_border=False;lids(0);mouth(0);shot(f'{PX}_h{a}_m0')
    for m in((1,2,3) if not TEST else(3,)):mouth(m);border(sh*1.15-.62,sh*1.15+.62,1.2,2.12);shot(f'{PX}_h{a}_m{m}')
    mouth(0)
    for k_ in((1,2) if not TEST else(2,)):lids(k_);border(sh-.95,sh+.95,1.85,2.8);shot(f'{PX}_h{a}_e{k_}')

if WHO=='owl' and (not TEST or 't' in TEST):   # the head turns all the way to the back
    R_.use_border=False;lids(0);mouth(0)
    for a in(range(15,181,15) if not TEST else(105,180)):H.rotation_euler=(0,0,math.radians(a));shot(f'ow_t{a}')

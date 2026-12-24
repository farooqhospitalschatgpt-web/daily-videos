exec(open('lib.py').read());exec(open('setup.py').read())
import bmesh
def aim(o,tx,tz):o.rotation_euler=(tz,0,tx)
s0=open('z.py').read();src=s0[s0.index("J=bpy.data.objects.new('J'"):s0.index("L=bpy.data.lights.new('jl'")]
exec(src.replace("J.location=(-1.32,-.9,4.22);J.scale=(.5,)*3;J.rotation_euler=(0,.12,.22)","").replace("A=np.linspace(-1,1,17);jp(tube('sm'","A=np.linspace(-1,1,17);SM=jp(tube('sm'").replace("Emission_Strength=7","Emission_Strength=1.6").replace("'ffe25a'","'ffc21a'").replace("lin('ffd42e')","lin('ffb300')").replace("JE=eyemat('0f5148','35c49a')","JE=eyemat('0b4a40','2fbd92')"))
hl=mat('hl','ffffff',.3,Emission_Color=(1,1,1,1),Emission_Strength=2.2);HL=[]
LID={0:[],1:[],2:[]};lm=mat('lm','7f95f5',.45,Subsurface_Weight=.3);dkk=mat('dl','1c1240',.5)
for s in(-1,1):
    e=(s*.32,-.58,.34);HL+=[jp(sph('hl',(e[0]-.09,e[1]-.275,e[2]+.11),(.045,.016,.05),hl)),jp(sph('hl',(e[0]+.09,e[1]-.285,e[2]-.08),(.022,.01,.024),hl))]
    for k,h in((1,.1),(2,-.5)):
        l=jp(sph('lid',e,.318,lm,seg=64));b=bmesh.new();b.from_mesh(l.data);bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(0,0,h),plane_no=(0,-.05,1),clear_inner=True);b.to_mesh(l.data);b.free();LID[k].append(l)
        if k==2:
            A=np.linspace(-1,1,15);LID[k].append(jp(tube('lash',[(e[0]+.23*a,e[1]-.322*math.sqrt(1-.25-.5*a*a),e[2]-.16+.05*a*a) for a in A],[.013]*15,dkk,8)))
def lids(k):
    for q,os in LID.items():
        for o in os:o.hide_render=q!=k
    for o in HL:o.hide_render=k>0
# open mouths: D-shaped dark cavity decal following the face, with tongue
md=mat('md','5a1220',.4);tg=mat('tg','ec6076',.35);MO={}
def facey(xx,zz):
    q=1-(xx/.7)**2-((zz-.18)/.56)**2;return -.2-.6*math.sqrt(max(0,q))
def dmouth(k,w,d):
    vs=[];fs=[];n=24;m=10;os=[]
    def grid(fn,mt,off):
        vs=[];
        for j in range(m+1):
            for i in range(n+1):
                a=i/n*2-1;x=w*a;top=.0+.06*a*a;x2,z2=fn(a,j/m,x,top);vs.append((x2,facey(x2,z2)-off,z2))
        me=bpy.data.meshes.new('mo');me.from_pydata(vs,[],[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(m) for i in range(n)]);os.append(jp(obj('mo',me,mt)))
    grid(lambda a,u,x,top:(x,top-u*d*math.sqrt(max(0,1-a*a))),md,.012)
    grid(lambda a,u,x,top:(x*.62,top-d*math.sqrt(max(0,1-(a*.62)**2))+u*.42*d*math.sqrt(max(0,1-a*a))+.006),tg,.02)
    MO[k]=os
dmouth(1,.17,.08);dmouth(2,.19,.17);dmouth(3,.2,.27)
def mouth(k):
    SM.hide_render=k>0
    for q,os in MO.items():
        for o in os:o.hide_render=q!=k
W=[o for o in bpy.data.objects if o.name.split('.')[0] in('w1','w2')]
lids(0);mouth(0);PP=230
for o in W:o.hide_render=True
crop(0,.1,2.3,3.9,PP,12)
for a in(-36,-24,-12,0,12,24,36):
    J.rotation_euler=(0,0,math.radians(a))
    for m in range(4):mouth(m);shot(f'j_{a}_m{m}')
    mouth(0)
    for k in(1,2):lids(k);shot(f'j_{a}_e{k}')
    lids(0)
J.rotation_euler=(0,0,0)
for o in bpy.data.objects:
    if o.type=='MESH':o.hide_render=o not in W
crop(0,0,4.4,2.6,PP,12)
R0=[(o,o.rotation_euler.copy(),o.location.copy()) for o in W]
for i,f in enumerate((-.35,-.12,.12,.35)):
    for o,r,l in R0:
        sg=1 if l.x>0 else -1;q=Matrix.Rotation(-sg*f,4,'Y');o.location=q@l;o.rotation_euler=(r.x,r.y-sg*f,r.z)
    shot(f'jw_{i}')

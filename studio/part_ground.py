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

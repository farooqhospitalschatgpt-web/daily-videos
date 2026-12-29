"""python3 trees.py q [names] : forest set for Episode 6: p_tree (round leafy tree), p_oak (big trunk with a branch on the left for Noori), p_stump (tree stump), p_acorn. compose(): b_forest.png, the forest layer, is put together from p_tree"""
exec(open('lib.py').read());exec(open('setup.py').read())
import cv2
WANT=sys.argv[3].split(',') if len(sys.argv)>3 else ['tree','oak','stump','acorn','forest']
def new():
    global n0;n0=set(bpy.data.objects)
def done():
    for o in set(bpy.data.objects)-n0:o.hide_render=True
def bark(n,a,b):
    m=mat(n,a,.75);nt=m.node_tree;B=next(q for q in nt.nodes if q.type=='BSDF_PRINCIPLED');tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(3.2,3.2,.55);w=nt.nodes.new('ShaderNodeTexNoise');w.inputs['Scale'].default_value=2.6;w.inputs['Detail'].default_value=5;r=nt.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=lin(a);r.color_ramp.elements[1].color=lin(b);r.color_ramp.elements[0].position=.36;r.color_ramp.elements[1].position=.64
    nt.links.new(tc.outputs['Object'],mp.inputs[0]);nt.links.new(mp.outputs[0],w.inputs['Vector']);nt.links.new(w.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],B.inputs['Base Color']);bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.6;bu.inputs['Distance'].default_value=.12;nt.links.new(w.outputs[0],bu.inputs['Height']);nt.links.new(bu.outputs[0],B.inputs['Normal']);return m
BM=bark('bark','6b4428','a87650');dkl=mat('leafb','2c6420',.8)
lf=sph('leaf',(0,0,-40),(1,1,1),None,(0,0,0),16);lf.data.materials.clear();LM=mat('leaf','6fae2c',.5,Subsurface_Weight=.15);nt=LM.node_tree;B=next(q for q in nt.nodes if q.type=='BSDF_PRINCIPLED');oi=nt.nodes.new('ShaderNodeObjectInfo');rr=nt.nodes.new('ShaderNodeValToRGB');rr.color_ramp.elements[0].color=lin('3c8026');rr.color_ramp.elements[1].color=lin('a8d64a');nt.links.new(oi.outputs['Random'],rr.inputs[0]);nt.links.new(rr.outputs[0],B.inputs['Base Color'])
me=bpy.data.meshes.new('lv');me.from_pydata([(0,0,0),(.35,.05,.24),(.75,.0,.22),(1.1,-.05,0),(.75,0,-.22),(.35,.05,-.24)],[],[(0,1,2,3,4,5)]);lf.data=me;me.materials.append(LM)
def leaves(P,cnt,size):
    b=fuse(P,.09,3);b.data.materials.clear();b.data.materials.append(dkl);b.modifiers.new('l','PARTICLE_SYSTEM');s=b.particle_systems[-1].settings;s.type='HAIR';s.use_advanced_hair=True;s.count=cnt;s.hair_length=1;s.render_type='OBJECT';s.instance_object=lf;s.particle_size=size;s.size_random=.5;s.use_rotations=True;s.rotation_mode='NOR';s.rotation_factor_random=.45;s.phase_factor_random=2;return b
def flat(o,m):o.data.materials.clear();o.data.materials.append(m);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
R=random.Random(5)
if 'tree' in WANT:
    new();P=[sph('b',(a,b_,z),r,seg=24) for a,b_,z,r in((0,0,3.6,1.05),(-.95,.1,3.2,.80),(.95,.1,3.25,.82),(-.5,-.2,4.15,.75),(.5,-.1,4.2,.78),(0,-.4,2.95,.75))];leaves(P,6500,.17)
    t=fuse(cap((0,.1,-.1),(0,.1,2.9),.34,.24,14)+cap((0,.05,2.2),(.6,.05,2.9),.15,.12,6),.05,5);flat(t,BM);crop(0,2.4,4.5,5.4,170,14);shot('p_tree');done()
if 'oak' in WANT:
    new();P=cap((0,0,-.05),(.04,0,6.2),.52,.44,22)+cap((-.25,0,2.05),(-1.0,-.05,2.50),.23,.17,9)+cap((-1.0,-.05,2.50),(-1.95,-.05,2.58),.17,.10,10)+cap((-.2,0,4.2),(-1.3,0,5.0),.2,.12,9)
    for a in(-1,-.35,.4,1):P+=cap((a*.3,-.15,.45),(a*.95,-.35-.1*(1-abs(a)),.02),.24,.10,8)
    t=fuse(P,.05,5);flat(t,BM)
    leaves([sph('b',(a,b_,z),r,seg=24) for a,b_,z,r in((-.2,-.1,5.9,.95),(-1.2,-.1,5.75,.80),(-2.0,0,5.5,.60),(1.0,-.1,5.8,.85),(1.6,0,5.4,.6),(-.8,0,6.6,.8),(.5,0,6.7,.85),(1.7,0,6.4,.75),(-2.0,0,6.3,.75),(-.2,0,7.3,.8),(-1.7,0,7.1,.75),(1.4,0,7.2,.75))],11500,.19);leaves([sph('b',(-2.1,-.05,2.62),.27,seg=20),sph('b',(-1.88,-.1,2.42),.18,seg=20)],420,.15)
    leaves([sph('b',(.55,-.35,.12),.22,seg=20),sph('b',(-.62,-.38,.10),.18,seg=20)],420,.12)
    crop(-.35,3.6,4.8,7.5,200,16);shot('p_oak');done()
if 'stump' in WANT:
    new()
    t=tube('s',[(0,0,z) for z in np.linspace(-.05,.92,14)],[.92-.16*math.sin(min(1,(z+.05)*1.6)*1.57) for z in np.linspace(-.05,.92,14)],BM,64)
    for v in t.data.vertices:
        a=math.atan2(v.co.y,v.co.x);k_=1+.035*math.sin(a*7)+.02*math.sin(a*17+1);v.co.x*=k_;v.co.y*=k_
    for a in(-2.7,-2.0,-1.3,-.5):o=tube('r',[(math.cos(a)*r_,math.sin(a)*r_,.30-.32*((r_-.7)/.5)**.7 if r_>.7 else .30) for r_ in np.linspace(.68,1.20,10)],[.17-.09*q for q in np.linspace(0,1,10)],BM,16)
    cs_=('e8b878','d29a58')
    for i,r_ in enumerate((.76,.62,.48,.34,.20,.08)):sph('c',(0,0,.925+.004*i),(r_,r_,.030),mat('c%d'%i,cs_[i%2],.65),seg=64)
    leaves([sph('b',(-.85,-.55,.10),.20,seg=20),sph('b',(.75,-.65,.08),.17,seg=20)],380,.12)
    C=camera((0,-11.0,3.4),(0,0,.50),230*11.4*36/460,620,460,24);shot('p_stump');done()
if 'acorn' in WANT:
    new();sph('n',(0,0,0),(.34,.34,.44),mat('n','c9862f',.3,Coat_Weight=.6));sph('n',(0,0,-.46),(.05,.05,.07),mat('n2','8a5a22',.4));cm=mat('cp','7d4c22',.7);sph('cp',(0,0,.20),(.41,.41,.27),cm)
    for r_ in range(5):
        ph=.25+r_*.27;m_=int(24*math.sin(ph+.1))
        for i in range(m_):a=2*math.pi*(i+.5*(r_%2))/m_;sph('sc',(.41*math.sin(ph)*math.cos(a),.41*math.sin(ph)*math.sin(a),.20+.27*math.cos(ph)),(.06,.06,.04),mat('cs','9a6230',.65) if i==r_==0 else bpy.data.materials['cs'],seg=12)
    tube('st',[(0,0,.44),(.03,0,.56),(.09,0,.64)],[.045,.04,.05],mat('st','5f3a1c',.7),12);crop(0,.08,1.1,1.4,230,30);shot('p_acorn');done()
def compose():
    """three depths of trees, farther = paler, bluer and softer"""
    T_=cv2.imread('sp/p_tree.png',-1).astype(np.float32);T_[...,:3]*=T_[...,3:]/255;k0=1 if T_.shape[1]>600 else 2;W_,H_=1242,2208;out=np.zeros((H_,W_,4),np.float32);R=random.Random(3)
    ROW=[(1290,.62,[-40,150,330,500,680,850,1010,1180],(1.12,1.10,1.0),.42,5),(1345,.86,[30,290,560,800,1070,1260],(1.0,1.03,.97),.22,3),(1400,1.25,[-30,300,1000,1290],(.86,.93,.88),.05,2)]
    for y,s,xs,tint,haze,bl in ROW:
        L_=np.zeros_like(out)
        for i,x in enumerate(xs):
            q=s*R.uniform(.92,1.12)*k0;f=R.choice((-1,1));h,w=T_.shape[:2];M=np.float32([[f*q,0,x-f*q*w/2],[0,q*1.06,y+R.uniform(-15,15)-q*1.06*(h-.3*170/k0)]]);g=cv2.warpAffine(T_,M,(W_,H_),flags=cv2.INTER_AREA);g[...,:3]*=R.uniform(.92,1.08);L_=L_*(1-g[...,3:]/255)+g
        a=L_[...,3:]/255;L_[...,:3]=(L_[...,:3]*np.array(tint))*(1-haze)+np.array((205,225,190))*a*haze;L_=cv2.GaussianBlur(L_,(0,0),bl);out=out*(1-L_[...,3:]/255)+L_
    a=np.maximum(out[...,3:],1e-3)/255;o=out.copy();o[...,:3]=out[...,:3]/a;cv2.imwrite('sp/b_forest.png',o.clip(0,255).astype(np.uint8))
if 'forest' in WANT:compose()

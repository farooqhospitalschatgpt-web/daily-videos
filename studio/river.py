"""python3 river.py q [names] : river set for Episode 8: p_st0..3 (smooth river stones, 3 is a small one), p_rd0..3 (hollow reeds, 0 long .. 3 short), p_spout (big bent leaf that lets drops fall), p_drop (water drop). The water itself is made in ep08.py"""
exec(open('lib.py').read());exec(open('setup.py').read())
WANT=sys.argv[3].split(',') if len(sys.argv)>3 else ['stone','reed','spout','drop']
def new():
    global n0;n0=set(bpy.data.objects)
def done():
    for o in set(bpy.data.objects)-n0:o.hide_render=True
def spotted(n,a,b,sc,rough,bump=.15,st=(1,1,1),**k):
    m=mat(n,a,rough,**k);nt=m.node_tree;B=next(q for q in nt.nodes if q.type=='BSDF_PRINCIPLED');tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=st;w=nt.nodes.new('ShaderNodeTexNoise');w.inputs['Scale'].default_value=sc;w.inputs['Detail'].default_value=5;r=nt.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=lin(a);r.color_ramp.elements[1].color=lin(b);r.color_ramp.elements[0].position=.40;r.color_ramp.elements[1].position=.62
    nt.links.new(tc.outputs['Object'],mp.inputs[0]);nt.links.new(mp.outputs[0],w.inputs['Vector']);nt.links.new(w.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],B.inputs['Base Color']);bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=bump;bu.inputs['Distance'].default_value=.04;nt.links.new(w.outputs[0],bu.inputs['Height']);nt.links.new(bu.outputs[0],B.inputs['Normal']);return m
if 'stone' in WANT:
    for i,(a,b,rx,rz) in enumerate((('6f8fb8','a9c3df',.98,.62),('c98f6a','edc49c',.84,.56),('8f7fc0','c6b8ea',.70,.50),('d9cdb8','fff6e2',.36,.27))):
        new();o=sph('s',(0,0,rz*.62),(1,1,1),spotted('m%d'%i,a,b,2.2,.22,.12,Coat_Weight=.7),seg=96)
        for v in o.data.vertices:
            q=V(v.co);k=1+.10*noise.noise(q*1.1+V((i*7,0,0)));v.co=V((q.x*rx*k,q.y*rx*.75*k,q.z*rz*k))
        camera((0,-11.0,3.2),(0,0,rz*.55),230*11.4*36/340,500,340,30);shot(f'p_st{i}');done()
if 'reed' in WANT:
    gr=spotted('rd','a9b43c','dfca62',1.6,.4,.10,(3,3,.6),Coat_Weight=.3);nd=mat('nd','8a8a2c',.5);hol=mat('hol','2c2410',.9);rim=mat('rm','f3e39a',.5);lf=mat('lf','5fa82c',.5,Subsurface_Weight=.1)
    for i,h in enumerate((3.1,2.45,1.85,1.3)):
        new();r=.20;zz=np.linspace(-.1,h,40);tube('t',[(0,0,z) for z in zz],[r*(1.0-.05*z/h) for z in zz],gr,40)
        for z in np.arange(.55,h-.3,.72):tube('n',[(.0,0,z-.035),(0,0,z),(0,0,z+.035)],[r*.99,r*1.13,r*.99],nd,40)
        q=r*.95;tube('ri',[(q*.90*math.cos(a),q*.90*math.sin(a),h) for a in np.linspace(0,2*math.pi,49)],[.030]*49,rim,12);sph('h',(0,0,h+.004),(q*.86,q*.86,.012),hol,seg=40)
        for s,z,l in((1,h*.40,.95),(-1,h*.62,.75)):   # two thin leaves
            P=[(s*(r*.8+l*u*.75),-.10,z+l*(.95*u-.62*u*u)) for u in np.linspace(0,1,16)];o=tube('l',P,[.085*math.sin(math.pi*min(1,.12+.88*u)**.8)+.004 for u in np.linspace(0,1,16)],lf,12)
            for v in o.data.vertices:v.co.y=-.10+(v.co.y+.10)*.3
        wd,hh=2.0,h+.7;w_,h_=int(wd*170)//2*2,int(hh*170)//2*2;camera((0,-11.0,h+3.0),(0,0,h/2),170*11.6*36/h_,w_,h_,24);shot(f'p_rd{i}');done()
if 'spout' in WANT:   # stem from the lower left, a broad leaf bending down to the right
    new();g1=spotted('g1','4c9a2a','86c83c',1.5,.35,.1,Coat_Weight=.5,Subsurface_Weight=.12);vn=mat('vn','c4e47a',.45);sg=mat('sg','4a8a28',.5)
    c=lambda u:V((-1.0+2.5*u,0,2.05+.75*math.sin(u*2.55)-1.05*u*u))
    tube('st',[(-1.25,.1,-.1),(-1.27,.1,.6),(-1.22,.08,1.2),(-1.12,.04,1.75),c(0)],[.10,.095,.085,.075,.06],sg,20)
    nu,nv=48,17;vs=[];
    for a in range(nu+1):
        u=a/nu;w=.62*math.sin(math.pi*min(1,u**.72))**.8*(1-.15*u)+.004;p=c(u)
        for b_ in range(nv):
            v=b_/(nv-1)*2-1;vs.append((p.x,v*w*.95-.0,p.z+.20*w*abs(v)**1.6-.36*v*w))
    fs=[(a*nv+b_,a*nv+b_+1,(a+1)*nv+b_+1,(a+1)*nv+b_) for a in range(nu) for b_ in range(nv-1)];me=bpy.data.meshes.new('lf');me.from_pydata(vs,[],fs);o=obj('lf',me,g1);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.045
    tube('v',[c(u)+V((0,-.02,.035)) for u in np.linspace(0,.97,30)],[.034*(1-.7*u) for u in np.linspace(0,1,30)],vn,10)
    for s in(-1,1):   # two small leaves at the foot
        for k in(.5,.9):P=[(-1.25+s*l*k,-.1,.05+l*(1.3*k)-l*l*.55) for l in np.linspace(0,1,14)];tube('b',P,[.10*math.sin(math.pi*min(1,.15+.85*u))+.004 for u in np.linspace(0,1,14)],sg,12)
    camera((-.12,-11.0,4.2),(-.12,0,1.3),186*11.5*36/600,640,600,26);shot('p_spout');done()
if 'drop' in WANT:
    new();P=[];m=mat('w','8fdcff',.05,Coat_Weight=1,Emission_Color=lin('5cc4ff'),Emission_Strength=.25);zz=np.linspace(0,1,40);tube('d',[(0,0,-.42+1.25*z) for z in zz],[.42*math.sqrt(max(0,1-((z*1.25-.42)/.42)**2)) if z*1.25<.52 else .42*.971*(1-(z*1.25-.52)/.73)**1.35+.002 for z in zz],m,48)
    sph('g',(-.14,-.38,.10),(.07,.03,.11),mat('gl','ffffff',.2,Emission_Color=(1,1,1,1),Emission_Strength=1.0),(0,.3,0),20);crop(0,.20,1.0,1.4,150,30);shot('p_drop');done()

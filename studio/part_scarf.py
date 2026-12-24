sc=mat('scarf','c4161c',.85,Sheen_Weight=.6);nt=sc.node_tree;B=next(q for q in nt.nodes if q.type=='BSDF_PRINCIPLED');tc=nt.nodes.new('ShaderNodeTexCoord');vo=nt.nodes.new('ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=5.5;vo.inputs['Randomness'].default_value=.25;r=nt.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=lin('ffc93a');r.color_ramp.elements[1].color=lin('c4161c');r.color_ramp.elements[0].position=.2;r.color_ramp.elements[1].position=.23;nt.links.new(tc.outputs['Object'],vo.inputs['Vector']);nt.links.new(vo.outputs['Distance'],r.inputs[0]);nt.links.new(r.outputs[0],B.inputs['Base Color']);wv=nt.nodes.new('ShaderNodeTexNoise');wv.inputs['Scale'].default_value=60;bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.4;nt.links.new(wv.outputs[0],bu.inputs['Height']);nt.links.new(bu.outputs[0],B.inputs['Normal'])
A=[2*math.pi*i/60 for i in range(61)]
tube('sc1',[(.53*math.cos(a),.47*math.sin(a)-.02,1.84+.05*math.sin(2*a)) for a in A],[.15+.012*math.sin(a*9) for a in A],sc,20)
tube('sc2',[(.5*math.cos(a),.45*math.sin(a)-.04,1.95+.04*math.sin(a+1)) for a in A],[.115+.01*math.sin(a*7) for a in A],sc,20)
sph('knot',(-.2,-.56,1.82),(.16,.12,.15),sc)
vs=[];n=26
for i in range(n):
    u=i/(n-1);wd=.13+.08*u
    for k in range(11):
        q=k/5-1;vs.append((-.24-.12*u+q*wd,-.6-.05*math.sin(u*3)+.025*math.sin(q*6+u*4),1.76-.72*u))
mm=bpy.data.meshes.new('sct');mm.from_pydata(vs,[],[(i*11+k,i*11+k+1,(i+1)*11+k+1,(i+1)*11+k) for i in range(n-1) for k in range(10)]);o=obj('sct',mm,sc);q=o.modifiers.new('t','SOLIDIFY');q.thickness=.045;o.modifiers.new('ss','SUBSURF').render_levels=1

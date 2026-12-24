hm=mat('horn','a87446',.42,Coat_Weight=.15);nt=hm.node_tree;B=next(q for q in nt.nodes if q.type=='BSDF_PRINCIPLED');w=nt.nodes.new('ShaderNodeTexNoise');w.inputs['Scale'].default_value=14;r=nt.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=lin('6d4428');r.color_ramp.elements[1].color=lin('d3a470');r.color_ramp.elements[0].position=.35;r.color_ramp.elements[1].position=.65;nt.links.new(w.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],B.inputs['Base Color']);bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.35;nt.links.new(w.outputs[0],bu.inputs['Height']);nt.links.new(bu.outputs[0],B.inputs['Normal'])
for s in(-1,1):
    P=[];Rr=[]
    for i in range(90):
        u=i/89;P.append((s*(.4+.52*u-.12*math.sin(u*3)),.02+.12*u,3.42+1.12*u));Rr.append(.21*(1-u)**.75+.025)
    tube('horn',P,Rr,hm,40,twist=s*2*math.pi*1.7)

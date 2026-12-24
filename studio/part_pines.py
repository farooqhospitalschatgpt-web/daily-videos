tm1=mat('pine','1d5a3c',.8);tk=mat('trunk','4a2f22',.9)
def pine(X,Y,k):
    z0=gz(X,Y);tube('tr',[(X,Y,z0-.2),(X,Y,z0+1.2*k)],[.16*k,.12*k],tk,10)
    for i in range(6):
        n=30;r0=(1.25-i*.19)*k;zb=z0+(.7+i*.55)*k;vs=[(X,Y,zb+1.0*k)]+[(X+r0*(1 if q%2 else .72)*math.cos(2*math.pi*q/n),Y+r0*(1 if q%2 else .72)*math.sin(2*math.pi*q/n),zb-(.12 if q%2 else -.05)*k) for q in range(n)]
        me=bpy.data.meshes.new('p');me.from_pydata(vs,[],[(0,q+1,(q+1)%n+1) for q in range(n)]);obj('p',me,tm1,False)
for X,Y,k in((-4.9,10,1.3),(-5.6,11,1.5),(4.6,10,1.35),(5.9,12.5,1.6),(-3.1,15,1.3),(3.0,16.5,1.2),(-8,16,2),(8.2,17,2)):pine(X,Y,k)
# mountains
mt=mat('mt','6a5a9c',.9);nt=mt.node_tree;B=next(q for q in nt.nodes if q.type=='BSDF_PRINCIPLED');ge=nt.nodes.new('ShaderNodeNewGeometry');sx=nt.nodes.new('ShaderNodeSeparateXYZ');no=nt.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=.35;ad=nt.nodes.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=5;r=nt.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=9.6;r.inputs[2].default_value=10.6;mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=lin('4f6f7d');mx.inputs[7].default_value=lin('fff4fa')
nt.links.new(ge.outputs['Position'],sx.inputs[0]);nt.links.new(ge.outputs['Position'],no.inputs['Vector']);nt.links.new(no.outputs[0],ad.inputs[0]);nt.links.new(sx.outputs[2],ad.inputs[2]);nt.links.new(ad.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],mx.inputs[0]);nt.links.new(mx.outputs[2],B.inputs['Base Color'])
n=170;vs=[];pk=[(-13,52,13),(-3,60,17),(9,55,14.5),(20,60,15),(-24,58,15),(3,50,9)]
for j in range(90):
    for i in range(n):
        X=(i/(n-1)-.5)*74;Y=38+j*.45;z=max([p[2]-1.15*math.hypot(X-p[0],(Y-p[1])*.8)*(1+.12*math.sin(math.atan2(Y-p[1],X-p[0])*9)) for p in pk]+[1.0]);z+=(1.6*noise.fractal(V((X*.28,Y*.28,1)),1,2,5) if z>1 else .3);vs.append((X,Y,z))
me=bpy.data.meshes.new('mt');me.from_pydata(vs,[],[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(89) for i in range(n-1)]);obj('mt',me,mt)

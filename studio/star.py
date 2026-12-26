"""python3 star.py q : puffy gold star (p_star) and crescent moon (p_moon) for night scenes"""
exec(open('lib.py').read());exec(open('setup.py').read())
def flat(o,k):
    sel([o],o);o.scale=(1,k,1);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
g=mat('gold','ffbe1c',.28,Coat_Weight=.7,Coat_Roughness=.08,Emission_Color=lin('ff9d08'),Emission_Strength=.38)
P=[]
for i in range(5):
    a=math.pi/2+i*2*math.pi/5;P+=cap((0,0,0),(.80*math.cos(a),0,.80*math.sin(a)),.47,.16,10)
o=fuse(P,.028,14);flat(o,.62);o.data.materials.clear();o.data.materials.append(g);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
crop(0,0,2.3,2.3,260,40);shot('p_star');o.hide_render=True
c=mat('moon','fff0c4',.5,Subsurface_Weight=.2,Emission_Color=lin('ffe6a6'),Emission_Strength=.35)
P=[]
for i in range(33):
    u=i/32;a=math.radians(70+220*u);r=.05+.27*math.sin(math.pi*u)**.8;P.append(sph('m',(.72*math.cos(a),0,.72*math.sin(a)),r,seg=24))
m=fuse(P,.028,8);m.data.materials.clear();m.data.materials.append(c);m.data.polygons.foreach_set('use_smooth',[True]*len(m.data.polygons))
crop(-.15,0,2.3,2.3,220,40);shot('p_moon')

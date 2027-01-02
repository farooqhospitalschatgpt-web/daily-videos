"""python3 party.py q : the big present of Episode 10 in two parts: p_bigb (box, origin at its foot) and p_lid (lid with a bow, origin at its lower edge)"""
exec(open('lib.py').read());exec(open('setup.py').read())
import bmesh
def bx(c,h,m,w=.07):
    b=bmesh.new();bmesh.ops.create_cube(b,size=2);me=bpy.data.meshes.new('g');b.to_mesh(me);b.free();o=obj('g',me,m);o.location=c;o.scale=h;sel([o],o);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);q=o.modifiers.new('b','BEVEL');q.width=w;q.segments=5;return o
n0=set(bpy.data.objects)
g1=mat('g1','8a5cf0',.38,Coat_Weight=.4,Sheen_Weight=.2);g3=mat('g3','a67bff',.35,Coat_Weight=.4);g2=mat('g2','ffc81e',.30,Coat_Weight=.6);wh=[mat('d%d'%i,c,.4,Coat_Weight=.3) for i,c in enumerate(('ff7fb2','7fe0ea','fff3d8'))]
bx((0,0,.85),(1.05,.8,.85),g1);bx((0,-.01,.85),(.17,.815,.86),g2,.03)
R=random.Random(5)
for i,(x,z) in enumerate(((-.85,.28),(-.50,.62),(-.82,1.0),(-.42,1.30),(-.45,.18),(.45,.30),(.82,.60),(.48,.92),(.85,1.25),(.40,1.45),(.86,.14),(-.86,1.50))):sph('dot',(x,-.80,z),(.085,.02,.085),wh[i%3],seg=24)
crop(0,.85,2.4,2.0,260,36);shot('p_bigb')
for o in set(bpy.data.objects)-n0:o.hide_render=True
bx((0,0,.16),(1.16,.9,.16),g3);bx((0,-.01,.16),(.18,.915,.17),g2,.03)
for s in(-1,1):
    for k,(a,b,y) in enumerate(((.62,.46,-.10),(.46,.34,-.16))):
        P=[];n=40
        for j in range(n+1):
            t=2*math.pi*j/n;x=a*(1-math.cos(t))*.5;z=b*math.sin(t)*.55*(.35+.65*(1-math.cos(t))*.5);q=.38;P.append((s*(x*math.cos(q)-z*math.sin(q)),y,.42+x*math.sin(q)+z*math.cos(q)))
        tube('bow',P,[.085]*(n+1),g2,14)
    tube('tail',[(s*.05,-.25,.47),(s*.17,-.62,.44),(s*.30,-.98,.37),(s*.37,-1.06,.20),(s*.42,-1.06,.06)],[.06,.07,.07,.07,.06],g2,14)
sph('kn',(0,-.2,.44),(.17,.14,.15),g2)
crop(0,.55,2.6,1.5,260,36);shot('p_lid')

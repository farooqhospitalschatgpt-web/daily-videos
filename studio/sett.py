exec(open('lib.py').read())
pg=open('part_ground.py').read().replace("range(150)","range(NF)").replace("fur(g,30000,.42,12,.014","fur(g,NG,.5,12,.013").replace("abs(X)<.75 and -1.4<Y<1","abs(X)<.8 and -1.0<Y<1").replace("sph('p',(X+","sph('pt',(X+").replace("sph('c',(X","sph('ct',(X").replace("vertex_groups.new(name='n')","vertex_groups.new(name='n')")
pg=pg.replace("'2f6418','a9d64a'","'3a6b14','c3d94a'").replace("s.brownian_factor=.01","s.brownian_factor=.022").replace("s.factor_random=.012","s.factor_random=.02")
NF=210;NG=34000
exec(pg)
exec(open('setup.py').read())
exec(open('part_pines.py').read().replace("pine(X,Y,k)\n","pine(X,Y,k)\n",1))
# wooden cabin
wd=mat('wood','8a5528',.75);wd2=mat('wood2','6b3d1c',.8);rf=mat('roof','7b3a22',.8);wn=mat('win','ffd27a',.4,Emission_Color=lin('ffc25a'),Emission_Strength=2.5);HX,HY,HZ=-2.75,8.6,gz(-2.75,8.6)+.1
def box(c,h,m):
    b=bmesh.new();bmesh.ops.create_cube(b,size=2);me=bpy.data.meshes.new('cab');b.to_mesh(me);b.free();o=obj('cab',me,m,False);o.location=c;o.scale=h;q=o.modifiers.new('b','BEVEL');q.width=.02;return o
import bmesh
for i in range(9):tube('cab',[(HX-1.5,HY-1.0,HZ+.12+i*.235),(HX+1.5,HY-1.0,HZ+.12+i*.235)],[.125]*2,wd if i%2 else wd2,14)
box((HX,HY,HZ+1.05),(1.42,.95,1.05),wd2)
me=bpy.data.meshes.new('cab');me.from_pydata([(HX-1.45,HY-.98,HZ+2.1),(HX+1.45,HY-.98,HZ+2.1),(HX,HY-.98,HZ+3.3)],[],[(0,1,2)]);obj('cab',me,wd,False)
for sg in(-1,1):
    o=box((HX+sg*.86,HY,HZ+2.72),(1.12,1.45,.07),rf);o.rotation_euler=(0,sg*math.atan2(1.2,1.45),0)
box((HX+.45,HY-1.12,HZ+.72),(.33,.05,.7),mat('door','a8632a',.6));box((HX-.6,HY-1.12,HZ+1.15),(.33,.05,.3),wn);box((HX-.6,HY-1.15,HZ+1.15),(.03,.05,.32),wd2);box((HX-.6,HY-1.15,HZ+1.15),(.35,.05,.03),wd2);box((HX+.75,HY+.2,HZ+3.0),(.16,.16,.5),mat('chim','8d8378',.9))
# big soft foreground flowers
def big(X,Y,h,k):
    m=R.choice([fc[0],fc[2],fc[4],fc[2]])
    for a in range(9):
        q=a*2*math.pi/9;sph('fg',(X+.12*k*math.cos(q),Y+.1*k*math.sin(q),h+.02*math.sin(q)),(.1*k,.045*k,.02),m,(.45,0,q),12)
    sph('fg',(X,Y,h+.03),(.06*k,.06*k,.04),ym,seg=12);tube('fg',[(X,Y,0),(X,Y,h)],[.012,.01],hstem,6)
for X,Y,h in((-1.3,-7.6,1.22),(-.95,-8.0,1.30),(-1.6,-7.2,1.2),(1.05,-7.7,1.22),(1.45,-7.2,1.22),(1.25,-8.2,1.36),(-1.5,-6.8,1.1),(1.7,-6.9,1.12),(-.55,-7.8,1.13),(.65,-7.6,1.12)):big(X,Y,h,1.25)
# invisible caster for soft character shadow
cs=sph('cs',(0,0,1.5),(.75,.6,1.5),mat('cs','ffffff'));cs.visible_camera=False
W_,H_=1242,2208
C=camera((0,-11.5,2.15),(0,0,2.62),62/1.15,W_,H_,10,.55,11.2)
def grp(o):
    n=o.name.split('.')[0]
    return {'g':'ground','pt':'ground','ct':'ground','st':'ground','cs':'ground','p':'pines','tr':'pines','cab':'pines','mt':'mt','fg':'fg'}.get(n)
def only(k):
    for o in bpy.data.objects:
        if o.type=='MESH':
            o.hide_render=grp(o)!=k
which=sys.argv[1].split(',')
def near(on):   # keep only the strip of meadow in front of the characters
    if on:
        for v in g.data.vertices:
            if v.co.y>-.35:near_g.remove([v.index])
        for o in bpy.data.objects:
            if grp(o)=='ground' and o.name[:2] in('pt','ct') and o.location.y>-.4:o.hide_render=True
            if o.name.startswith('st') and o.data.vertices[0].co.y>-.4:o.hide_render=True
        b=bmesh.new();b.from_mesh(g.data);bmesh.ops.delete(b,geom=[f for f in b.faces if f.calc_center_median().y>-.35],context='FACES');b.to_mesh(g.data);b.free()
near_g=globals()['near_g'] if 'near_g' in globals() else g.vertex_groups['n']
if 'sky' in which:
    for o in bpy.data.objects:
        if o.type=='MESH':o.hide_render=True
    S.render.film_transparent=False;C.data.lens=62/1.5;r0=S.render.resolution_percentage;S.render.resolution_percentage=int(r0*.7);shot('b_sky');S.render.resolution_percentage=r0;C.data.lens=62/1.15;S.render.film_transparent=True
for k in('mt','pines','fg','ground'):
    if k in which:only(k);shot('b_'+k)
if 'near' in which:only('ground');near(True);shot('b_near')

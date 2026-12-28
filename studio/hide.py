"""python3 hide.py q : hiding places for Episode 5: open umbrella (p_umb canopy, p_shaft) and woven basket (p_bask front, p_baskin whole)"""
exec(open('lib.py').read());exec(open('setup.py').read())
cs=('ff5d6c','ffd23a','4ab8ff','ffffff')
# canopy: dome with 12 panels, scalloped edge, origin at the edge centre
n0=set(bpy.data.objects);NP=12;RA,HA=1.75,1.35;ms=[mat('u%d'%i,c,.55,Sheen_Weight=.3,Subsurface_Weight=.05) for i,c in enumerate(cs)]
seg=NP*12;rg=26;vs=[(0,0,HA)];
for r in range(1,rg+1):
    u=r/rg*math.pi/2
    for k in range(seg):
        th=2*math.pi*k/seg;f=(k%12)/12;b=1-.055*math.sin(math.pi*f)*math.sin(u);z=HA*math.cos(u)+.13*math.sin(math.pi*f)*max(0,(r/rg-.8)/.2)**2;q=RA*math.sin(u)*b;vs.append((q*math.cos(th),q*math.sin(th),z))
fs=[(0,1+k,1+(k+1)%seg) for k in range(seg)]+[(1+(r-1)*seg+k,1+r*seg+k,1+r*seg+(k+1)%seg,1+(r-1)*seg+(k+1)%seg) for r in range(1,rg) for k in range(seg)]
me=bpy.data.meshes.new('um');me.from_pydata(vs,[],fs)
for m in ms:me.materials.append(m)
for p in me.polygons:
    k=p.index if p.index<seg else (p.index-seg)%seg;p.material_index=(k//12)%4
me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=bpy.data.objects.new('um',me);col.objects.link(o);o.rotation_euler=(.10,0,math.pi/NP);sph('top',(0,-.13,HA+.05),(.07,.07,.13),mat('wt','fff4dc',.4))
crop(0,.72,3.8,1.9,230,30);shot('p_umb')
for o in set(bpy.data.objects)-n0:o.hide_render=True
n1=set(bpy.data.objects);P=[(0,0,1.6-2.4*i/20) for i in range(21)]+[(.20-.20*math.cos(a),0,-.8-.20*math.sin(a)) for a in np.linspace(.2,math.pi,12)];tube('s',P[:21],[.045]*21,mat('sv','dfe3ea',.25,Metallic=.7),16);tube('h',P[19:],[.075]*(len(P)-19),mat('hd','a8622a',.4,Coat_Weight=.4),16)
crop(.1,.3,.8,2.9,230,24);shot('p_shaft')
for o in set(bpy.data.objects)-n1:o.hide_render=True
# basket: woven rings, wider at the top, camera a little above
n2=set(bpy.data.objects);wv=[mat('w1','c98a45',.6),mat('w2','b5742f',.6)];rm=mat('rm','a5642a',.55);NR,NS=11,28;Hb=1.15;rad=lambda z:.92+.30*(z/Hb)**.8;front=[];back=[]
def part(pts,rs,m):
    """split a ring in a front and a back half, so that the duckling can sit between them"""
    k=[p for p in pts]
    for side,lst in((-1,front),(1,back)):
        idx=[i for i,p in enumerate(k) if p[1]*side>=-.02];
        if side==1:idx=[i for i in idx]
        q=[k[i] for i in idx];lst.append(tube('r',q,[rs]*len(q),m,12))
A_=lambda s:np.linspace(0,math.pi,140)*s
for i in range(NR):
    z=Hb*(i+.5)/NR
    for s,lst in((-1,front),(1,back)):
        pts=[((rad(z)+.035*math.sin(NS*a/1+math.pi*i))*math.cos(a),(rad(z)+.035*math.sin(NS*a+math.pi*i))*math.sin(a)*.8,z) for a in A_(s)];lst.append(tube('r',pts,[.056]*len(pts),wv[i%2],12))
for k in range(NS):
    a=2*math.pi*(k+.5)/NS
    (front if math.sin(a)<0 else back).append(tube('st',[(rad(z)*math.cos(a),rad(z)*math.sin(a)*.8,z) for z in np.linspace(0,Hb,10)],[.04]*10,rm,10))
for s,lst in((-1,front),(1,back)):
    for q in(0,1):
        pts=[((rad(Hb)+.02)*math.cos(a),(rad(Hb)+.02)*math.sin(a)*.8+.05*math.cos(26*a+q*math.pi),Hb+.05+.05*math.sin(26*a+q*math.pi)) for a in A_(s)];lst.append(tube('rim',pts,[.062]*len(pts),wv[q],12))
C=camera((0,-11.0,3.6),(0,0,.65),230*11.4*36/506,644,506,30)
for o in back:o.hide_render=True
shot('p_bask')
for o in back:o.hide_render=False
for o in front:o.hide_render=True
sph('in',(0,.0,.15),(.9,.72,.1),mat('dk','6b3d18',.9));shot('p_baskin')

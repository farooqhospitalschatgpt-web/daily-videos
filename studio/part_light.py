def light(ty,loc,to,en,c,size=1,name='l'):
    L=bpy.data.lights.new(name,ty);L.energy=en;L.color=c
    if ty=='AREA':L.size=size
    if ty=='SUN':L.angle=.05
    o=bpy.data.objects.new(name,L);col.objects.link(o);o.location=loc;o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler();return o
light('SUN',(6,8,8),(0,0,1.5),9,(1,.70,.38));light('AREA',(-4.5,-7,6.5),(0,0,2.2),760,(1,.86,.66),3.2);light('AREA',(5,-5,3),(0,0,2),130,(.75,.82,1),4);light('AREA',(-4,4.5,5),(0,0,2.8),700,(1,.8,.5),2.5)

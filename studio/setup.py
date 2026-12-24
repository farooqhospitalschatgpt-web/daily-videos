exec(open('part_world.py').read());exec(open('part_light.py').read())
def camera(loc,to,lens,w,h,spp,f=None,focus=11.5):
    cam=bpy.data.cameras.new('cm');C=bpy.data.objects.new('cm',cam);col.objects.link(C);S.camera=C;C.location=loc;C.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler();cam.sensor_fit='VERTICAL';cam.sensor_height=36;cam.lens=lens
    if f:cam.dof.use_dof=True;cam.dof.focus_distance=focus;cam.dof.aperture_fstop=f
    S.render.engine='CYCLES';cy=S.cycles;cy.samples=max(4,int(spp*Q));cy.use_adaptive_sampling=True;cy.adaptive_threshold=.04;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=5;cy.diffuse_bounces=2;cy.glossy_bounces=2;cy.transparent_max_bounces=6;cy.sample_clamp_indirect=4
    S.render.resolution_x=w;S.render.resolution_y=h;S.render.resolution_percentage=100 if Q>=.9 else 50;S.view_settings.view_transform='Khronos PBR Neutral';S.view_settings.exposure=0;S.render.use_persistent_data=True;S.render.film_transparent=True
    S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA';return C
def crop(cx,cz,wu,hu,ppu,spp):   # sprite camera, ppu pixels per unit at y=0
    w,h=int(wu*ppu)//2*2,int(hu*ppu)//2*2;D=11.5;return camera((cx,-D,cz),(cx,0,cz),ppu*D*36/h,w,h,spp)
T0=time.time()
DONE=set(open('done.txt').read().split())
def shot(n):
    if n in DONE:return
    S.render.filepath=__import__('os').getcwd()+'/sp/'+n+'.png';bpy.ops.render.render(write_still=True);print('OK',n,round(time.time()-T0),flush=True)

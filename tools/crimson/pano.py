import gar,time,os;from cena import *;import garagem as g
limpa();gar.monta();gar.rend((2048,1024),int(sys.argv[1]));s=bpy.context.scene
c=bpy.data.cameras.new('p');c.type='PANO'
try:c.panorama_type='EQUIRECTANGULAR'
except Exception:c.cycles.panorama_type='EQUIRECTANGULAR'
o=bpy.data.objects.new('p',c);bpy.context.collection.objects.link(o);o.location=(0,0,.95);o.rotation_euler=(math.pi/2,0,0);s.camera=o
s.render.image_settings.file_format='HDR'
for nm,esconde in(('cheio',0),('sem',1)):
    for q in bpy.data.objects:
        if q.name.startswith('e_teto') and esconde:q.visible_camera=False;q.visible_glossy=False
    s.render.resolution_x,s.render.resolution_y=(2048,1024) if esconde else (1024,512);s.cycles.samples=48 if esconde else 80
    s.render.filepath=f'/home/claude/cr/gar/{nm}.hdr';t=time.time();bpy.ops.render.render(write_still=True);print(nm,time.time()-t,flush=True)

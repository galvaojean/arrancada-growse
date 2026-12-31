# tira o ruído da luz calculada com o OIDN do Blender (compositor)
import bpy,numpy as np,sys,cv2
def oidn(x):
    h,w=x.shape[:2];bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
    im=bpy.data.images.new('e',w,h,alpha=False,float_buffer=True);im.colorspace_settings.name='Non-Color';a=np.ones((h,w,4),np.float32);a[...,:3]=x[::-1];im.pixels.foreach_set(a.ravel());im.pack() if 0 else None
    im.filepath_raw='/tmp/in.exr';im.file_format='OPEN_EXR';im.save()
    im2=bpy.data.images.load('/tmp/in.exr');im2.colorspace_settings.name='Non-Color'
    t=bpy.data.node_groups.new('c','CompositorNodeTree');s.compositing_node_group=t;t.interface.new_socket('Image',in_out='OUTPUT',socket_type='NodeSocketColor')
    i=t.nodes.new('CompositorNodeImage');i.image=im2;d=t.nodes.new('CompositorNodeDenoise');o=t.nodes.new('NodeGroupOutput');t.links.new(i.outputs[0],d.inputs[0]);t.links.new(d.outputs[0],o.inputs[0])
    for n in d.inputs:
        if n.name=='HDR':n.default_value=True
    c=bpy.data.objects.new('c',bpy.data.cameras.new('c'));bpy.context.collection.objects.link(c);s.camera=c;s.render.engine='CYCLES';s.cycles.samples=1;s.render.resolution_x=w;s.render.resolution_y=h;s.render.use_compositing=True;s.view_settings.view_transform='Raw';s.render.image_settings.file_format='OPEN_EXR';s.render.image_settings.color_depth='32';s.render.filepath='/tmp/out.exr';bpy.ops.render.render(write_still=True)
    r=bpy.data.images.load('/tmp/out.exr');r.colorspace_settings.name='Non-Color';p=np.empty(w*h*4,np.float32);r.pixels.foreach_get(p);return p.reshape(h,w,4)[::-1,:,:3].copy()
for a in'AB':
    x=np.load(f'gar/luz{a}.npy').astype(np.float32);m=(x.sum(2)>1e-6);f=np.clip(x,0,12);q=m.astype(np.float32)
    # espalha a cor da borda pelos vazios para o filtro não puxar preto
    g=f*q[...,None];w=q.copy()
    for k in(3,5,9,17,33,65):
        G=cv2.blur(g,(k,k));W=cv2.blur(w,(k,k));z=(w<=0)&(W>1e-6);g[z]=(G/np.maximum(W,1e-9)[...,None])[z];w[z]=1
    y=oidn(g);print(a,abs(y-g).mean(),y.mean(),g.mean(),flush=True);np.save(f'gar/limpa{a}.npy',np.clip(y,0,None))

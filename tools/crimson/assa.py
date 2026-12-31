import gar,time,os,bmesh;from cena import *;import garagem as g
os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
SPP=int(sys.argv[1]);RES=int(sys.argv[2]);t0=time.time()
limpa();ob=gar.monta();gar.rend();s=bpy.context.scene
AT={'A':['piso','borracha','tijolo','concreto'],'B':['liso','madeira','placas']};IM={}
for a,L in AT.items():
    im=bpy.data.images.new('luz'+a,RES,RES,alpha=False,float_buffer=True);im.colorspace_settings.name='Non-Color';IM[a]=im
    bpy.ops.object.select_all(action='DESELECT')
    for m in L:
        o=ob[m];o.select_set(True);u=o.data.uv_layers.new(name='luz');o.data.uv_layers.active=u;bpy.context.view_layer.objects.active=o
    nf={m:len(ob[m].data.polygons) for m in L}
    for m in L:
        me=ob[m].data;bm=bmesh.new();bm.from_mesh(me);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=2e-5);bm.to_mesh(me);bm.free();assert len(me.polygons)==nf[m],(m,len(me.polygons),nf[m])
        if 'custom_normal' in me.attributes:me.attributes.remove(me.attributes['custom_normal'])
        me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.set_sharp_from_angle(angle=math.radians(38))
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=0,area_weight=0,scale_to_bounds=False);bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.average_islands_scale();bpy.ops.uv.pack_islands(margin=3.0/RES if a=='A' else 2.2/RES,margin_method='FRACTION',rotate=True);bpy.ops.object.mode_set(mode='OBJECT')
    for m in L:
        mt=ob[m].data.materials[0];n=mt.node_tree.nodes.new('ShaderNodeTexImage');n.image=im;mt.node_tree.nodes.active=n
    print('uv',a,time.time()-t0,flush=True)
s.cycles.samples=SPP;s.cycles.diffuse_bounces=6;s.cycles.use_adaptive_sampling=False
for a,L in AT.items():
    bpy.ops.object.select_all(action='DESELECT')
    for m in L:ob[m].select_set(True)
    bpy.context.view_layer.objects.active=ob[L[0]]
    bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},margin=5,use_clear=True)
    px=np.empty(RES*RES*4,np.float32);IM[a].pixels.foreach_get(px);np.save(f'gar/luz{a}.npy',px.reshape(RES,RES,4)[::-1,:,:3]);print('assado',a,time.time()-t0,flush=True)
# malha exportada
J={}
for m,o in ob.items():
    me=o.data;v=g.exporta()[m];lu=np.empty(len(me.loops)*2,np.float32);me.uv_layers['luz'].data.foreach_get('uv',lu);J[m]=dict(p=v['p'],n=v['n'],u=v['u'],c=v['c'],i=v['i'],l=lu.reshape(-1,2))
np.save('gar/malha.npy',J,allow_pickle=True);print('fim',time.time()-t0)

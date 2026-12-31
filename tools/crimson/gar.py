from cena import *;import garagem as g,time
def mtex(nm,arq,rough=.8,spec=.3,coat=0,rmap=None):
    m=mat(nm,(1,1,1),0,rough,coat);nt=m.node_tree;b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED');b.inputs['Specular IOR Level'].default_value=spec
    im=nt.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(f'/home/claude/cr/tex/{arq}.jpg',check_existing=True);uv=nt.nodes.new('ShaderNodeUVMap');uv.uv_map='tex';nt.links.new(uv.outputs[0],im.inputs[0])
    a=nt.nodes.new('ShaderNodeAttribute');a.attribute_name='cor';mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;nt.links.new(im.outputs[0],mx.inputs[6]);nt.links.new(a.outputs['Color'],mx.inputs[7]);nt.links.new(mx.outputs[2],b.inputs['Base Color'])
    if rmap:
        r=nt.nodes.new('ShaderNodeTexImage');r.image=bpy.data.images.load(f'/home/claude/cr/tex/{rmap}.jpg');r.image.colorspace_settings.name='Non-Color';nt.links.new(uv.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],b.inputs['Roughness'])
    return m
def monta(luz=True):
    O=g.exporta();MT={'concreto':mtex('concreto','concreto',.9,.2),'piso':mtex('piso','piso',.35,.4,rmap='piso_r'),'tijolo':mtex('tijolo','tijolo',.9,.15),'borracha':mtex('borracha','borracha',.55,.3),'madeira':mtex('madeira','madeira',.6,.3),'liso':mtex('liso','liso',.5,.35),'placas':mtex('placas','placas',.6,.3)};obs={}
    for m,v in O.items():
        P=v['p'];B=np.stack([P[:,0],-P[:,2],P[:,1]],1);me=bpy.data.meshes.new('g_'+m);me.from_pydata(B.tolist(),[],v['i'].tolist());me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));N=v['n'];me.normals_split_custom_set_from_vertices(np.stack([N[:,0],-N[:,2],N[:,1]],1).tolist())
        u=me.uv_layers.new(name='tex');u.data.foreach_set('uv',v['u'][v['i'].ravel()].astype(np.float32).ravel());a=me.attributes.new('cor','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.concatenate([v['c'],np.ones((len(P),1))],1).astype(np.float32).ravel());me.materials.append(MT[m]);o=bpy.data.objects.new('g_'+m,me);bpy.context.collection.objects.link(o);obs[m]=o
    if luz:
        F={'teto':((1,.965,.91),26),'fita':((1,.80,.55),16),'prat':((1,.80,.55),12),'janela':((.62,.78,1),2.4),'tela':((.25,.5,.9),1.6),'vao':((.62,.78,1),7),'jfrente':((.70,.83,1),2.6)}
        E={}
        for nm,L in g.EMI:
            mm=globals()['luz'](nm,*F[nm])
            for x,y,z,w,h,d in L:bpy.ops.mesh.primitive_cube_add(size=1,location=(x,-z,y));o=bpy.context.object;o.scale=(w,d,h);o.data.materials.append(mm);o.name='e_'+nm;E.setdefault(nm,[]).append(o)
        # caixilhos e parede da frente, só para refletir no carro
        fr=mat('fr',(.02,.02,.022),0,.5)
        for z0,z1 in((-5.0,-1.4),(-.4,3.2)):
            for k in range(7):
                z=z0+(z1-z0)*k/6;bpy.ops.mesh.primitive_cube_add(size=1,location=(-g.X+.05,-z,3.35));o=bpy.context.object;o.scale=(.06,.04,1.16);o.data.materials.append(fr);o.name='caixilho'
            for y in(2.80,3.35,3.90):bpy.ops.mesh.primitive_cube_add(size=1,location=(-g.X+.05,-(z0+z1)/2,y));o=bpy.context.object;o.scale=(.06,abs(z1-z0),.05);o.data.materials.append(fr);o.name='caixilho'
        # letreiro: luz do neon
        ne=globals()['luz']('neon',(1,.10,.035),7);bpy.ops.mesh.primitive_cube_add(size=1,location=(0,-(g.ZB+.10),3.30));o=bpy.context.object;o.scale=(4.6,.01,.62);o.data.materials.append(ne);o.name='e_neon'
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(0,0,0,1);return obs
def rend(res=(960,540),spp=48):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=spp;s.cycles.use_denoising=True;s.render.resolution_x,s.render.resolution_y=res;s.cycles.max_bounces=8;s.cycles.diffuse_bounces=5;s.cycles.glossy_bounces=4;s.cycles.sample_clamp_indirect=8;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
if __name__=='__main__':
    limpa();monta();rend()
    if len(sys.argv)>2:
        a=float(sys.argv[2]);carro(giro=a);carro('out/rodas.json',giro=a)
    VIS.update({'g1':((0,-7.8,1.55),(0,0,.95)),'g2':((3.2,-7.4,1.4),(-1.0,0,.9)),'gr':((0,-11.6,1.55),(0,0,-.55)),'g3':((-5.5,4.4,1.7),(1,-3,1.2)),'g4':((5.4,-5.4,1.5),(0,0,.7))});FOC.update({'g1':36,'g2':40,'gr':52,'g3':24,'g4':38});t=time.time();fotos(sys.argv[1]);print(time.time()-t)

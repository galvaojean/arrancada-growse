import bpy,json,sys,math,numpy as np
def limpa():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def mat(nm,col,met=0,rough=.5,coat=0,**k):
    m=bpy.data.materials.new(nm);m.use_nodes=True;b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    def s(a,v):
        if a in b.inputs:b.inputs[a].default_value=v
    s('Base Color',(*col,1));s('Metallic',met);s('Roughness',rough);s('Coat Weight',coat);s('Coat Roughness',.02)
    for a,v in k.items():s(a.replace('_',' '),v)
    return m
def malha(nm,p,n,i,m):
    # jogo (x frente, y cima, z lado) -> blender (x, -z, y)
    p=np.array(p,dtype=np.float32).reshape(-1,3);n=np.array(n,dtype=np.float32).reshape(-1,3);i=np.array(i,dtype=np.int32).reshape(-1,3)
    P=np.stack([p[:,0],-p[:,2],p[:,1]],1);N=np.stack([n[:,0],-n[:,2],n[:,1]],1)
    me=bpy.data.meshes.new(nm);me.from_pydata(P.tolist(),[],i.tolist());me.validate(clean_customdata=False)
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));
    if len(me.vertices)==len(N):me.normals_split_custom_set_from_vertices(N.tolist())
    me.materials.append(m);o=bpy.data.objects.new(nm,me);bpy.context.collection.objects.link(o);return o
def estudio(res=(960,540),spp=24):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=spp;s.cycles.use_denoising=True;s.render.resolution_x,s.render.resolution_y=res;s.cycles.max_bounces=6
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.05,.055,.065,1)
    def lz(x,y,z,sx,sy,e,rx=0,ry=0,rz=0):
        l=bpy.data.lights.new('l','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e;o=bpy.data.objects.new('l',l);o.location=(x,y,z);o.rotation_euler=(rx,ry,rz);bpy.context.collection.objects.link(o)
    for k in(-3,0,3):lz(0,k,4.2,9,.35,230)
    lz(0,-8,2.2,9,1.0,160,math.pi/2);lz(0,8,2.2,9,1.0,120,-math.pi/2)
    f=bpy.data.meshes.new('f');f.from_pydata([(-30,-30,0),(30,-30,0),(30,30,0),(-30,30,0)],[],[(0,1,2,3)]);f.materials.append(mat('piso',(.09,.09,.1),0,.35));bpy.context.collection.objects.link(bpy.data.objects.new('f',f))
def foto(arq,pos,alvo=(0,0,.62),f=60):
    from mathutils import Vector
    s=bpy.context.scene;c=bpy.data.cameras.new('c');c.lens=f;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);o.location=pos;o.rotation_euler=(Vector(alvo)-Vector(pos)).to_track_quat('-Z','Y').to_euler();s.camera=o;s.render.filepath=arq;bpy.ops.render.render(write_still=True)
VIS={'fr':((6.2,-4.2,1.35),(0,0,.6)),'tr':((-6.0,-4.4,1.7),(0,0,.62)),'la':((0,-8.2,1.0),(0,0,.66)),'f':((8,0,.95),(0,0,.62)),'t':((-8,0,1.1),(0,0,.66)),'c':((3.5,-3,6.5),(0,0,.5))}
def folha(nomes,arq,w=960,h=540,cols=2):
    from PIL import Image
    im=[Image.open(n) for n in nomes];m=Image.new('RGB',(w*cols,h*((len(im)+cols-1)//cols)))
    for k,i in enumerate(im):m.paste(i.convert('RGB').resize((w,h)),(w*(k%cols),h*(k//cols)))
    m.save(arq,quality=90)

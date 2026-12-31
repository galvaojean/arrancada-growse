import json,sys,math;sys.path.insert(0,'/home/claude/cr');from ver import *
from mathutils import Matrix,Vector
def mista(nm,**k):
    m=mat(nm,(1,1,1),**k);nt=m.node_tree;b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
    a=nt.nodes.new('ShaderNodeAttribute');a.attribute_name='cor';nt.links.new(a.outputs['Color'],b.inputs['Base Color'])
    r=nt.nodes.new('ShaderNodeAttribute');r.attribute_name='rm';s=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(r.outputs['Vector'],s.inputs[0]);nt.links.new(s.outputs[0],b.inputs['Roughness']);nt.links.new(s.outputs[1],b.inputs['Metallic']);return m
def luz(nm,c,f):
    m=mat(nm,(0,0,0));b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED');b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=f;return m
def vidro(nm,c,al,rough=.0):
    m=bpy.data.materials.new(nm);m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();o=nt.nodes.new('ShaderNodeOutputMaterial');mx=nt.nodes.new('ShaderNodeMixShader');t=nt.nodes.new('ShaderNodeBsdfTransparent');t.inputs[0].default_value=(*c,1);g=nt.nodes.new('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=rough;f=nt.nodes.new('ShaderNodeFresnel');f.inputs[0].default_value=1.5
    nt.links.new(f.outputs[0],mx.inputs[0]);nt.links.new(t.outputs[0],mx.inputs[1]);nt.links.new(g.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],o.inputs[0]);return m
def materiais(cor=(.16,.0025,.012)):
    return {'tinta':mat('tinta',cor,.6,.26,1),'piano':mat('piano',(.0045,.0045,.005),0,.10,1),'misto':mista('misto'),'mistoI':mista('mistoI'),'mistoM':mista('mistoM'),'vidro':vidro('vidro',(.10,.11,.12),0),'lente':vidro('lente',(.92,.94,.96),0),'lanterna':vidro('lanterna',(.75,.02,.02),0),'luzB':luz('luzB',(1,1,1),9),'luzT':luz('luzT',(1,.03,.02),7),'luzA':luz('luzA',(1,.35,.03),.0),'luzI':luz('luzI',(1,.03,.05),4),'tela':luz('tela',(.10,.12,.16),1)}
GIRO={'pd':(( .955,.6,.86),'y',62),'pe':((.955,.6,-.86),'y',-62),'pt':((-.255,.6,.86),'y',60),'pf':((-.255,.6,-.86),'y',-60),'capo':((1.12,.93,0),'z',48),'tampa':((-1.66,1.38,0),'z',-72)}
def carro(arq='out/carro.json',abre=(),giro=0):
    J=json.load(open('/home/claude/cr/'+arq));MT=materiais();O=[]
    for k,g in J.items():
        pn,mt=k.split('/');o=malha(k,g['p'],g['n'],g['i'],MT[mt]);me=o.data
        if mt.startswith('misto'):
            n=len(me.vertices);c=np.array(g['c'],dtype=np.float32).reshape(-1,3);a=me.attributes.new('cor','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.concatenate([c,np.ones((len(c),1),np.float32)],1).ravel());r=np.array(g['rm'],dtype=np.float32).reshape(-1,2);a=me.attributes.new('rm','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',np.concatenate([r,np.zeros((len(r),1),np.float32)],1).ravel())
        if pn in abre:
            p,ax,gr=GIRO[pn];q=Vector((p[0],-p[2],p[1]));R=Matrix.Rotation(math.radians(gr),4,(0,0,1) if ax=='y' else (0,-1,0));o.matrix_world=Matrix.Translation(q)@R@Matrix.Translation(-q)
        if giro:o.matrix_world=Matrix.Rotation(math.radians(giro),4,'Z')@o.matrix_world
        O.append(o)
    return O
def rodas_simples():
    P=mat('pneu',(.01,.01,.01),0,.8);A=mat('aro',(.02,.02,.02),.6,.2)
    for x in(1.29,-1.34):
        for sd in(1,-1):
            for r,d,m in((.324,.235,P),(.24,.238,A)):bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,vertices=64,location=(x,sd*.765,.324),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(m)
VIS.update({'dentro':((-1.0,-.02,1.17),(.9,.12,.75)),'fc':((3.9,-1.5,.85),(1.6,-.25,.55)),'tc':((-4.2,-1.7,1.15),(-1.7,-.2,.62)),'ab':((4.3,-5.2,2.3),(0,0,.7)),'abt':((-4.8,-4.2,2.0),(-.6,0,.75)),'cof':((3.4,-1.6,2.3),(1.4,0,.75)),'esp':((1.9,-2.9,1.1),(.7,-.8,.8))})
FOC={'dentro':20,'fc':60,'tc':60,'esp':60}
def fotos(ks,arq='V.jpg',w=960,h=540,cols=2):
    N=[]
    for k in ks.split(','):foto(f'/tmp/v_{k}.png',*VIS[k],f=FOC.get(k,55));N.append(f'/tmp/v_{k}.png')
    folha(N,arq,w,h,cols)

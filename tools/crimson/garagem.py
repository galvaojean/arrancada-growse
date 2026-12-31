# Garagem Growse: geometria própria, UV de textura (metros) e segunda UV para a luz calculada
import numpy as np,json,math,sys
G={}  # material -> listas
ESC={'concreto':2.4,'piso':4.0,'tijolo':1.92,'borracha':.8,'madeira':1.2,'liso':1.0,'placas':1.0}
def hexl(h):
    h=h.lstrip('#');h=h if len(h)==6 else ''.join(a*2 for a in h);v=np.array([int(h[i:i+2],16)/255 for i in(0,2,4)]);return np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4)
def bota(mat,P,I,c='#ffffff',uv=None,liso=False,N=None):
    P=np.asarray(P,float);I=np.asarray(I,int).reshape(-1,3);g=G.setdefault(mat,dict(p=[],n=[],u=[],c=[],i=[],k=0));col=hexl(c) if isinstance(c,str) else np.asarray(c)
    if N is None and not liso:
        P=P[I].reshape(-1,3);uv=None if uv is None else np.asarray(uv)[I].reshape(-1,2);I=np.arange(len(P)).reshape(-1,3)
    A=P[I[:,1]]-P[I[:,0]];B=P[I[:,2]]-P[I[:,0]];fn=np.cross(A,B)
    if N is None:
        N=np.zeros_like(P)
        for k in range(3):np.add.at(N,I[:,k],fn)
        N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12
    if uv is None:
        a=np.abs(N).argmax(1);e=ESC.get(mat,1.0);uv=np.where((a==1)[:,None],P[:,[0,2]],np.where((a==0)[:,None],P[:,[2,1]],P[:,[0,1]]))/e
    g['p'].append(P);g['n'].append(N);g['u'].append(np.asarray(uv,float));g['c'].append(np.tile(col,(len(P),1)));g['i'].append(I+g['k']);g['k']+=len(P)
def rot(P,ry=0,rx=0,rz=0):
    P=np.asarray(P,float)
    for a,(i,j) in((rx,(1,2)),(ry,(2,0)),(rz,(0,1))):
        if a:
            c,s=math.cos(a),math.sin(a);Q=P.copy();Q[:,i]=c*P[:,i]-s*P[:,j];Q[:,j]=s*P[:,i]+c*P[:,j];P=Q
    return P
def caixa(mat,x,y,z,w,h,d,c='#fff',ry=0,rx=0,rz=0,ch=0,skip=''):
    hw,hh,hd=w/2,h/2,d/2;F=[]
    if ch<=0:
        V=np.array([[sx*hw,sy*hh,sz*hd] for sx in(-1,1) for sy in(-1,1) for sz in(-1,1)]);Q={'x-':(0,1,3,2),'x+':(4,6,7,5),'y-':(0,4,5,1),'y+':(2,3,7,6),'z-':(0,2,6,4),'z+':(1,5,7,3)};I=[]
        for k,(a,b,e,f) in Q.items():
            if k in skip.split(','):continue
            I+=[(a,b,e),(a,e,f)]
        bota(mat,rot(V,ry,rx,rz)+[x,y,z],I,c)
    else:
        V=[];I=[];idx={}
        def v(p):
            k=tuple(np.round(p,6))
            if k not in idx:idx[k]=len(V);V.append(p)
            return idx[k]
        H=(hw,hh,hd)
        def P(s,ax):# canto s, face principal ax
            return [s[k]*(H[k] if k==ax else H[k]-ch) for k in range(3)]
        def quad(q,n):
            q=[np.array(t,float) for t in q]
            if np.dot(np.cross(q[1]-q[0],q[2]-q[0]),n)<0:q=q[::-1]
            a=[v(t) for t in q]
            for k in range(1,len(a)-1):I.append((a[0],a[k],a[k+1]))
        for ax in range(3):
            for s0 in(-1,1):
                n=[0,0,0];n[ax]=s0;u,w_=(ax+1)%3,(ax+2)%3;q=[]
                for a,b in((-1,-1),(1,-1),(1,1),(-1,1)):
                    s=[0,0,0];s[ax]=s0;s[u]=a;s[w_]=b;q.append(P(s,ax))
                quad(q,n)
        for ax in range(3):
            u,w_=(ax+1)%3,(ax+2)%3
            for a in(-1,1):
                for b in(-1,1):
                    q=[]
                    for t,f in((-1,u),(1,u),(1,w_),(-1,w_)):
                        s=[0,0,0];s[ax]=t;s[u]=a;s[w_]=b;q.append(P(s,f))
                    n=[0,0,0];n[u]=a;n[w_]=b;quad(q,n)
        for s in[(a,b,e) for a in(-1,1) for b in(-1,1) for e in(-1,1)]:quad([P(s,0),P(s,1),P(s,2)],s)
        bota(mat,rot(np.array(V),ry,rx,rz)+[x,y,z],I,c)
def plano(mat,o,u,v,c='#fff',uv=None,nu=1,nv=1):
    o,u,v=map(lambda t:np.array(t,float),(o,u,v));P=[];U=[];I=[]
    for j in range(nv+1):
        for i in range(nu+1):
            P.append(o+u*i/nu+v*j/nv)
            if uv is not None:U.append((uv[0]+(uv[2]-uv[0])*i/nu,uv[1]+(uv[3]-uv[1])*j/nv))
    for j in range(nv):
        for i in range(nu):
            a=j*(nu+1)+i;I+=[(a,a+1,a+nu+2),(a,a+nu+2,a+nu+1)]
    bota(mat,P,I,c,U if uv is not None else None,liso=True)
def torno(mat,x,y,z,pr,c='#fff',n=20,eixo='y',rx=0,ry=0,a0=0,a1=2*math.pi):
    for k in range(len(pr)-1):
        P=[];I=[]
        for r,h in(pr[k],pr[k+1]):
            for i in range(n+1):
                a=a0+(a1-a0)*i/n;q=(r*math.cos(a),h,-r*math.sin(a));P.append(q if eixo=='y' else (h,q[2],q[0]) if eixo=='x' else (q[0],q[2]*-1,h))
        d=(pr[k+1][0]-pr[k][0],pr[k+1][1]-pr[k][1])
        for i in range(n):
            a=i;b=i+n+1;I+=[(a,a+1,b+1),(a,b+1,b)]
        P=np.array(P);I=np.array(I);cen=P.mean(0);fn=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]])
        if eixo=='z':I=I[:,::-1]
        bota(mat,rot(P,ry,rx)+[x,y,z],I,c,liso=True)
def cil(mat,x,y,z,r,h,c='#fff',n=20,eixo='y',ry=0,rx=0,ch=.0):
    pr=[(0,-h/2),(r-ch,-h/2),(r,-h/2+ch),(r,h/2-ch),(r-ch,h/2),(0,h/2)] if ch else [(0,-h/2),(r,-h/2),(r,h/2),(0,h/2)];torno(mat,x,y,z,pr,c,n,eixo,rx,ry)
def tubo(mat,Q,r,c='#fff',n=8):
    Q=np.array(Q,float);P=[];I=[];m=len(Q);up=np.array([0,1,0.])
    for i in range(m):
        t=Q[min(m-1,i+1)]-Q[max(0,i-1)];t/=np.linalg.norm(t);s=np.cross(t,up if abs(t[1])<.95 else [1,0,0]);s/=np.linalg.norm(s);w=np.cross(s,t)
        for k in range(n+1):
            a=2*math.pi*k/n;P.append(Q[i]+(s*math.cos(a)+w*math.sin(a))*r)
    for i in range(m-1):
        for k in range(n):
            a=i*(n+1)+k;b=a+n+1;I+=[(a,b,a+1),(a+1,b,b+1)]
    bota(mat,P,I,c,liso=True)
def curva(Q,n=6):
    Q=np.array(Q,float);O=[]
    for i in range(len(Q)-1):
        p0,p1,p2,p3=Q[max(0,i-1)],Q[i],Q[i+1],Q[min(len(Q)-1,i+2)]
        for t in np.linspace(0,1,n,endpoint=False):O.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
    O.append(Q[-1]);return O
PL={'pneus':(0,0,1024,200),'estetica':(0,204,1024,404),'marca':(0,408,508,608),'mkt':(516,408,1024,608),'ext':(0,612,250,912),'saida':(254,612,504,912),'aten':(508,612,758,912),'box':(762,612,1024,912),'zebra':(0,918,1024,968),'rel':(8,974,56,1022),'fragil':(64,974,364,1022),'pecas':(370,974,670,1022)}
def placa(nm,o,u,v,moldura=0):
    a=PL[nm];e=1.5;plano('placas',o,u,v,uv=((a[0]+e)/1024,1-(a[3]-e)/1024,(a[2]-e)/1024,1-(a[1]+e)/1024))
    if moldura:
        o,u,v=np.array(o,float),np.array(u,float),np.array(v,float);n=np.cross(u,v);n/=np.linalg.norm(n);c=o+(u+v)/2-n*.022;w=np.linalg.norm(u)+moldura;h=np.linalg.norm(v)+moldura;d=.04
        caixa('liso',*c,*( (w,h,d) if abs(n[2])>.5 else (d,h,w)),c='#17181b')
def pneu(x,y,z,eixo='y',R=.325,w=.24,aro=None,ry=0):
    k=w/.235;pr=[(.235*R/.324,-.09*k),(.27*R/.324,-.112*k),(.30*R/.324,-.110*k),(.317*R/.324,-.098*k),(R,-.075*k),(R,.075*k),(.317*R/.324,.098*k),(.30*R/.324,.110*k),(.27*R/.324,.112*k),(.235*R/.324,.09*k)]
    torno('liso',x,y,z,pr,'#111113',28,eixo,0,ry)
    if aro:
        ri=.236*R/.324;torno('liso',x,y,z,[(ri,.085*k),(ri-.012,.07*k),(ri-.02,-.05*k),(.05,-.055*k)],aro,28,eixo,0,ry)
        for i in range(10):
            a=i/10*2*math.pi;r=ri*.54
            if eixo=='x':caixa('liso',x+.052*k,y+math.sin(a)*r,z+math.cos(a)*r,.022,.026,ri*.92,aro,rx=-a)
            elif eixo=='y':caixa('liso',x+math.cos(a)*r,y+.052*k,z+math.sin(a)*r,ri*.92,.022,.026,aro,ry=-a)
            else:caixa('liso',x+math.cos(a)*r,y+math.sin(a)*r,z+.052*k,ri*.92,.026,.022,aro,rz=a)
        cil('liso',x+(.055*k if eixo=='x' else 0),y+(.055*k if eixo=='y' else 0),z+(.055*k if eixo=='z' else 0),.05,.03,aro,14,eixo)
X,ZB,ZF,H=8.0,-5.6,8.5,4.7
VERM,ESCU,CINZ,ACO='#a81a12','#17181b','#8c9096','#b4b8be'
# ---------- casca
plano('piso',(-X,0,ZF),(2*X,0,0),(0,0,ZB-ZF),nu=8,nv=7)
plano('tijolo',(-X,0,ZB),(2*X,0,0),(0,H,0),nu=8,nv=3)
plano('concreto',(-X,0,ZF),(0,0,ZB-ZF),(0,H,0),nu=7,nv=3);plano('concreto',(X,0,ZB),(0,0,ZF-ZB),(0,H,0),nu=7,nv=3)
plano('concreto',(X,0,ZF),(-2*X,0,0),(0,H,0),nu=8,nv=3)
plano('concreto',(-X,H,ZB),(2*X,0,0),(0,0,ZF-ZB),'#4a4b50',nu=8,nv=7)
for x in(-X+.18,-3.95,3.95,X-.18):caixa('concreto',x,H/2,ZB+.14,.42,H,.30,'#cfccc6',ch=.02)
for z in(-1.0,3.8):
    for s in(-1,1):caixa('concreto',s*(X-.13),H/2,z,.28,H,.42,'#cfccc6',ch=.02)
# rodapé: faixa escura com fio vermelho
caixa('liso',0,.09,ZB+.012,2*X,.18,.024,ESCU);caixa('liso',0,.195,ZB+.014,2*X,.022,.03,'#c4281a')
for s in(-1,1):
    caixa('liso',s*(X-.012),.09,(ZB+ZF)/2,.024,.18,ZF-ZB,ESCU);caixa('liso',s*(X-.014),.195,(ZB+ZF)/2,.03,.022,ZF-ZB,'#c4281a')
# piso emborrachado com moldura
plano('borracha',(-3.6,.012,2.8),(7.2,0,0),(0,0,-5.2),nu=6,nv=5)
for x in(-3.6,3.6):caixa('liso',x,.006,.2,.20,.014,5.0,'#a3190f')
for z in(2.8,-2.4):caixa('liso',0,.0055,z,7.0,.014,.20,'#a3190f')
for x in(-3.6,3.6):
    for z in(2.8,-2.4):caixa('liso',x,.0065,z,.20,.0145,.20,'#a3190f')
# linhas de vaga
for x in(-7.45,-4.35,4.35,7.45):caixa('liso',x,.002,-2.2,.10,.004,5.0,'#c79a16')
# ---------- teto: vigas, dutos, calhas
for x in(-6.4,-3.2,0,3.2,6.4):
    for y,w,h in((4.62,.20,.03),(4.46,.018,.30),(4.30,.20,.03)):caixa('liso',x,y,1.45,w,h,ZF-ZB,'#26282d')
for z in(-4.4,-.6,3.2,7.0):caixa('liso',0,4.60,z,2*X,.12,.09,'#2c2e33')
cil('liso',0,4.02,-4.55,.23,2*X,'#9a9da2',22,'x')
for i in range(14):torno('liso',-7.4+i*1.14,4.02,-4.55,[(.232,-.02),(.246,-.012),(.246,.012),(.232,.02)],'#a9acb1',22,'x')
for x in(-5.2,-1.6,2.0,5.6):
    caixa('liso',x,3.76,-4.55,.44,.06,.24,'#34363b')
    for e in(-.2,.2):caixa('liso',x+e,4.45,-4.55,.012,.5,.012,'#55585e')
for z in(-1.9,5.4):tubo('liso',[(-X,4.22,z),(X,4.22,z)],.030,'#a81a12',8)
caixa('liso',0,4.18,6.6,2*X,.05,.26,'#6d7076')
# ---------- bancada, gaveteiros e painel de ferramentas (parede do fundo, centro)
def gaveteiro(x,z,w=1.24,h=.86,d=.60,c=VERM,ry=0,n=6):
    caixa('liso',x,h/2+.08,z,w,h,d,c,ry,ch=.008);caixa('liso',x,.045,z,w-.06,.09,d-.08,ESCU,ry)
    e=(h-.05)/n
    for k in range(n):
        hh=e*(1.35 if k<2 else .825);y0=.08+.025+sum(e*(1.35 if j<2 else .825) for j in range(k));P=rot([[0,0,d/2]],ry)[0]
        q=rot([[0,0,d/2+.004]],ry)[0];caixa('liso',x+q[0],y0+hh/2,z+q[2],w-.05,hh-.012,.012,c,ry,ch=.003);q=rot([[0,0,d/2+.018]],ry)[0];caixa('liso',x+q[0],y0+hh-.030,z+q[2],w-.16,.016,.020,ACO,ry)
for k in range(5):gaveteiro(-2.52+k*1.26,ZB+.42)
caixa('madeira',0,.965,ZB+.43,6.36,.05,.70,'#ffffff',ch=.006)
caixa('liso',0,1.70,ZB+.06,6.3,1.34,.03,'#26282c');caixa('liso',0,2.385,ZB+.10,6.36,.045,.12,ESCU);caixa('liso',0,1.02,ZB+.07,6.3,.05,.05,CINZ)
rg=np.random.default_rng(5);cor=['#c4281a','#d8a413','#1f4fa0','#1c1d20','#c4281a']
for i in range(14): # chaves combinadas em ordem
    L=.17+i*.022;x=-3.0+i*.092;y=2.24-L/2;caixa('liso',x,y,ZB+.088,.013+i*.0006,L,.008,'#c8ccd2');cil('liso',x,y+L/2,ZB+.088,.013+i*.0011,.010,'#c8ccd2',10,'z');cil('liso',x,y-L/2,ZB+.088,.014+i*.0012,.010,'#c8ccd2',6,'z')
for i in range(9): # chaves de fenda
    x=-1.60+i*.085;c=cor[i%4];cil('liso',x,2.16,ZB+.10,.016,.10,c,8);cil('liso',x,2.03,ZB+.10,.0045,.17,'#c8ccd2',6)
for i in range(4): # alicates
    x=-.70+i*.15;
    for s in(-1,1):caixa('liso',x+s*.018,2.02,ZB+.092,.016,.14,.012,cor[(i+1)%4],rz=s*.10);caixa('liso',x+s*.008,2.14,ZB+.092,.014,.07,.012,'#8c9096',rz=-s*.06)
for i in range(4): # martelos
    x=.06+i*.19;cil('madeira',x,1.98,ZB+.10,.012,.28,'#ffffff',8);caixa('liso',x,2.14,ZB+.10,.13,.035,.035,'#3a3c41',ch=.004)
for i in range(10): # soquetes em trilho
    cil('liso',.92+i*.062,2.18,ZB+.10,.012+i*.0014,.045,'#d3d6da',10,'z')
caixa('liso',1.2,2.13,ZB+.085,.66,.02,.02,'#c4281a')
for i,(c,r) in enumerate((('#d8a413',.15),('#c4281a',.13),('#1c1d20',.14))): # rolos de fita, cabos
    torno('liso',1.98+i*.36,2.02,ZB+.10,[(r*.55,-.02),(r,-.02),(r,.02),(r*.55,.02),(r*.55,-.02)],c,20,'z')
for i in range(6):caixa('liso',-2.85+i*.30,1.52,ZB+.12,.26,.13,.10,['#1f4fa0','#c4281a','#d8a413'][i%3],ch=.006)
for i in range(16): # frascos na prateleira
    c=['#c4281a','#f0ede6','#1c1d20','#d8a413','#1f4fa0','#0f7a3d'][int(rg.integers(6))];h=.16+.07*rg.random();x=-.80+i*.105;cil('liso',x,1.44+h/2,ZB+.15,.036,h,c,12,ch=.008);cil('liso',x,1.44+h+.02,ZB+.15,.016,.04,'#e9e9e6',8)
caixa('madeira',-.02,1.425,ZB+.15,1.80,.025,.18)
# em cima da bancada
caixa('liso',2.35,1.05,ZB+.40,.30,.12,.16,'#2c4f86',ch=.01);caixa('liso',2.35,1.16,ZB+.46,.24,.09,.05,'#2c4f86',ch=.006);caixa('liso',2.35,1.16,ZB+.36,.24,.09,.06,'#2c4f86',ch=.006);cil('liso',2.35,1.06,ZB+.60,.012,.26,ACO,8,'z') # morsa
caixa('liso',1.45,1.265,ZB+.22,.62,.37,.022,'#0c0d0f',ch=.004);caixa('liso',1.45,1.04,ZB+.22,.05,.12,.04,'#1c1d20');caixa('liso',1.45,.995,ZB+.24,.24,.012,.17,'#1c1d20');caixa('liso',1.45,1.0,ZB+.52,.42,.018,.14,'#26282c',ch=.004)
for x,c,r in((-.3,'#c4281a',.09),(-2.4,'#d8a413',.07)):cil('liso',x,1.10,ZB+.42,r,.22,c,18,ch=.01)
caixa('liso',-1.5,1.06,ZB+.42,.42,.14,.24,'#c4281a',ch=.01);tubo('liso',[(-1.66,1.13,ZB+.42),(-1.62,1.21,ZB+.42),(-1.38,1.21,ZB+.42),(-1.34,1.13,ZB+.42)],.010,'#1c1d20')
# ---------- esquerda do fundo: armários e estante de estética
for k in range(3):
    x=-7.35+k*.62;caixa('liso',x,1.06,ZB+.36,.60,2.0,.46,'#24262b',ch=.008);caixa('liso',x,1.06,ZB+.595,.55,1.90,.014,'#2d3036',ch=.004);caixa('liso',x+.21,1.05,ZB+.612,.022,.22,.02,ACO)
    for j in range(5):caixa('liso',x,1.80-j*.035,ZB+.604,.30,.010,.006,'#131417')
for x in(-5.42,-4.30):
    for z in(ZB+.12,ZB+.52):caixa('liso',x,1.05,z,.035,2.1,.035,ESCU)
for j,y in enumerate((.22,.72,1.22,1.72)):
    caixa('madeira',-4.86,y,ZB+.32,1.16,.03,.44);x=-5.32
    while x<-4.42:
        t=rg.random();
        if t<.45:
            w=.20+.12*rg.random();h=.18+.14*rg.random()
            if x+w>-4.32:break
            caixa('liso',x+w/2,y+.015+h/2,ZB+.30,w,h,.30,['#b58a55','#c09560','#a87d49'][int(rg.integers(3))]);
            if w>.24:placa('pecas' if t<.22 else 'fragil',(x+.03,y+.05,ZB+.4515),(w-.06,0,0),(0,.05,0))
            x+=w+.03
        else:
            r=.045+.03*rg.random();h=.14+.14*rg.random();c=['#c4281a','#12275e','#f0ede6','#d8a413','#1c1d20'][int(rg.integers(5))];cil('liso',x+r,y+.015+h/2,ZB+.36,r,h,c,14,ch=.008);cil('liso',x+r,y+.03+h,ZB+.36,r*.45,.035,'#e9e9e6',10);x+=2*r+.03
caixa('madeira',-4.86,2.12,ZB+.32,1.16,.03,.44)
for x in(-5.2,-4.85,-4.5):cil('liso',x,2.28,ZB+.32,.14,.30,['#f0ede6','#d8a413','#12275e'][int((x+5.2)/.35+.5)],20,ch=.01)
# ---------- direita do fundo: parede de pneus
for x in(4.30,7.70):
    for z in(ZB+.12,ZB+.62):caixa('liso',x,1.25,z,.05,2.5,.05,'#1c4aa0')
for y in(.42,1.28,2.14):
    for z in(ZB+.18,ZB+.52):cil('liso',6.0,y,z,.022,3.4,'#d06a12',10,'x')
    for i in range(9 if y<2 else 7):pneu(4.62+i*.345+(.0 if y<2 else .1),y+.325,ZB+.35,'x',.325,.225+.02*(i%3),aro=(['#8d9197','#1b1c1f','#a9adb3'][(i+int(y))%3] if i%2==0 or i==8 else None))
# ---------- parede esquerda: janela alta, compressor, mangueira, quadro elétrico
for z0 in(-4.6,-.2):
    pass
cil('liso',-7.35,.62,-4.15,.27,1.15,'#1c4aa0',24,'z',ch=.06);caixa('liso',-7.35,1.03,-4.3,.30,.24,.44,'#26282c',ch=.02);cil('liso',-7.35,1.05,-3.95,.15,.05,'#c4281a',18,'z')
for z in(-4.55,-3.75):caixa('liso',-7.35,.18,z,.42,.36,.05,'#1b1c1f')
torno('liso',-7.86,1.75,-2.3,[(.10,-.05),(.24,-.05),(.24,.05),(.10,.05)],'#c4281a',26,'x');torno('liso',-7.84,1.75,-2.3,[(.12,-.06),(.205,-.06),(.215,0),(.205,.06),(.12,.06)],'#1c1d20',26,'x');tubo('liso',curva([(-7.80,1.56,-2.2),(-7.78,1.0,-2.15),(-7.70,.35,-2.0),(-7.45,.03,-1.6),(-7.2,.02,-1.9),(-7.35,.02,-2.4)]),.012,'#c4281a')
caixa('liso',-7.90,1.6,.0,.16,.80,.60,'#8c9096',ch=.01);caixa('liso',-7.815,1.6,.0,.012,.72,.52,'#9a9ea5');placa('aten',(-7.807,1.52,.10),(0,0,-.20),(0,.24,0));tubo('liso',[(-7.93,2.0,.0),(-7.93,4.6,.0)],.025,'#8c9096')
cil('liso',-7.80,.72,.95,.085,.46,'#c21a12',16,ch=.03);cil('liso',-7.80,.98,.95,.03,.07,'#1c1d20',10);placa('ext',(-7.985,1.35,1.07),(0,0,-.24),(0,.30,0))
placa('estetica',(-7.96,2.55,3.3),(0,0,-3.6),(0,.72,0),.05)
# ---------- parede direita: portão de enrolar e placas
zc=-2.75
for k in range(44):
    y=.10+k*.075
    if y>3.3:break
    P=[(X-.10,y,zc+1.55),(X-.115,y+.02,zc+1.55),(X-.115,y+.05,zc+1.55),(X-.10,y+.07,zc+1.55),(X-.10,y+.075,zc+1.55)];Q=[(a,b,zc-1.55) for a,b,_ in P];n=len(P);I=[]
    for i in range(n-1):I+=[(i,n+i,i+1),(i+1,n+i,n+i+1)]
    bota('liso',P+Q,I,'#8f949b')
for e in(-1.62,1.62):caixa('liso',X-.10,1.72,zc+e,.18,3.44,.13,'#2a2c31',ch=.006)
caixa('liso',X-.18,3.58,zc,.36,.42,3.5,'#2a2c31',ch=.02);caixa('liso',X-.11,.05,zc,.06,.09,3.1,'#1b1c1f')
for z in(4.2,5.6):caixa('liso',X-.24,1.0,z,.46,2.0,.90,'#24262b',ch=.01);caixa('liso',X-.475,1.0,z,.014,1.9,.82,'#2d3036',ch=.004)
placa('zebra',(X-.012-.18,3.38,zc-1.72),(0,0,3.44),(0,.10,0));placa('pneus',(X-.04,2.45,.2),(0,0,3.2),(0,.66,0),.05);placa('saida',(X-.29,3.0,-.79),(0,0,-.001),(0,.001,0))
# ---------- soltos no chão
gaveteiro(-3.98,-3.3,.72,.78,.46,'#1c1d20',.35,5);caixa('liso',-3.98,.875,-3.3,.74,.03,.48,CINZ,.35);caixa('liso',-4.05,.93,-3.28,.30,.08,.14,'#c4281a',.5,ch=.01);cil('liso',-3.80,.95,-3.36,.035,.12,'#d8a413',12)
def macaco(x,z,ry):
    f=lambda a,b,c:tuple(rot([[a,b,c]],ry)[0]+[x,0,z])
    for p,w,h,d,c in(((0,.09,0),.52,.05,.05,VERM),):pass
    for s in(-1,1):caixa('liso',*f(0,.10,s*.13),.62,.07,.035,VERM,ry,ch=.006)
    caixa('liso',*f(-.05,.13,0),.40,.05,.22,VERM,ry,ch=.008);caixa('liso',*f(.24,.16,0),.26,.035,.08,'#1c1d20',ry,rz=.18);cil('liso',*f(.33,.205,0),.05,.02,'#1c1d20',16)
    for a in(-.27,.29):
        for s in(-1,1):cil('liso',*f(a,.045,s*.17),.045,.03,'#1c1d20',14,'z',ry)
    tubo('liso',[f(-.30,.14,0),f(-.62,.72,0)],.014,'#c8ccd2');tubo('liso',[f(-.60,.70,0),f(-.68,.84,0)],.019,'#1c1d20')
macaco(3.95,-3.35,2.6)
for i in range(4):pneu(-3.05+.01*(i%2),.125+i*.235,-4.28,'y',.33,.24,'#1b1c1f' if i==3 else None)
for i in range(3):pneu(3.25-.012*(i%2),.12+i*.225,-4.30,'y',.32,.23)
def cone(x,z):caixa('liso',x,.015,z,.30,.03,.30,'#1c1d20');torno('liso',x,.03,z,[(.125,0),(.085,.17)],'#e2520e',18);torno('liso',x,.03,z,[(.085,.17),(.060,.28)],'#efece4',18);torno('liso',x,.03,z,[(.060,.28),(.022,.45),(0,.455)],'#e2520e',18)
cone(4.05,2.9);cone(-4.05,3.1)
cil('liso',4.02,.28,-4.15,.17,.56,'#26282c',20,ch=.015);torno('liso',4.02,.56,-4.15,[(.17,0),(.18,.012),(.15,.02),(.14,0)],'#8c9096',20)
for x,z,c in((-6.9,-1.0,'#1c4aa0'),(-7.45,-1.25,'#c98a12')):
    cil('liso',x,.44,z,.29,.88,c,26,ch=.012)
    for y in(.30,.59):torno('liso',x,y,z,[(.29,-.014),(.302,0),(.29,.014)],c,26)
    cil('liso',x+.13,.885,z,.03,.02,'#1c1d20',10)
# banqueta
cil('liso',1.05,.56,ZB+1.15,.18,.06,'#1c1d20',22,ch=.02);cil('liso',1.05,.32,ZB+1.15,.022,.46,ACO,10)
for i in range(5):
    a=i/5*6.283;caixa('liso',1.05+math.cos(a)*.13,.07,ZB+1.15+math.sin(a)*.13,.26,.025,.035,'#26282c',-a);cil('liso',1.05+math.cos(a)*.25,.03,ZB+1.15+math.sin(a)*.25,.028,.03,'#111',10,'x',-a)
# elevador de duas colunas (vaga da esquerda)
for x in(-7.30,-4.50):
    s=1 if x<-6 else -1;caixa('liso',x,1.55,-2.4,.26,3.1,.34,'#c4281a',ch=.012);caixa('liso',x+s*.135,1.55,-2.4,.012,2.9,.14,'#131417');caixa('liso',x,.02,-2.4,.55,.04,.62,'#1b1c1f');caixa('liso',x+s*.17,.30,-2.4,.12,.34,.40,'#1b1c1f',ch=.01)
    placa('zebra',(x-.13,.32,-2.226),(.26,0,0),(0,.10,0))
    for e in(-1,1):
        c=(x+s*.42,.17,-2.4+e*.48);caixa('liso',*c,.95,.075,.10,'#1b1c1f',ry=-s*e*1.0*s if s>0 else -e*-1.0,ch=.006)
caixa('liso',-5.9,3.14,-2.4,3.08,.12,.18,'#c4281a',ch=.01)
# carros cobertos: os próximos da coleção
J=json.load(open('/home/claude/cr/out/capa.json'));cp=np.array(J['p']);cn=np.array(J['n'])
def coberto(x,z,ry,c,s=(1,1,1)):
    P=rot(cp*np.array(s),ry)+[x,0,z];Nn=rot(cn/np.array(s),ry);Nn/=np.linalg.norm(Nn,axis=1,keepdims=True);bota('liso',P,J['i'],c,uv=cp[:,[0,2]]*1.0,N=Nn)
coberto(-5.92,-2.35,math.pi/2+.0,'#6d1016');coberto(5.92,-2.1,math.pi/2-.03,'#33363c',(1.03,.94,1.02))
# ---------- parede da frente: janela em fita, letreiros e canto de espera
for k in range(11):caixa('liso',-4.75+k*.95,2.30,ZF-.05,.045,.90,.09,'#101114')
for y in(1.86,2.30,2.74):caixa('liso',0,y,ZF-.05,9.56,.05,.10,'#101114')
caixa('liso',0,1.80,ZF-.10,9.8,.05,.22,'#2a2c31',ch=.008)
placa('mkt',(-1.35,3.15,ZF-.04),(-3.0,0,0),(0,.92,0),.05);placa('marca',(4.35,3.15,ZF-.04),(-3.0,0,0),(0,.92,0),.05)
def sofa(x,z,w=2.1,c='#16171a'):
    caixa('liso',x,.23,z,w,.22,.78,c,ch=.03);caixa('liso',x,.56,z+.30,w,.52,.20,c,ch=.05,rx=-.10)
    for e in(-1,1):caixa('liso',x+e*(w/2+.09),.36,z,.18,.52,.82,c,ch=.04);caixa('liso',x+e*w*.25,.40,z-.06,w*.49,.17,.62,'#1c1d21',ch=.04)
    for e in(-1,1):
        for f in(-1,1):caixa('liso',x+e*w*.45,.06,z+f*.30,.05,.12,.05,ACO)
sofa(-1.3,ZF-.75);sofa(2.4,ZF-.75,1.5,'#7d1016')
caixa('madeira',.65,.36,ZF-1.75,1.0,.05,.55,ch=.01)
for e in(-1,1):
    for f in(-1,1):caixa('liso',.65+e*.44,.17,ZF-1.75+f*.22,.035,.34,.035,'#1b1c1f')
caixa('liso',.45,.395,ZF-1.75,.28,.02,.20,'#c4281a',.3);caixa('liso',.50,.412,ZF-1.72,.26,.015,.19,'#e9e6de',-.2);cil('liso',.95,.43,ZF-1.70,.036,.09,'#f0ede6',14,ch=.005)
plano('borracha',(-2.7,.006,ZF-.55),(6.4,0,0),(0,0,-1.9),'#c8b8b0')
caixa('liso',4.85,.95,ZF-.42,.72,1.9,.66,'#b3170f',ch=.03);caixa('liso',4.85,1.02,ZF-.757,.60,1.58,.012,'#1a1b1f',ch=.004);placa('box',(5.12,1.60,ZF-.766),(-.54,0,0),(0,.20,0))
for i in range(4):
    for j in range(5):cil('liso',4.63+j*.11,.42+i*.29,ZF-.775,.034,.12,['#c4281a','#d8a413','#f0ede6','#12275e'][(i+j)%4],10,ch=.004)
def planta(x,z):
    cil('liso',x,.22,z,.19,.44,'#d9d5cc',22,ch=.012);cil('liso',x,.435,z,.165,.02,'#2a1c12',18);r=np.random.default_rng(int(x*10)+99)
    for i in range(26):
        a=r.uniform(0,6.28);e=r.uniform(.25,1.15);L=r.uniform(.55,1.05);w=r.uniform(.05,.085);P=[];I=[]
        for k in range(6):
            t=k/5;q=e*t*t*.55+e*.25*t;d=np.array([math.cos(a)*math.sin(q+.1),math.cos(q+.1),math.sin(a)*math.sin(q+.1)]);b=np.array([x,.44,z])+d*L*t;s_=np.array([-math.sin(a),0,math.cos(a)])*w*math.sin(math.pi*min(.97,t*.86+.12));P+=[b-s_,b+s_]
        for k in range(5):I+=[(2*k,2*k+1,2*k+3),(2*k,2*k+3,2*k+2)]
        P=np.array(P);n=len(P);I=np.array(I);g_=['#1f4a22','#2c5f2a','#173a1c'][i%3];bota('liso',P,I,g_,liso=True);bota('liso',P-[0,.0008,0],I[:,::-1],g_,liso=True)
planta(-3.4,ZF-.6);planta(-7.4,4.9);planta(7.4,6.2)
def exporta():
    O={}
    for m,g in G.items():
        v={k:np.concatenate(g[k]) for k in('p','n','u','c','i')};A,B,C=(np.round(v['p'][v['i'][:,k]],5) for k in range(3));ar=np.linalg.norm(np.cross(B-A,C-A),axis=1);v['i']=v['i'][ar>2e-8];O[m]=v
    return O
# luminárias: barras ao longo do carro, letreiro e fitas
LUM=[(0,4.25,.2+k*1.9,8.0,.05,.16) for k in(-2,-1,0,1,2)]
for x,y,z,w,h,d in LUM:
    caixa('liso',x,y+.05,z,w+.1,.06,d+.05,'#1b1c1f')
    for e in(-3.2,3.2):caixa('liso',e,y+.26,z,.008,.40,.008,'#55585e')
EMI=[('teto',LUM),('fita',[(0,2.345,ZB+.13,6.1,.012,.03)]),('prat',[(-4.86,y-.022,ZB+.50,1.10,.008,.012) for y in(.72,1.22,1.72,2.12)]),('janela',[(-X+.03,3.35,-3.2,.02,1.1,3.6),(-X+.03,3.35,1.4,.02,1.1,3.6)]),('tela',[(1.45,1.265,ZB+.2325,.58,.33,.002)]),('vao',[(X-.09,.055,zc,.02,.075,3.0)]),('jfrente',[(0,2.30,ZF-.03,9.5,.86,.01)])]

# junta malha + luz calculada + reflexo e grava os arquivos leves do jogo
import numpy as np,json,struct,gzip,os,sys,cv2
os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import garagem as g
OUT='/home/claude/g/assets/'
srgb=lambda a:np.where(a<=.0031308,a*12.92,1.055*np.maximum(a,1e-9)**(1/2.4)-.055)
def jpg(a,nm,q):cv2.imwrite(OUT+nm,np.clip(srgb(np.clip(a,0,1))*255+.5,0,255).astype(np.uint8)[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,q,cv2.IMWRITE_JPEG_PROGRESSIVE,1,cv2.IMWRITE_JPEG_OPTIMIZE,1]);print(nm,os.path.getsize(OUT+nm))
META={}
# ---- luz: tira ruído em escala log e preenche as bordas vazias
LR=4.0
for a in'AB':
    f=np.load(f'gar/limpa{a}.npy').astype(np.float32)
    if a=='A':f=cv2.bilateralFilter(f,5,.05,2.0)
    jpg(f/LR,f'gar_luz{a}.jpg',88)
# ---- panorama: completo (pequeno, para a luz) e sem as barras (nítido, para o reflexo)
c=cv2.imread('gar/cheio.hdr',-1)[...,::-1];s=cv2.imread('gar/sem.hdr',-1)[...,::-1]
jpg(cv2.resize(np.clip(c,0,24),(1024,512),interpolation=cv2.INTER_AREA)/24,'gar_env.jpg',90);jpg(np.clip(s,0,5)/5,'gar_ref.jpg',84)
# ---- texturas repetíveis
for t,n,q in(('concreto',1024,80),('piso',1024,82),('tijolo',1024,82),('borracha',512,84),('madeira',512,80),('liso',512,82),('placas',1024,86)):
    im=cv2.imread(f'tex/{t}.jpg');im=cv2.resize(im,(n,n),interpolation=cv2.INTER_AREA);cv2.imwrite(OUT+f'gar_{t}.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,q,cv2.IMWRITE_JPEG_PROGRESSIVE,1])
cv2.imwrite(OUT+'gar_piso_r.jpg',cv2.resize(cv2.imread('tex/piso_r.jpg',0),(512,512)),[cv2.IMWRITE_JPEG_QUALITY,78])
# ---- malha
J=np.load('gar/malha.npy',allow_pickle=True).item();B=[];off=0
def put(b):
    global off
    while off%4:B.append(b'\0');off+=1
    o=off;B.append(b);off+=len(b);return o
zz=lambda d:((d.astype(np.int16).astype(np.int32)<<1)^(d.astype(np.int16).astype(np.int32)>>31)).astype(np.uint16)
def sp(u):b=u.tobytes();a=np.frombuffer(b,np.uint8);return a[0::2].tobytes()+a[1::2].tobytes()
H=dict(LR=LR,m=[],lum=[list(map(float,l)) for l in g.LUM],emi=[])
for m,v in J.items():
    I=v['i'].ravel();P=v['p'][I];U=v['u'][I];C=np.round(srgb(np.clip(v['c'][I],0,1))*255).astype(int);L=v['l'];Pq=np.round((P+9)/18*65535).astype(int);Uq=np.round(U*2048).astype(int);Lq=np.round(np.clip(L,0,1)*65535).astype(int)
    T=len(I)//3;t0=0
    while t0<T:
        t1=min(T,t0+21000);sl=slice(t0*3,t1*3);K=np.concatenate([Pq[sl],Uq[sl],Lq[sl],C[sl]],1);un,inv=np.unique(K,axis=0,return_inverse=True);inv=inv.ravel()
        # ordem de uso
        first=np.full(len(un),1<<30);np.minimum.at(first,inv,np.arange(len(inv)));order=np.argsort(first);rk=np.empty(len(un),int);rk[order]=np.arange(len(un));ix=rk[inv];un=un[order];n=len(un);assert n<65536
        d=lambda a:zz(np.diff(a,prepend=0).astype(np.int64)&65535)
        H['m'].append(dict(t=m,n=n,m=len(ix),p=put(sp(np.concatenate([d(un[:,k]) for k in range(3)]))),u=put(sp(np.concatenate([d(un[:,k]) for k in(3,4)]))),l=put(sp(np.concatenate([d(un[:,k]) for k in(5,6)]))),c=put(un[:,7:10].T.astype(np.uint8).tobytes()),i=put(sp(d(ix)))));t0=t1
COR={'teto':[6.5,6.3,5.9],'fita':[3.6,2.9,2.0],'prat':[3,2.4,1.65],'janela':[.80,.98,1.22],'tela':[.30,.62,1.1],'vao':[1.6,2,2.6],'jfrente':[.90,1.05,1.25]}
for nm,L in g.EMI:
    for b in L:H['emi'].append([*map(float,b),*COR[nm]])
for z0,z1 in((-5.0,-1.4),(-.4,3.2)):
    for k in range(7):H['emi'].append([-g.X+.05,3.35,z0+(z1-z0)*k/6,.06,1.16,.04,.012,.012,.014])
    for y in(2.80,3.35,3.90):H['emi'].append([-g.X+.05,y,(z0+z1)/2,.06,.05,z1-z0,.012,.012,.014])
j=json.dumps(H,separators=(',',':')).encode();j+=b' '*((-(len(j)+4))%4);raw=struct.pack('<I',len(j))+j+b''.join(B);open(OUT+'garagem.bin','wb').write(gzip.compress(raw,9));open(OUT+'garagem.raw','wb').write(raw);print('malha',len(raw),os.path.getsize(OUT+'garagem.bin'),sum(q['m']//3 for q in H['m']))

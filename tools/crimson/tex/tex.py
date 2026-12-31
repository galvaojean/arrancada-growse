# texturas repetíveis da garagem, geradas por ruído periódico
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
rng=np.random.default_rng(7)
def ruido(n,b,s=None,an=(1,1)):
    r=np.random.default_rng(s if s is not None else rng.integers(1e9));f=np.fft.fft2(r.standard_normal((n,n)));k=np.fft.fftfreq(n)*n;kx,ky=np.meshgrid(k*an[0],k*an[1]);m=np.sqrt(kx**2+ky**2);m[0,0]=1;a=m**(-b/2);a[0,0]=0
    v=np.real(np.fft.ifft2(f*a));return (v-v.mean())/v.std()
def faixa(n,lo,hi,s):
    r=np.random.default_rng(s);f=np.fft.fft2(r.standard_normal((n,n)));k=np.fft.fftfreq(n)*n;kx,ky=np.meshgrid(k,k);m=np.sqrt(kx**2+ky**2);v=np.real(np.fft.ifft2(f*((m>lo)&(m<hi))));return v/v.std()
def salva(a,nm,q=88):
    a=np.clip(a,0,1);s=np.where(a<=.0031308,a*12.92,1.055*a**(1/2.4)-.055);Image.fromarray((s*255+.5).astype(np.uint8)).save(nm+'.jpg',quality=q)
rgb=lambda g,c:g[...,None]*np.array(c)[None,None]
n=1024
# concreto de parede: 2,4 m; juntas de forma e furos
g=.34*(1+.10*ruido(n,2.6,1)+.05*ruido(n,1.2,2)+.03*faixa(n,120,500,3));esc=np.clip(ruido(n,2.8,4,(3,.5))-.6,0,2);g*=1-.10*esc
por=faixa(n,60,160,5);g*=np.where(por>2.75,.45,1)
yy,xx=np.mgrid[0:n,0:n]/n
def linha(u,w):return np.exp(-(np.minimum(u%1,1-u%1)/w)**2)
g*=1-.55*np.clip(linha(yy*2,.0035)+linha(xx,.0018),0,1);g*=1-.06*np.sin(yy*np.pi*2*16)*0
for cx in(.17,.83):
    for cy in(.12,.38,.62,.88):
        d=np.hypot(xx-cx,yy-cy);g*=np.where(d<.0095,.35,1)*(1-.35*np.exp(-((d-.011)/.0022)**2))
salva(rgb(g,(1.0,.985,.95)),'concreto')
# piso de concreto polido: 4 m, com junta serrada e manchas
g=.155*(1+.17*ruido(n,2.9,11)+.07*ruido(n,1.6,12)+.035*faixa(n,150,500,13));man=np.clip(ruido(n,3.2,14)-1.0,0,2);g*=1-.22*man
for s in range(5):
    r=np.random.default_rng(40+s);im=Image.new('L',(n,n),0);d=ImageDraw.Draw(im);x,y=r.integers(0,n,2);an=r.uniform(0,6.28);P=[(x,y)]
    for _ in range(60):an+=r.normal(0,.35);x+=9*np.cos(an);y+=9*np.sin(an);P.append((x,y))
    d.line(P,fill=255,width=1);c=np.asarray(im.filter(ImageFilter.GaussianBlur(.7)))/255.;g*=1-.55*c
g*=1-.75*np.clip(linha(yy,.0016)+linha(xx,.0016),0,1)
salva(rgb(g,(1.0,.99,.965)),'piso')
rg=.30+.10*ruido(n,2.7,21)+.05*faixa(n,30,200,22)+.18*np.clip(man,0,1)
Image.fromarray((np.clip(rg,.12,.8)*255).astype(np.uint8)).resize((512,512)).save('piso_r.jpg',quality=85)
# tijolo aparente: 1,92 m x 1,92 m (8 x 24 fiadas de 8 cm)
bw,bh=8,24;ro=np.floor(yy*bh);of=(ro%2)*.5;ux=xx*bw+of;co=np.floor(ux)%bw;fx=ux%1;fy=(yy*bh)%1;ID=(ro*bw+co).astype(int);r=np.random.default_rng(3);tn=r.normal(0,1,(bw*bh,3))
bx=np.minimum(fx,1-fx)*.24;by=np.minimum(fy,1-fy)*.08;w1=.0007*ruido(n,1.4,31);d=np.minimum(bx,by)+w1;mm=np.clip((d-.0042)/.0022,0,1);mm=mm*mm*(3-2*mm)
base=np.stack([.205+.045*tn[ID,0],.066+.014*tn[ID,0]+.008*tn[ID,1],.040+.008*tn[ID,0]+.006*tn[ID,2]],-1);tex=1+.12*ruido(n,1.5,32)+.10*faixa(n,40,300,33);esc=np.where(tn[ID,1]>1.2,.62,1);base=np.clip(base,.02,1)*(tex*esc)[...,None]
arg=.17*(1+.10*ruido(n,1.4,34));sombra=1-.38*np.exp(-np.clip(d-.004,0,1)/.004)*(fy<.5);out=base*mm[...,None]*sombra[...,None]+rgb(arg,(1,.95,.88))*(1-mm)[...,None]*.8
salva(out,'tijolo')
# piso emborrachado de encaixe: 0,8 m (2 x 2 placas de 40 cm) com botões
u,v=(xx*2)%1,(yy*2)%1;g=.030*(1+.10*ruido(n,1.4,51)+.08*faixa(n,150,500,52));k=10;a,b=(u*k)%1-.5,(v*k)%1-.5;r_=np.hypot(a,b);bot=np.clip((.36-r_)/.05,0,1);luz=np.clip((-(a)-(b))*1.3,-1,1)*np.exp(-((r_-.35)/.055)**2);g=g*(1+.25*bot)+luz*.020
e=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v));g*=np.where(e<.0045,.25,1);g*=1+.10*np.where((np.floor(xx*2)+np.floor(yy*2))%2>0,1,-1)*.5
salva(rgb(np.clip(g,.003,1),(1,1,1.03)),'borracha',90)
# madeira: 1,2 m
v=yy*6;tb=np.floor(v);r=np.random.default_rng(9);sh=r.uniform(0,1,7)[tb.astype(int)];an=ruido(n,2.0,61,(1.3,.06));ve=.5+.5*np.sin((an*1.6+sh*9)*2.4);g=.62+.20*ve+.07*ruido(n,1.2,62,(1,.05))+.12*(sh-.5);g*=1-.6*linha(v,.012);salva(rgb(g,(.36,.20,.095)),'madeira')
# tinta lisa com leve sujeira (multiplica a cor da peça)
g=.86*(1+.045*ruido(512,2.4,71)+.025*faixa(512,60,250,72));ar=faixa(512,40,120,73);g*=np.where(ar>3.1,.8,1);salva(rgb(g,(1,1,1)),'liso',86)
# placas
A=Image.new('RGB',(1024,1024),'#101014');D=ImageDraw.Draw(A);F=lambda f,s:ImageFont.truetype(f+'.ttf',s)
def cx(x,y,w,h,bg,tx,sub=None,fg='#fff',ft='x9',sz=None):
    D.rectangle((x,y,x+w,y+h),fill=bg);s=sz or int(h*.5)
    while D.textlength(tx,F(ft,s))>w*.88:s-=2
    D.text((x+w/2,y+h*(.40 if sub else .5)),tx,fill=fg,font=F(ft,s),anchor='mm')
    if sub:
        q=int(h*.17)
        while D.textlength(sub,F('c7',q))>w*.88:q-=1
        D.text((x+w/2,y+h*.78),sub,fill=fg,font=F('c7',q),anchor='mm')
cx(0,0,1024,200,'#f2c31a','GROWSE PNEUS','Grip que não solta','#111')
cx(0,204,1024,200,'#12275e','ESTÉTICA GROWSE','Brilho de vitrine')
cx(0,408,508,200,'#f1ede4','SUA MARCA AQUI','Anuncie com a Growse Mkt','#1a1a1e')
cx(516,408,508,200,'#c9281a','GROWSE MKT','Marketing em alta rotação')
cx(0,612,250,300,'#d21f16','EXTINTOR','Mantenha livre');cx(254,612,250,300,'#0f7a3d','SAÍDA','Emergência');cx(508,612,250,300,'#f2c31a','ATENÇÃO','Elevador em uso','#111');cx(762,612,262,300,'#e9e4d8','GROWSE','Box 01','#c9281a')
D.rectangle((0,916,1024,1024),fill='#0b0b0d')
for i in range(-2,26):
    D.polygon([(i*44,916),(i*44+22,916),(i*44+22+54,970),(i*44+54,970)],fill='#e9b414')
D.ellipse((8,974,56,1022),fill='#f4f1ea');D.line((32,998,32,980),fill='#111',width=3);D.line((32,998,46,1004),fill='#111',width=3)
cx(64,974,300,48,'#c9a06a','FRÁGIL','','#4a2f14','c8',30);cx(370,974,300,48,'#b98f58','GROWSE PEÇAS',None,'#3a2410','c8',30)
D.rectangle((676,974,1024,1022),fill='#16181d')
A.save('placas.jpg',quality=90)

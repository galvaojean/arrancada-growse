// Escultor de carros: forma contínua (campo de distância) + recortes exatos (vidro, farol, grade, caixa de roda) + frisos de porta.
export const lp=(a,b,t)=>a+(b-a)*t,cl=(x,a,b)=>x<a?a:x>b?b:x,ss=(a,b,x)=>{x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x)};
export const smax=(a,b,k)=>{const h=Math.max(k-Math.abs(a-b),0)/k;return Math.max(a,b)+h*h*h*k/6},smin=(a,b,k)=>-smax(-a,-b,k);
// curva suave monótona por pontos [x,y]
export function curve(P,sg){if(sg==null)sg=curve.sg||0;P=P.slice().sort((a,b)=>a[0]-b[0]);const n=P.length,m=Array(n).fill(0),d=[];for(let i=0;i<n-1;i++)d.push((P[i+1][1]-P[i][1])/(P[i+1][0]-P[i][0]));m[0]=d[0];m[n-1]=d[n-2];for(let i=1;i<n-1;i++){if(d[i-1]*d[i]<=0)m[i]=0;else{const h0=P[i][0]-P[i-1][0],h1=P[i+1][0]-P[i][0],w1=2*h1+h0,w2=h1+2*h0;m[i]=(w1+w2)/(w1/d[i-1]+w2/d[i])}}
 const f=x=>{if(x<=P[0][0])return P[0][1]+m[0]*(x-P[0][0])*0;if(x>=P[n-1][0])return P[n-1][1];let i=0;while(x>P[i+1][0])i++;const h=P[i+1][0]-P[i][0],t=(x-P[i][0])/h,t2=t*t,t3=t2*t;return(2*t3-3*t2+1)*P[i][1]+(t3-2*t2+t)*h*m[i]+(-2*t3+3*t2)*P[i+1][1]+(t3-t2)*h*m[i+1]};
 const a=P[0][0],b=P[n-1][0],N=1200,T=new Float64Array(N+2);for(let i=0;i<=N+1;i++)T[i]=f(a+(b-a)*i/N);const k=N/(b-a);if(sg){const w=Math.round(sg*k),G=[];let t=0;for(let i=-3*w;i<=3*w;i++){const v=Math.exp(-.5*(i/w)**2);G.push(v);t+=v}const S=T.slice(),at=i=>i<0?2*S[0]-S[Math.min(N,-i)]:i>N?2*S[N]-S[Math.max(0,2*N-i)]:S[i];for(let i=0;i<=N;i++){let v=0;for(let j=-3*w;j<=3*w;j++)v+=at(i+j)*G[j+3*w];T[i]=v/t}T[N+1]=T[N]}return x=>{const u=(x-a)*k;if(u<=0)return T[0];if(u>=N)return T[N];const i=u|0;return T[i]+(T[i+1]-T[i])*(u-i)}}
// distância com sinal a um polígono (negativa dentro), cantos arredondados com raio r
export function poly(P,r=0){const n=P.length;return(x,y)=>{let d=1e9,s=1;for(let i=0,j=n-1;i<n;j=i++){const ex=P[j][0]-P[i][0],ey=P[j][1]-P[i][1],wx=x-P[i][0],wy=y-P[i][1],t=cl((wx*ex+wy*ey)/(ex*ex+ey*ey||1e-9),0,1),bx=wx-ex*t,by=wy-ey*t,q=bx*bx+by*by;if(q<d)d=q;const c1=y>=P[i][1],c2=y<P[j][1],c3=ex*wy>ey*wx;if(c1&&c2&&c3||!c1&&!c2&&!c3)s=-s}return s*Math.sqrt(d)-r}}
const shrink=(P,r)=>{if(!r)return P;const n=P.length;let A=0;for(let i=0;i<n;i++){const a=P[i],b=P[(i+1)%n];A+=a[0]*b[1]-b[0]*a[1]}const s=A>0?1:-1;return P.map((p,i)=>{const a=P[(i+n-1)%n],b=P[(i+1)%n];let ux=p[0]-a[0],uy=p[1]-a[1],vx=b[0]-p[0],vy=b[1]-p[1];const ul=Math.hypot(ux,uy)||1,vl=Math.hypot(vx,vy)||1;ux/=ul;uy/=ul;vx/=vl;vy/=vl;let nx=-uy-vy,ny=ux+vx;const l=Math.hypot(nx,ny)||1;nx/=l;ny/=l;const c=Math.max(.4,-uy*nx+ux*ny);return[p[0]+nx*r/c*s,p[1]+ny*r/c*s]})};
export const rpoly=(P,r)=>poly(shrink(P,r),r);

export function field(D){
 const T=curve(D.top),Rf=curve(D.roof),W=curve(D.plan),Nx=curve(D.nose),Tx=curve(D.tail),Bt=curve(D.bot),Sc=curve(D.sec||[[.15,.93],[.3,.975],[.5,1],[.68,.995],[.85,.97],[1.05,.93]]),Gw=curve(D.gw),
  ax=[D.xf,D.xr],Ra=D.R+(D.gap||.045),hw=D.hw,fc=D.fc||[.10,.16],rc=D.rc||[.07,.12],k=D.k||{},kst=k.st||.07,kfs=k.fs||.2,kft=k.ft||.12,krs=k.rs||.16,krt=k.rt||.08,kb=k.b||.06,
  c0=D.cowl,h0=D.header,b1=D.bltop,b0=D.blbase,nl=(a,b,s)=>{let dx=b[0]-a[0],dy=b[1]-a[1];const l=Math.hypot(dx,dy);return[s*dy/l,-s*dx/l]};
 let nw=nl(c0,h0,1);if(nw[1]<0)nw=[-nw[0],-nw[1]];let nb=nl(b0,b1,1);if(nb[0]>0)nb=[-nb[0],-nb[1]];
 const wcv=D.wcv||.16,bcv=D.bcv||.12,lean=D.lean||.36,gcv=D.gcv||.12,crown=D.crown||.05,rcr=D.rcr||.07,kg=k.g||.09,kgr=k.gr||.13,kgw=k.gw||.09,kj=k.j||.025,yb=D.yb;
 const fl=D.flare||.018,flw=D.flw||.075;
 const low=(x,y,z)=>{const u=z/hw,u2=u*u;let w=W(x)*Sc(y);for(const a of ax){const d=Math.hypot(x-a,y-D.R)-Ra;if(d>-.12&&d<.3)w+=(a==D.xr&&D.flr||fl)*Math.exp(-((d-.015)/flw)*((d-.015)/flw))*ss(D.flt||1.02,(D.flt||1.02)-.25,y)*(d<.015?1:1)}
  if(D.line)for(const L of D.line){const yy=L.y+(L.s||0)*x,q=y-yy;w+=L.d*Math.exp(-Math.abs(q)/(q>0?L.h:L.h*1.6))*ss(L.x0,L.x0+.4,x)*ss(L.x1,L.x1-.4,x)}
  if(D.waist)w-=D.waist*Math.exp(-Math.pow((y-(D.wy||.5))/(D.wh||.13),2))*ss(D.xr+Ra+.02,D.xr+Ra+.3,x)*ss(D.xf-Ra-.02,D.xf-Ra-.3,x);
  const s=z-w;let tp=T(x)-crown*u2;if(D.bulge){const b=D.bulge;tp+=b.h*Math.exp(-Math.pow(z/b.w,6))*ss(b.x0,b.x0+.3,x)*ss(b.x1,b.x1-.35,x)}if(D.crest){const b=D.crest;tp+=b.h*Math.exp(-Math.pow((z-b.z)/b.w,2))*ss(b.x0,b.x0+.4,x)*(b.x1==null?1:ss(b.x1,b.x1-.4,x))}
  if(D.canal)for(const b of D.canal)tp-=b.h*Math.exp(-Math.pow((z-b.z-(b.s||0)*(x-1))/b.w,2))*ss(b.x0,b.x0+.4,x)*ss(b.x1,b.x1-.3,x);if(D.hip){const b=D.hip;tp+=b.h*Math.exp(-Math.pow((x-b.x)/b.w,2))*ss(.45,.85,u)}
  const t=y-tp,f=x-(Nx(y)-fc[0]*u2-fc[1]*u2*u2*u2),r=(Tx(y)+rc[0]*u2+rc[1]*u2*u2*u2)-x,b=Bt(x)-y;
  let F=smax(s,t,kst);F=smax(F,f,lp(kfs,kft,ss(.35,.75,y)*ss(.75,.3,u)));F=smax(F,r,lp(krs,krt,ss(.35,.8,y)*ss(.75,.3,u)));return smax(F,b,kb)};
 const gh=(x,y,z)=>{const u=z/hw,dy=y-yb,s=(z-(Gw(x)-lean*dy-gcv*dy*Math.abs(dy)))*(1/Math.sqrt(1+lean*lean)),t=y-(Rf(x)-rcr*u*u),w=(x+wcv*u*u-c0[0])*nw[0]+(y-c0[1])*nw[1],b=(x-bcv*u*u-b0[0])*nb[0]+(y-b0[1])*nb[1];
  let F=smax(smax(w,b,.02),s,kg);F=smax(F,t,kgr);return smax(F,Math.min(T(x),yb+.1)-.09-y,.02)};
 const pk=(D.pocket||[]).map(p=>({q:rpoly(p.P,p.r||.02),d:p.d,f:p.f,x:p.x||0}));
 const rl=(D.relevo||[]).map(p=>({q:rpoly(p.P,p.r||.02),d:p.d,f:p.f,x:p.x||0}));
 const F=(x,y,z)=>{let v=smin(low(x,y,z),gh(x,y,z),kj);if(D.bed){const b=D.bed,q=Math.max(Math.abs(x-b.x)-b.lx,Math.abs(z)-b.w,b.y-y);v=smax(v,-q,.03)}if(D.add)v=D.add(x,y,z,v,{smin,smax,ss,cl});
  for(const p of pk){if(p.f==0){if(z<.45)continue;const q=p.q(x,y);if(q<.05){const d=p.d*(p.x0!=null?ss(p.x0,p.x1,x):1);v=smax(v,Math.min(-q,v+d),.014)}continue}if(p.f==2){if(y<p.x)continue;const q=p.q(z,x);if(q<.05)v=smax(v,Math.min(-q,v+p.d),.014);continue}if(p.f>0?x<p.x:x>p.x)continue;const q=p.q(z,y);if(q<.05)v=smax(v,Math.min(-q,v+p.d),.014)}
  for(const p of rl){if(p.f>0?x<p.x:x>p.x)continue;const q=p.q(z,y);if(q<.06)v=smin(v,smax(q,v-p.d,.03),.012)}return v};
 return{F,low,gh,T,Rf,W,Nx,Tx,Ra,nw,nb}}

export function sculpt(D,h=.022){
 const S=field(D),F=S.F,x0=D.xmin-.08,x1=D.xmax+.08,y0=D.ride-.06,y1=D.H+.08,z0=-h*2,z1=D.hw+.12,nx=Math.ceil((x1-x0)/h)+1,ny=Math.ceil((y1-y0)/h)+1,nz=Math.ceil((z1-z0)/h)+1,V=new Float32Array(nx*ny*nz),id=(i,j,k)=>i+nx*(j+ny*k);
 for(let k=0;k<nz;k++)for(let j=0;j<ny;j++)for(let i=0;i<nx;i++)V[id(i,j,k)]=F(x0+i*h,y0+j*h,Math.abs(z0+k*h));
 const I=new Int32Array(nx*ny*nz).fill(-1),P=[],E=[[0,1],[2,3],[4,5],[6,7],[0,2],[1,3],[4,6],[5,7],[0,4],[1,5],[2,6],[3,7]],g=(p,e=.0025)=>{const a=F(p[0]+e,p[1],Math.abs(p[2]))-F(p[0]-e,p[1],Math.abs(p[2])),b=F(p[0],p[1]+e,Math.abs(p[2]))-F(p[0],p[1]-e,Math.abs(p[2])),c=F(p[0],p[1],Math.abs(p[2]+e))-F(p[0],p[1],Math.abs(p[2]-e));return[a/2/e,b/2/e,c/2/e]};
 const proj=(p,n=4)=>{for(let i=0;i<n;i++){const v=F(p[0],p[1],Math.abs(p[2])),q=g(p),l=q[0]*q[0]+q[1]*q[1]+q[2]*q[2]||1,m=cl(v/l,-.03,.03);p[0]-=q[0]*m;p[1]-=q[1]*m;p[2]-=q[2]*m}return p};
 for(let k=0;k<nz-1;k++)for(let j=0;j<ny-1;j++)for(let i=0;i<nx-1;i++){let s=0;const v=[];for(let m=0;m<8;m++){const d=V[id(i+(m&1),j+(m>>1&1),k+(m>>2))];v.push(d);if(d<0)s++}if(!s||s==8)continue;let x=0,y=0,z=0,t=0;for(const[u,w]of E)if((v[u]<0)!=(v[w]<0)){const e=v[u]/(v[u]-v[w]);x+=lp(u&1,w&1,e);y+=lp(u>>1&1,w>>1&1,e);z+=lp(u>>2,w>>2,e);t++}
  const p=[x0+(i+x/t)*h,y0+(j+y/t)*h,z0+(k+z/t)*h];proj(p);I[id(i,j,k)]=P.length;P.push(p)}
 const X=[];for(let k=1;k<nz-1;k++)for(let j=1;j<ny-1;j++)for(let i=1;i<nx-1;i++){const d=V[id(i,j,k)]<0,Q=(o,a,b,c,e)=>{if(d==(V[o]<0))return;const A=I[a],B=I[b],C=I[c],K=I[e];if(A<0||B<0||C<0||K<0)return;const q=(u,w)=>{const m=P[u],n=P[w];return(m[0]-n[0])**2+(m[1]-n[1])**2+(m[2]-n[2])**2},t=q(A,C)<=q(B,K)?[A,B,C,A,C,K]:[A,B,K,B,C,K];if(d)X.push(...t);else X.push(t[0],t[2],t[1],t[3],t[5],t[4])};
  Q(id(i+1,j,k),id(i,j-1,k-1),id(i,j,k-1),id(i,j,k),id(i,j-1,k));Q(id(i,j+1,k),id(i-1,j,k-1),id(i-1,j,k),id(i,j,k),id(i,j,k-1));Q(id(i,j,k+1),id(i-1,j-1,k),id(i,j-1,k),id(i,j,k),id(i-1,j,k))}
 return{S,F,P,X,grad:g,proj}}

// malha com regiões: tri=[a,b,c,região]
export class Mesh{constructor(P,X,r=0){this.P=P;this.T=[];for(let i=0;i<X.length;i+=3)this.T.push([X[i],X[i+1],X[i+2],r])}
 // corta por g(p)=0 e marca o lado negativo com a região nova; keep(p,n,região) limita onde o corte vale
 cut(g,to,proj,only){const P=this.P,G=new Float64Array(P.length);for(let i=0;i<P.length;i++)G[i]=g(P[i]);const C=new Map(),O=[],E=1e-4;for(let i=0;i<G.length;i++)if(Math.abs(G[i])<E)G[i]=G[i]<0?-E:E;
  const mid=(a,b)=>{const k=a<b?a*1e7+b:b*1e7+a;let m=C.get(k);if(m!=null)return m;let A=P[a],B=P[b],ga=G[a],gb=G[b],t=.5,p,lo=0,hi=1,sa=ga;for(let i=0;i<5;i++){t=lo+(hi-lo)*(sa/(sa-gb));t=cl(t,lo,hi);p=[lp(A[0],B[0],t),lp(A[1],B[1],t),lp(A[2],B[2],t)];const v=g(p);if(Math.abs(v)<2e-5)break;if((v<0)==(ga<0)){lo=t;sa=v}else{hi=t;gb=v}}m=P.length;P.push(p);C.set(k,m);return m};
  for(const t of this.T){if(only&&!only(t,P)){O.push(t);continue}const s=[G[t[0]]<0,G[t[1]]<0,G[t[2]]<0],n=s[0]+s[1]+s[2];if(n==0){O.push(t);continue}if(n==3){O.push([t[0],t[1],t[2],to]);continue}const o=n==1?s.indexOf(true):s.indexOf(false),a=t[o],b=t[(o+1)%3],c=t[(o+2)%3],ab=mid(a,b),ac=mid(a,c),r1=n==1?to:t[3],r2=n==1?t[3]:to;O.push([a,ab,ac,r1],[ab,b,c,r2],[ab,c,ac,r2])}
  this.T=O;return this}}

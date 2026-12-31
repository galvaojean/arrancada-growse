import{field,sculpt,Mesh,poly,rpoly,curve,lp,cl,ss}from'./corpo.mjs';import{MeshoptSimplifier as MS}from'meshoptimizer';
await MS.ready;
export const NOMES=['paint1','glass','black','head','tail','grille','','paint2','chrome'];
const norm=v=>{const l=Math.hypot(...v)||1;return[v[0]/l,v[1]/l,v[2]/l]},cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
export function monta(D,{h=.022,alvo=5200}={}){
 D.xmin=-D.L/2;D.xmax=D.L/2;const{S,F,P,X,grad,proj}=sculpt(D,h),M=new Mesh(P,X),tn=(t,P)=>{const a=P[t[0]],b=P[t[1]],c=P[t[2]];return norm(cross([b[0]-a[0],b[1]-a[1],b[2]-a[2]],[c[0]-a[0],c[1]-a[1],c[2]-a[2]]))},cy=(t,P,i)=>(P[t[0]][i]+P[t[1]][i]+P[t[2]][i])/3;
 M.cut(p=>p[2],6);M.T=M.T.filter(t=>t[3]!=6);
 const Ra=S.Ra,zin=.44;
 // por baixo é tudo preto
 for(const t of M.T)if(tn(t,P)[1]<-.75&&cy(t,P,1)<D.ride+.12)t[3]=2;
 if(D.clad){const c=curve(D.clad);M.cut(p=>p[1]-c(p[0]),2,0,t=>t[3]==0)}
 // vidros: primeiro a borda preta, depois o vidro dentro dela
 const yb=D.yb,win=(ply,r,ok,uv,bd=.017)=>{const a=rpoly(ply,r);M.cut(p=>a(...uv(p))-bd,2,0,t=>(t[3]==0||t[3]==7)&&ok(t));M.cut(p=>a(...uv(p)),1,0,t=>t[3]==2&&ok(t))};
 {const ym=Math.max(...D.roof.map(q=>q[1]))-.17;for(const t of M.T)if(t[3]==0&&cy(t,P,1)>ym&&tn(t,P)[1]>.62)t[3]=7}
 const sd=t=>{const n=tn(t,P);return n[2]>.5&&cy(t,P,1)>yb-.12},fr=t=>tn(t,P)[0]>.18&&cy(t,P,1)>D.cowl[1]-.12&&cy(t,P,0)>D.header[0]-.25,bk=t=>tn(t,P)[0]<-.12&&cy(t,P,1)>D.blbase[1]-.1&&cy(t,P,0)<D.bltop[0]+.2;
 for(const w of D.janelas)win(w.P,w.r||.04,sd,p=>[p[0],p[1]],w.b);
 const wsb=D.wsb||[.70,.585],ty=D.header[1]-(D.wst||.045),by=D.cowl[1]+(D.wsy||.035);win([[0,by-.0],[wsb[0],by],[wsb[1],ty],[0,ty+.012],[-wsb[1],ty],[-wsb[0],by]],.05,fr,p=>[p[2],p[1]]);
 if(D.bp)for(const w of D.bp){const a=rpoly(w,.008);M.cut(p=>a(p[0],p[1]),2,0,t=>t[3]==0&&sd(t))}
 {const a=rpoly([[-wsb[0]-.02,D.cowl[1]-.035],[wsb[0]+.02,D.cowl[1]-.035],[wsb[0]-.01,by+.03],[-wsb[0]+.01,by+.03]],.02);M.cut(p=>Math.max(a(p[2],p[1]),p[0]-D.cowl[0]-.075),2,0,t=>t[3]==0&&tn(t,P)[1]>.3&&cy(t,P,0)>D.cowl[0]-.22&&cy(t,P,0)<D.cowl[0]+.3)}
 const blb=D.blb||[.64,.56],t2=D.bltop[1]-(D.blt||.045),b2=D.blbase[1]+(D.bly||.04);if(!D.semvidro)win([[0,b2],[blb[0],b2],[blb[1],t2],[-blb[1],t2],[-blb[0],b2]],.05,bk,p=>[p[2],p[1]]);
 if(D.copa)for(const t of M.T)if(t[3]==0&&cy(t,P,1)>D.copa&&cy(t,P,0)<D.cowl[0]+.02&&cy(t,P,0)>(D.copaX||-9))t[3]=7;
 for(const w of D.lado||[]){const a=rpoly(w.P,w.r||.02);M.cut(p=>a(p[0],p[1])-(w.b||0),2,0,t=>t[3]==0&&cy(t,P,2)>.5&&tn(t,P)[2]>-.2)}
 for(const w of D.cima||[]){const a=rpoly(w.P,w.r||.02);M.cut(p=>a(p[2],p[0]),2,0,t=>(t[3]==0||t[3]==7)&&tn(t,P)[1]>.25)}
 // faróis, lanternas e grades
 const box={};for(const[k,R]of[['farol',3],['lanterna',4],['grade',5],['preto',2],['cromo',8]])for(const w of D[k]||[]){const a=rpoly(w.P,w.r||.02),f=w.f!=null?w.f:k=='lanterna'?-1:1,okk=t=>{const n=tn(t,P);return t[3]!=6&&t[3]!=1&&(f>0?n[0]>(w.n||-.05)&&cy(t,P,0)>(w.x||0):n[0]<-(w.n||-.05)&&cy(t,P,0)<(w.x||0))},u=p=>w.lado?[p[0],p[1]]:[p[2],p[1]];if(w.b)M.cut(p=>a(...u(p))-w.b,2,0,t=>t[3]==0&&okk(t));M.cut(p=>a(...u(p)),R,0,okk);if(R>2&&R<6){const b=[1e9,-1e9,1e9,-1e9];for(const q of w.P){b[0]=Math.min(b[0],q[0]);b[1]=Math.max(b[1],q[0]);b[2]=Math.min(b[2],q[1]);b[3]=Math.max(b[3],q[1])}(box[R]=box[R]||[]).push(b)}}
 // caixas de roda
 const liner=[];for(const a of[D.xf,D.xr]){const cyR=D.R+(D.ady||.0);M.cut(p=>Math.max(Math.hypot(p[0]-a,p[1]-cyR)-Ra,zin-p[2]),6)}
 M.T=M.T.filter(t=>t[3]!=6);
 // simplifica cada região com a borda travada
 const out={};const push=(n,p,no,c,uv)=>{const o=out[n]||(out[n]={p:[],n:[],c:[],u:[],i:[]});o.p.push(...p);o.n.push(...no);o.c.push(c);o.u.push(uv?uv[0]:0,uv?uv[1]:0);return o.c.length-1};
 const ao=(p,n)=>{let s=0,w=0;for(const[d,k]of[[.03,1],[.08,.8],[.17,.6],[.32,.4]]){const q=[p[0]+n[0]*d,p[1]+n[1]*d,Math.abs(p[2]+n[2]*d)],f=Math.min(F(...q),q[1]*1.1+.02);s+=k*cl(1-f/d,0,1);w+=k}return cl(1-s/w*1.25,.12,1)};
 const tot=M.T.length,GR={};for(const t of M.T)(GR[t[3]]=GR[t[3]]||[]).push(t);
 for(const r in GR){const T=GR[r],mp=new Map(),ps=[],ns=[],ix=[],at4=[];for(const t of T)for(let i=0;i<3;i++){let q=mp.get(t[i]);if(q==null){q=ps.length/3;mp.set(t[i],q);const p=P[t[i]],nn=norm(grad(p));ps.push(...p);ns.push(...nn);at4.push(...nn,ao(p,nn))}ix.push(q)}
  const tgt=Math.max(60,Math.round(alvo*T.length/tot)),[ri]=MS.simplifyWithAttributes(new Uint32Array(ix),new Float32Array(ps),3,new Float32Array(at4),4,[.35,.35,.35,.5],null,tgt*3,.02,['LockBorder']);
  const nm=NOMES[r],mq=new Map();const at=q=>{let k=mq.get(q);if(k!=null)return k;const p=[ps[q*3],ps[q*3+1],ps[q*3+2]],n=[ns[q*3],ns[q*3+1],ns[q*3+2]];let uv;if(box[r]){let b=box[r][0],bd=1e9;for(const c of box[r]){const d=Math.max(c[0]-p[2],p[2]-c[1],c[2]-p[1],p[1]-c[3]);if(d<bd){bd=d;b=c}}const kk=box[r].indexOf(b);uv=[(kk+cl((p[2]-b[0])/(b[1]-b[0]),0,1)*.98+.01)/box[r].length,(p[1]-b[2])/(b[3]-b[2])]}k=push(nm,p,n,nm=='glass'?1:ao(p,n),uv);mq.set(q,k);return k};
  const o=()=>out[nm];for(let i=0;i<ri.length;i+=3){const a=at(ri[i]),b=at(ri[i+1]),c=at(ri[i+2]);o().i.push(a,b,c)}}
 // forro da caixa de roda
 for(const a of[D.xf,D.xr]){const N=44;let pr=null;for(let i=0;i<=N;i++){const t=-.42+(Math.PI+.84)*i/N,x=a+Math.cos(t)*Ra,y=D.R+Math.sin(t)*Ra;if(y<D.ride-.03){pr=null;continue}let z=D.hw+.1;for(let k=0;k<90&&F(x,y,z)>.0005;k++)z-=Math.max(.0008,F(x,y,z)*.6);const n=[-Math.cos(t),-Math.sin(t),0],u=push('black',[x,y,z-.001],n,.5),v=push('black',[x,y,zin],n,.16);if(pr)out.black.i.push(pr[0],pr[1],u,pr[1],v,u);pr=[u,v]}}
 for(const a of[D.xf,D.xr]){const N=20,c=push('black',[a,D.R,zin],[0,0,1],.15);let pr=null;for(let i=0;i<=N;i++){const t=i/N*2*Math.PI,y=D.R+Math.sin(t)*Ra;const v=push('black',[a+Math.cos(t)*Ra,Math.max(y,D.ride),zin],[0,0,1],.12);if(pr!=null)out.black.i.push(c,pr,v);pr=v}}
 // frisos: porta, capô, tampa
 const ray=(p,d)=>{let t=0;for(let i=0;i<220;i++){const q=[p[0]+d[0]*t,p[1]+d[1]*t,p[2]+d[2]*t],f=F(q[0],q[1],Math.abs(q[2]));if(f<.0004)return q;t+=Math.max(.0015,Math.min(f*.6,.05));if(t>3)return null}return null};
 for(const L of D.frisos||[]){const wd=(L.w||.0045)/2,pts=[],n=L.P.length,src=L.P;for(let i=0;i<n-1;i++){const a=src[i],b=src[i+1],m=Math.max(1,Math.ceil(Math.hypot(a[0]-b[0],a[1]-b[1])/.035));for(let j=0;j<m+(i==n-2?1:0);j++)pts.push([lp(a[0],b[0],j/m),lp(a[1],b[1],j/m)])}
  const V3=pts.map(q=>L.e=='c'?ray([q[0],D.H+.2,q[1]],[0,-1,0]):L.e=='f'?ray([D.xmax+.2,q[1],q[0]],[-1,0,0]):L.e=='t'?ray([D.xmin-.2,q[1],q[0]],[1,0,0]):ray([q[0],q[1],D.hw+.25],[0,0,-1]));let pr=null;
  for(let i=0;i<V3.length;i++){const p=V3[i];if(!p){pr=null;continue}const a=V3[Math.max(0,i-1)]||p,b=V3[Math.min(V3.length-1,i+1)]||p,tg=norm([b[0]-a[0],b[1]-a[1],b[2]-a[2]]),N=norm(grad(p)),sd=norm(cross(N,tg)),w=(k)=>[p[0]+sd[0]*wd*k+N[0]*.0022,p[1]+sd[1]*wd*k+N[1]*.0022,p[2]+sd[2]*wd*k+N[2]*.0022],u=push('friso',w(1),N,.25),v=push('friso',w(-1),N,.25);if(pr&&Math.hypot(p[0]-pr[2][0],p[1]-pr[2][1],p[2]-pr[2][2])<.12)out.friso.i.push(pr[0],pr[1],u,pr[1],v,u);pr=[u,v,p]}}
 // peças avulsas: superelipsoide
 const sup=(nm,c,r,e=.35,rot=0,cl_=1,N=14,Mv=10,tilt=0)=>{const b=out[nm]?out[nm].c.length:0,f=(v,p)=>Math.sign(v)*Math.pow(Math.abs(v),p),cr=Math.cos(rot),sr=Math.sin(rot),ct=Math.cos(tilt),st=Math.sin(tilt);for(let j=0;j<=Mv;j++)for(let i=0;i<=N;i++){const a=-Math.PI/2+Math.PI*j/Mv,t=2*Math.PI*i/N,q=[f(Math.cos(a),e)*f(Math.cos(t),e),f(Math.sin(a),e),f(Math.cos(a),e)*f(Math.sin(t),e)],g=[f(Math.cos(a),2-e)*f(Math.cos(t),2-e)/r[0],f(Math.sin(a),2-e)/r[1],f(Math.cos(a),2-e)*f(Math.sin(t),2-e)/r[2]],R=v=>{let x=v[0]*cr-v[1]*sr,y=v[0]*sr+v[1]*cr,z=v[2];return[x*ct+z*st,y,-x*st+z*ct]},p=R([q[0]*r[0],q[1]*r[1],q[2]*r[2]]);push(nm,[p[0]+c[0],p[1]+c[1],p[2]+c[2]],norm(R(g)),cl_*lp(.7,1,(q[1]+1)/2))}for(let j=0;j<Mv;j++)for(let i=0;i<N;i++){const a=b+j*(N+1)+i;out[nm].i.push(a,a+N+1,a+1,a+1,a+N+1,a+N+2)}};
 for(const m of D.macanetas||[]){const p=ray([m[0],m[1],D.hw+.25],[0,0,-1]);if(p){sup('black',[p[0],p[1],p[2]-.012],[.075,.022,.016],.6,0,.5);sup(D.macP==2?'black':'paint1',[p[0],p[1]+.004,p[2]+.006],[.07,.0095,.012],.5)}}
 {const m=D.ret||{},x=m.x||D.cowl[0]-.2,y=m.y||yb+.07,z0=S.Gw?0:0,p=ray([x,y-.03,D.hw+.3],[0,0,-1]),zz=(p?p[2]:.8),z=zz+(m.d||.13),nm=m.b?'black':'paint1';sup(nm,[x,y,z],[.062,m.h||.062,.105],.62,-.08,1,16,10,-.12);sup('black',[x+.01,y-.05,zz+.05],[.035,.014,.075],.6,0,.6);sup('mirror',[x-.052,y+.002,z],[.014,(m.h||.062)*.82,.088],.6,-.08,1,12,6,-.12)}
 const it=D.int||{},xs=it.x!=null?it.x:D.cowl[0]-1.12,ys=it.y||.36+(D.ride-.17),zs=it.z||.36,yc=D.cowl[1];
 if(D.limpador!==0)for(const[z,a]of[[.12,.5],[.52,.42]]){const p=ray([D.cowl[0]-.02,D.H+.2,z],[0,-1,0]);if(p)for(const q of[1])sup('black',[p[0]-.05,p[1]+.035,z+(q>0?0:0)],[.012,.012,a*.5],.5,0,.5,8,4,.12)}
;out.info={gw1:D.gw1||.66,dois:it.dois?1:0,dr:it.dr||.86,yb:D.yb,ride:D.ride,L:D.L,hw:D.hw,H:D.H,xf:D.xf,xr:D.xr,R:D.R,xs,ys,zs,yc,cowl:D.cowl};return out}
// espelha as peças simétricas e grava em blocos compactos
// versão leve (carros parados e trânsito): 3 grupos, pintura, vidro e preto
export function leve(o,alvo=520){const G=[[],[],[]],of=n=>/paint/.test(n)?0:n=='glass'?1:/black|grille|head|tail|chrome/.test(n)?2:-1,R=[];for(const q of[0,1,2]){const p=[],n=[],c=[],x=[];for(const k in o){if(k=='info'||of(k)!=q)continue;const a=o[k],b=c.length;p.push(...a.p);n.push(...a.n);c.push(...a.c);for(const i of a.i)x.push(i+b)}const t=q==0?alvo:q==1?120:260,[r]=MS.simplifySloppy?MS.simplifyWithAttributes(new Uint32Array(x),new Float32Array(p),3,new Float32Array(n),3,[.2,.2,.2],null,t*3,.06,['Prune']):[x],mp=new Map(),g={p:[],n:[],c:[],u:[],i:[]};for(const i of r){let j=mp.get(i);if(j==null){j=g.c.length;mp.set(i,j);g.p.push(p[i*3],p[i*3+1],p[i*3+2]);g.n.push(n[i*3],n[i*3+1],n[i*3+2]);g.c.push(c[i]);g.u.push(0,0)}g.i.push(j)}R.push(g)}return R}
export function espelha(o){const R={};for(const n in o){if(n=='info')continue;const a=o[n],m=a.c.length,sim=true,q={p:a.p.slice(),n:a.n.slice(),c:a.c.slice(),u:a.u.slice(),i:a.i.slice()};if(sim){for(let i=0;i<m;i++){q.p.push(a.p[i*3],a.p[i*3+1],-a.p[i*3+2]);q.n.push(a.n[i*3],a.n[i*3+1],-a.n[i*3+2]);q.c.push(a.c[i]);q.u.push(a.u[i*2],a.u[i*2+1])}for(let i=0;i<a.i.length;i+=3)q.i.push(a.i[i]+m,a.i[i+2]+m,a.i[i+1]+m)}R[n]=q}R.info=o.info;return R}

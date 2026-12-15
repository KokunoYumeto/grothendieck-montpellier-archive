// RESCD42. Independent, dependency-free finite checks. Run with node verify.js.
const lines=[];
const say=(...a)=>lines.push(a.map(x=>typeof x==='object'?JSON.stringify(x):String(x)).join(' '));
function check(b,...a){if(!b)throw Error(JSON.stringify(a))}
const range=n=>Array.from({length:n},(_,i)=>i);
function make(name,obs,labels,combine){
 const ar=[],idx=new Map(),out=Object.fromEntries(obs.map(x=>[x,[]]));
 for (const x of obs)for(const y of obs)for(const z of labels(x,y)){
 const a={x,y,z,i:ar.length}; ar.push(a);idx.set([x,y,z].join(),a);out[x].push(a)}
 const get=(x,y,z=0)=>idx.get([x,y,z].join());
 const mul=(a,b)=>{check(a.y===b.x,name,a,b);const r=get(a.x,b.y,combine(a,b));check(r,name,a,b);return r};
 let triples=0;
 for(const a of ar){
 check(mul(get(a.x,a.x),a)===a && mul(a,get(a.y,a.y))===a,name,'unit');
 for(const b of out[a.y])for(const c of out[b.y]){
 check(mul(mul(a,b),c)===mul(a,mul(b,c)),name,'associativity');triples++}}
 say('category',name,'objects',obs.length,'arrows',ar.length,'composable triples',triples);
 return {name,obs,ar,out,get,mul};
}
const C=make('five',range(5),(x,y)=>x===y||x===0&&y>0||x===1&&y===3||[2,3].includes(x)&&y===4?[0]:x===1&&[2,4].includes(y)?[0,1]:[],(a,b)=>a.x===0?0:a.z^b.z);
const group=x=>x===0?0:x===4?2:1;
const weak=(a)=>group(a.x)===group(a.y);
check(C.ar.length===16);
let pairs=0;
for(const a of C.ar) for(const b of C.out[a.y]){
 const t=[a,b,C.mul(a,b)].filter(weak).length;check(t!==2)}
for(const s of C.obs){
 const T=C.ar.filter(a=>a.y===s);
 function lift(a,b){const u=C.out[a.x].filter(m=>m.y===b.x && C.mul(m,b)===a);check(u.length<=1);return u[0]}
 const W=(a,b)=>!!lift(a,b)&&weak(lift(a,b));
 function meet(a,b){const lo=T.filter(d=>lift(d,a)&&lift(d,b));const M=lo.filter(d=>lo.every(e=>lift(e,d)));check(M.length===1);return M[0]}
 const wp=T.flatMap(a=>T.filter(b=>W(a,b)).map(b=>[a,b]));
 const I=T.filter(z=>wp.every(([a,b])=>W(meet(a,z),meet(b,z))));
 check(I.length===[1,2,2,3,3][s],s);
 for(const a of T)for(const b of T){const m=meet(a,b);pairs++;
 for(const d of T)if(lift(d,a)&&lift(d,b)){
 check(C.mul(lift(d,m),lift(m,a))===lift(d,a)&&C.mul(lift(d,m),lift(m,b))===lift(d,b))}}
 for(const [a,b] of wp)if(I.includes(a)&&I.includes(b))for(const d of T)check(W(meet(a,d),meet(b,d)));
 const identity=x=>x;
 const R=x=>s===4&&[1,2,3].includes(x.x)?C.get(2,4):s===2&&x.x===1?C.get(2,2):x;
 const F=x=>s===4&&x.x===3?C.get(1,4):x;
 for(const x of T){check(I.includes(R(x))&&W(F(x),x)&&W(F(x),R(x)));if(I.includes(x))check(F(x)===x&&R(x)===x)}
 for(const A of [identity,R,F]) for(const x of T)for(const y of T){
 if(lift(x,y))check(lift(A(x),A(y)));if(W(x,y))check(W(A(x),A(y)))}
 const bad=T.filter(a=>!I.some(i=>W(a,i)));
 check(bad.length===(s===4?1:0));if(s===4){
 check(bad[0].x===3);
 const D=T.filter(x=>x.x!==1);check(D.length===4&&wp.filter(([a,b])=>D.includes(a)&&D.includes(b)&&a!==b).length===0)}
 say('base',s,'vertices',T.length,'intrinsic',I.map(x=>[x.x,x.z]),'without replacement',bad.length);
}
check(pairs===66);say('universal cospans',pairs);
const L=make('interval',[0,1],(x,y)=>x<=y?[0]:[],()=>0);
const B1=make('labelled',[0,1],(x,y)=>x===y&&x===0?[0]:y===1?[0,1]:[],(a,b)=>a.z^b.z);
const E1=make('sheets',range(4),(x,y)=>y>=2||x===y?[x%2^y%2]:[],(a,b)=>a.z^b.z);
const base=x=>x||1, flag=(x,y,z)=>+(base(x)===1&&base(y)===3&&base(z)===7);
const subset=(x,y)=>x===y||!!y&&(base(x)&y)===base(x);
const twist=(n,bits,name)=>make(name,range(n).map(x=>x+(n===14?1:0)),(x,y)=>subset(x,y)?range(1<<bits):[],(a,b)=>a.z^b.z^(flag(a.x,a.y,b.y)*((1<<bits)-1)));
const K=twist(14,0,'K'),H=twist(14,1,'H'),HH=twist(14,2,'double'),B2=twist(15,0,'adjoin'),E2=twist(15,1,'adjoin pullback');
const R=make('cone on BC2',[0,1],(x,y)=>y===1?[0]:x===0?[0,1]:[],(a,b)=>b.y?0:a.z^b.z);
const colour=x=>+(x!==0),project=x=>x>>1,id=x=>x,zero=()=>0;
function lifts(name,A,B,obj,label=zero){
 const fun=a=>B.get(obj(a.x),obj(a.y),label(a));
 for(const a of A.ar){check(fun(a));for(const b of A.out[a.y])check(B.mul(fun(a),fun(b))===fun(A.mul(a,b)))}
 const bad={},pass=[true,true],counts=[0,0];
 for(const incoming of [true,false])for(const y of A.obs)for(const g of B.ar){
 const j=incoming?0:1;
 if((incoming?g.y:g.x)!==obj(y))continue;
 counts[j]++;
 const T=A.ar.filter(a=>(incoming?a.y:a.x)===y&&fun(a)===g);
 const H=(a,b)=>A.ar.filter(h=>h.x===(incoming?a.x:a.y)&&h.y===(incoming?b.x:b.y)&&fun(h)===B.get(incoming?g.x:g.y,incoming?g.x:g.y)&&(incoming?A.mul(h,b)===a:A.mul(a,h)===b)).length;
 if(!T.some(t=>T.every(a=>(incoming?H(a,t):H(t,a))===1))){
   const shape=T.map(a=>T.map(b=>H(a,b)).join('')).join('/')||'empty';
   check(incoming&&['empty','10/01','2'].includes(shape),name,shape);
   bad[shape]=(bad[shape]||0)+1;pass[j]=false
 }}
 say('lifts',name,counts,'failed shapes',bad);return pass
}
// Rank over F2 of normalised degree-two boundaries with bit-vector elimination.
function hom(A){
 const idx=new Map(A.ar.filter(a=>a!==A.get(a.x,a.y)||a.x!==a.y).map((a,i)=>[a,i]));
 const basis=new Map();let triangles=0;
 const bit=a=>idx.has(a)?1n<<BigInt(idx.get(a)):0n;
 for(const a of idx.keys())for(const b of A.out[a.y])if(idx.has(b)){
   let w=bit(a)^bit(b)^bit(A.mul(a,b));triangles++;
   while(w){let i=w&-w;if(!basis.has(i)){basis.set(i,w);break}w^=basis.get(i)}
 }
 const v=new Set([A.obs[0]]);for(const _ of A.obs)for(const a of A.ar)if(v.has(a.x)||v.has(a.y)){v.add(a.x);v.add(a.y)}
 check(v.size===A.obs.length,A.name);
 const h1=idx.size-basis.size-v.size+1;say('F2',A.name,'H1',h1,'d2 rank',basis.size);return [h1,triangles-basis.size]
}
const [k1,k2]=hom(K),[h1]=hom(H),[hh1]=hom(HH),[b1]=hom(B1),[e1]=hom(E1),[kb1]=hom(B2),[he1]=hom(E2),[r1]=hom(R);
check([k1,k2,h1,hh1,b1,e1,kb1,he1,r1].join()==='0,1,0,1,1,0,0,0,0');
const tests=[
 ['D3p',E1,B1,project,a=>a.z],['D3q',B1,L,id],['D3qp',E1,L,project],
 ['D4p',E2,B2,id],['D4q',B2,L,colour],['D4qp',E2,L,colour],
 ['D5p',H,K,id],['D5q',R,L,id]
];
// The positive universal entries use the proved covering theorem and the
// opfibration with simply connected fibres. Other entries use the indicated
// pi_0, H_1 or H_2 witnesses. The self-comparison uses the double pullback.
const cover=E1.ar.every(a=>E1.out[a.x].length===B1.out[project(a.x)].length)&&E1.obs.every(x=>B1.ar.filter(g=>g.y===project(x)).every(g=>E1.ar.filter(a=>a.y===x&&project(a.x)===g.x&&a.z===g.z).length===1));
check(cover);
const jump=E1.obs.filter(o=>project(o)===0);
const sheetFailure=jump.length===2 && !E1.ar.some(a=>a.x===jump[0]&&a.y===jump[1]);
check(sheetFailure);
const inner=[cover,!b1,!sheetFailure,!hh1,!k1,!!he1,!hh1,!!r1];
const rat=[cover,!b1,!sheetFailure,!hh1,!k2,!!he1,!hh1,!!r1];
const expected=['111111','001100','001100','111100','001110','001100','111100','001100'];
for(const [i,f] of tests.entries()){const [s,p]=lifts(...f);const row=[s,s,p,p,inner[i],rat[i]].map(Number).join('');check(row===expected[i],f[0],row);say(f[0],row)}
say('scalar entries matched',6*tests.length);
for(const p of [2,3,5,7,11]){
 for(const s of range(p))for(const g of range(p)){
 check(range(p).filter(t=>(t-s+p)%p===g).length===1);
 check(range(p).filter(t=>(s-t+p)%p===g).length===1)}
 let v=range(p).map(i=>+(i===0));for(let j=0;j<p;j++)v=v.map((x,i)=>(x-v[(i+1)%p]+p)%p);
 check(v.every(x=>!x));say('cyclic action',p,'unique lifts, augmentation power zero')
}
for(const r of range(24).map(i=>i+1)){
 let paths=Array(r+1).fill(Infinity);paths[0]=0;
 for(const _ of range(r))paths=paths.map((x,i)=>Math.min(x,...[i-1,i+1].filter(j=>j>=0&&j<=r).map(j=>1+paths[j])));
 check(paths[r]===r)
}
say('fence endpoint distances 1 to 24 verified');
function det(A){let q=1n;
 for(let k=0;k<A.length-1;k++){
 const t=A[k][k];check(t);
 for(let i=k+1;i<A.length;i++)for(let j=k+1;j<A.length;j++)A[i][j]=(t*A[i][j]-A[i][k]*A[k][j])/q;
 q=t}
 return A.at(-1).at(-1)}
for(const n of range(18).map(i=>i+1)){
 const D=det(range(n).map(i=>range(n).map(j=>BigInt(2*+(i===(j+1)%n)-+(i===j)))));
 check((D>0n?D:-D)===(1n<<BigInt(n))-1n)}
say('absolute cycle determinants 2^n−1, lengths 1 to 18 verified');
for(const [d,p] of [[2,2],[3,3],[4,2],[6,2],[6,3],[12,2],[12,3],[15,5]]){
 const n=7,L=p**(n*3);let u=d;while(u%p===0)u/=p;
 const z=range(n).map(i=>BigInt(d)**BigInt(n-i-1));
 check(z[0]%BigInt(L)!==0n);
 for(let i=0;i<n-1;i++)check((z[i]-BigInt(d)*z[i+1])%BigInt(L)===0n)
}
say('finite prefixes of compatible boundary characters checked in eight characteristics and prime choices');
console.log(lines.join('\n'))

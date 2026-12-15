'use strict';
// Independent implementation in plain JavaScript for a Node or browser runtime.
// All integral column operations use BigInt. No matrices from the first program are reused.
function replay(send) {
const assert=(x,s="assertion failed")=>{if(!x)throw Error(s)};
const range=n=>Array.from({length:n},(_,i)=>i);
const key=x=>x.join(',');
const words=(L,n)=>n?L.flatMap(y=>words(L,n-1).map(w=>[y,...w])):[[]];
const cart=(L,K)=>L.flatMap(i=>K.map(j=>[i,j]));
// A nonidentity arrow X_i -> X_j is a j-tuple of operations (source coordinate, shift).
function nerve(m){
 const ar=[],out={1:[],2:[]},id=new Map();
 for(const i of [1,2])for(const j of [1,2])for(const f of words(range(i*m),j)){
   if(i===j&&f.every((v,h)=>v===m*h))continue;
   const t=ar.length;
   out[i].push(t);ar.push({i,j,f});id.set(key([i,...f]),t);
 }
 const mul=ar.map(a=>ar.map(b=>{
    if(a.j!==b.i)return undefined;
    const f=b.f.map(v=>{const u=a.f[Math.floor(v/m)];
       return u-u%m+(u+v)%m});
    return id.get(key([a.i,...f]));
 }));
 const dim=[2],rank=[];
 let basis=[[],[]];
 for(let q=1;q<=4;q++){
   const prev=new Map(basis.map((w,k)=>[key(w),k]));
   const nxt=q===1?range(ar.length).map(i=>[i]):
      basis.flatMap(w=>out[ar[w[q-2]].j].map(i=>[...w,i]));
   const piv=new Map();
   for(const w of nxt){
      let c=0n;
      const add=h=>{assert(h!==undefined,'missing basis');c^=1n<<BigInt(h)};
      if(q===1){add(ar[w[0]].i-1);add(ar[w[0]].j-1)}
      else{
       add(prev.get(key(w.slice(1))));add(prev.get(key(w.slice(0,-1))));
       for(let j=0;j<q-1;j++){
         let t=mul[w[j]][w[j+1]];
         if(t!==undefined)add(prev.get(key([...w.slice(0,j),t,...w.slice(j+2)])));
       }
      }
      while(c!==0n){
       const t=c&(-c);
       if(piv.has(t))c^=piv.get(t);else{piv.set(t,c);break}
      }
   }
   basis=nxt;dim.push(nxt.length);rank.push(piv.size);
 }
 const betti=rank.map((t,i)=>dim[i]-t-(rank[i-1]||0));
 assert(key(betti)===key([1,0,0,m-1]));
 send({test:'full normalized nerve mod two',cyclic:m,arrows:ar.length+2,dim,rank,betti});
}
function put(C,k,v){
 assert(k!==undefined,'undefined entry');const t=(C.get(k)||0n)+v;
 if(t)C.set(k,t);else C.delete(k);
}
function add(A,c,B){if(c)for(const [k,v]of B)put(A,k,c*v)}
function times(c,A){const B=new Map();add(B,c,A);return B}
function dot(M,c){const y=new Map();for(const [j,x]of c)add(y,x,M[j]);return y}
function top(c){let t=-1;for(let i of c.keys())if(i>t)t=i;return t}
// First compress the matrix to a column echelon basis by integral operations.
// A column whose pivot is 1 splits off. Eliminate its pivot row from all nonunit columns.
function smith(M){
 const P=new Map();
 for(let x of M){
  let c=new Map(x);
  while(c.size){
    let i=top(c),v=c.get(i);
    if(v<0n){c=times(-1n,c);v=-v}
    const b=P.get(i);
    if(!b){P.set(i,c);break}
    if(v<b.get(i)){P.set(i,c);c=b;continue}
    add(c,-(v/b.get(i)),b);
  }
 }
 const B=[];
 for(const [i,b]of P)if(b.get(i)!==1n){
    const c=new Map(b);
    for(;;){
      let j=-1;
      for(const t of c.keys())if(t>j&&P.has(t)&&P.get(t).get(t)===1n)j=t;
      if(j<0)break;
      add(c,-c.get(j),P.get(j));
    }
    B.push(c);
 }
 const R=[...new Set(B.flatMap(c=>[...c.keys()]))];
 const A=R.map(i=>B.map(c=>c.get(i)||0n));
 const r=R.length,n=B.length,s=[];
 // Diagonalize the remaining integer matrix by the Euclidean algorithm.
 for(let k=0;k<n;k++){
  for(;;){
    let i=-1,j=-1,m=0n;
    for(let a=k;a<r;a++)for(let b=k;b<n;b++){
      const x=A[a][b],v=x<0n?-x:x;
      if(v&&(i<0||v<m)){i=a;j=b;m=v}
    }
    assert(i>=0,'rank drop');
    [A[i],A[k]]=[A[k],A[i]];
    for(const row of A)[row[j],row[k]]=[row[k],row[j]];
    if(A[k][k]<0n)A[k]=A[k].map(x=>-x);
    let again=false;
    for(let a=k+1;a<r;a++){
      const d=A[a][k]/m;
      for(let b=k;b<n;b++)A[a][b]-=d*A[k][b];
      if(A[a][k])again=true;
    }
    for(let b=k+1;b<n;b++){
      const d=A[k][b]/m;
      for(let a=k;a<r;a++)A[a][b]-=d*A[a][k];
      if(A[k][b])again=true;
    }
    if(again)continue;
    const h=A.findIndex((row,a)=>a>k&&row.some((x,b)=>b>k&&x%m));
    if(h<0){if(m>1n)s.push(Number(m));break}
    for(let b=k;b<n;b++)A[k][b]+=A[h][b];
  }
 }
 return [P.size,s];
}
function quotient(base,expect){
 const m=base.reduce((a,b)=>a*b,1);
 function plus(a,b){
   let z=0,r=1;
   for(const n of base){z+=r*((a%n+b%n)%n);a=Math.floor(a/n);b=Math.floor(b/n);r*=n}
   return z;
 }
 const first=x=>Math.floor(x/m),second=x=>x%m,flip=x=>second(x)*m+first(x);
 const sum=(a,b)=>plus(first(a),first(b))*m+plus(second(a),second(b));
 const diag=x=>first(x)===second(x);
 const basis=[],tab=[],mat=[[]],sizes=[],rank=[],torsion=[];
 const get=(d,p,w)=>tab[d].get(key([p,...w]));
 for(const d of range(5)){
   const L=[];
   for(let p=0;p<=d;p++)for(const w of words(range(p?m*m:m).slice(1),d-p)){
     if(p&&w.every(diag))continue;
     L.push([p,w]);
   }
   basis.push(L);sizes.push(L.length);
   tab.push(new Map(L.map(([p,w],j)=>[key([p,...w]),j])));
   if(!d)continue;
   const M=L.map(([p,w])=>{
      const y=new Map(),q=w.length;
      const insert=(i,z,v)=>{if(!z.includes(0)&&!(i&&z.every(diag)))put(y,get(d-1,i,z),BigInt(v))};
      if(p===1){insert(0,w.map(first),1);insert(0,w.map(second),-1)}
      if(p>1){insert(p-1,w,1);insert(p-1,w.map(flip),p%2?-1:1)}
      if(q){
       const sign=p%2?-1:1;
       insert(p,w.slice(1),sign);insert(p,w.slice(0,-1),q%2?-sign:sign);
       for(let i=0;i<q-1;i++)insert(p,[...w.slice(0,i),(p?sum:plus)(w[i],w[i+1]),...w.slice(i+2)],i%2?sign:-sign);
      }
      return y;
   });
   if(d>1)for(const y of M)assert(dot(mat[d-1],y).size===0,'boundary squared');
   mat.push(M);const [h,z]=smith(M);rank.push(h);torsion.push(z);
 }
 const free=rank.map((r,i)=>sizes[i]-r-(rank[i-1]||0));
 assert(key(free)==='1,0,0,0'&&key(torsion[3])===key(expect),'invariant factors');
 for(let x=1;x<m;x++){
   let a=m*x,b=x;
   const q=new Map([[get(3,2,[a]),1n],[get(3,1,[a,b]),1n]]);
   const v=new Map([[get(4,3,[a]),1n],[get(4,2,[a,b]),1n]]);
   assert(!dot(mat[3],q).size,'quadratic generator');
   const t=times(2n,q);add(t,-1n,dot(mat[4],v));add(t,-1n,new Map([[get(3,1,[a,b]),1n],[get(3,1,[b,a]),-1n]]));
   assert(!t.size,'doubling equation');
   const bad=new Map(q);bad.set(get(3,2,[a]),-1n);
   assert(dot(mat[3],bad).size>0,'uncaught wrong sign');
 }
 send({test:'integral resolution and lift',base,sizes,rank,free,torsion,cycles:m-1});
}
nerve(1);nerve(2);
const C=cart([0,1],[0,1]),F=x=>[x[1],x[0]],W=x=>2*x[0]*x[1]-x[0]-x[1];
const Z=(x,y)=>2*x[0]*(y[1]-y[0]),plus=(x,y)=>x.map((v,i)=>v^y[i]);
let wrong=0,triples=0;
for(const x of C)for(const y of C){
 const z=Z(x,y)+Z(F(x),F(y));assert((W(x)+W(y)-W(plus(x,y))-z)%4===0);
 if(z%4)wrong++;
 for(const t of C){assert((Z(y,t)-Z(plus(x,y),t)+Z(x,plus(y,t))-Z(x,y))%4===0);triples++}
}
send({test:'character mod four',triples,wrong});
for(const [base,expect]of [[[1],[]],[[2],[4]],[[3],[3]],[[4],[8]],[[2,2],[2,4,4]],[[5],[5]]])quotient(base,expect);
}
replay(obj=>console.log(JSON.stringify(obj)));

'use strict';
function localTests(out) {
 const range=n=>Array.from({length:n},(_,i)=>i);
 const ok=(v,t="failure")=>{if(!v)throw Error(t)};
 function rank(cols){
   const P=new Map();
   for(let c of cols)while(c){
     const x=c&-c;
     if(P.has(x))c^=P.get(x);else{P.set(x,c);break}
   }
   return P.size;
 }
 // Two equalized parallel arrows and the control with a missing relation.
 const bit=i=>1n<<BigInt(i);
 for(let n=1;n<=5;n++)for(let miss=0;miss<=1;miss++){
   const d=[3n,3n],e=[];
   for(let i=0;i<n;i++)d.push(2n+bit(2+i));
   for(let i=0;i<n;i++)d.push(1n+bit(2+i));
   if(miss)d.push(d[d.length-1]);
   for(let i=0;i<n;i++)for(let u=0;u<2;u++){
      const j=2+i,k=j+n+Number(Boolean(miss&&u&&i===n-1));
      ok((d[u]^d[j]^d[k])===0n);
      e.push(bit(u)+bit(j)+bit(k));
   }
   const result=[2+n-rank(d),d.length-rank(e)-rank(d),e.length-rank(e)];
   const wanted=!miss?[1,0,n-1]:n===1?[1,1,0]:[1,0,n-2];
   ok(result.toString()===wanted.toString(),"two cones");
   out({test:"two cones mod two",n,miss,result});
 }
 const down=[[],[0],[0],[1,2],[3]];
 function paths(i){return i?down[i].flatMap(j=>paths(j).map(w=>[i,...w])):[[0]]}
 const classes=i=>new Set(paths(i).map(w=>(i===4?[4,0]:w).join(','))).size;
 ok(classes(3)===2&&classes(4)===1);
 out({test:"free diamond",paths3:paths(3),paths4:paths(4),reduced4:classes(4)});
 // Overcomma calculations on the punctured indices.
 const I=range(6),U=[0,1,2,3],T=[0,1,3,4],V=[0,1,2,3,4];
 const target=(i,j,d=false)=>i%3>=j%3&&(d?Math.floor(i/3)<=Math.floor(j/3):Math.floor(i/3)>=Math.floor(j/3));
 function cosieve(A,B,d){return A.every(i=>B.every(j=>!target(i,j,d)||A.includes(j)))}
 ok(cosieve(U,V,false)&&cosieve(T,V,false)&&!cosieve(U,V,true));
 const pre=[];
 for(const [A,B]of [[[0,2,3],U],[[0,2,3,5],I],[[1,2,4],V],[[1,2,4,5],I]])
   for(const t of B.filter(i=>!A.includes(i))){
    const c=A.filter(x=>target(x,t)),first=c.filter(x=>c.every(y=>target(x,y))),last=c.filter(x=>c.every(y=>target(y,x)));
    ok(last.length===1);
    if(A.join()==="1,2,4"&&t===0)ok(!first.length&&last[0]===1);
    pre.push(c.length);out({test:"overcomma",A,t,c,first,last});
   }
 ok(pre.join()==="1,2,1,3,1,4,2");
 function grid(x,y){return x.every((t,i)=>t===y[i]||(t%2===0&&Math.abs(t-y[i])===1))}
 const square=n=>range(n).flatMap(x=>range(n).map(y=>[x,y]));
 for(const n of [1,2]){
   const A=square(2),Q=square(2*n+1),B=Q.filter(x=>x.some(t=>t===0||t===2*n));
   ok(B.every(y=>Q.every(x=>!grid(x,y)||B.includes(x))));
   const missed=Q.filter(x=>!B.some(y=>grid(y,x)));
   if(n===1){
     const counts=[];
     for(const x of Q.filter(x=>x.includes(2))){
       const c=A.filter(y=>grid(x,y));counts.push(c.length);
       ok(c.filter(y=>c.every(t=>grid(y,t))).length===1);
     }
     ok(counts.join()==="2,1,2,1,1");
     out({test:"grid comma",counts});
   } else ok(missed.some(x=>x.join()==="2,2"));
   out({test:"boundary sieve and generated closure",side:2*n,missed});
 }
 // Euler characteristics via enumeration of strict chains.
 function euler(a){
   let chi=0;
   function walk(i,sg){
    for(let j=i;j<a.length;j++)for(let t=0;t<a[j];t++){chi+=sg;walk(j+1,-sg)}
   }
   walk(0,1);return chi;
 }
 for(let n=0;n<=6;n++){
   const A=range(n+1).map(()=>2),a=euler(A),b=euler([...A,1]),d=euler([...A,2]);
   ok(a===1+(-1)**n&&b===1&&d===1-(-1)**n);
   out({test:"ordinal cone cubes",n,intersection:a,tip:b,union:d});
 }
 function perm(A){return !A.length?[[]]:A.flatMap(x=>perm(A.filter(y=>y!==x)).map(z=>[x,...z]))}
 const compose=(p,q)=>q.map(i=>p[i]),order=p=>{
  let q=p,j=1;while(q.some((x,i)=>x!==i)){q=compose(p,q);j++}return j
 };
 const P=perm(range(5)),a=P.find(x=>order(x)===5);
 const b=P.find(y=>order(y)===3&&order(compose(a,y))===2);
 const det=5*(3-2)-(-3)*(-2);
 ok(b&&det===-1);out({test:"perfect nontrivial witness",a,b,det});
 // Full fixed-point testing and extension of identity torsors.
 let tests=0,surj=0,both=0,failedExtension=0;
 for(let m=1;m<=12;m++)for(let n=1;n<=12;n++)
  for(const x of range(n).filter(v=>m*v%n===0)){
   const image=new Set(range(m).map(i=>i*x%n));
   const fixed=range(n+1).filter(d=>d&&n%d===0).every(d=>d===1||x%d!==0);
   const extend=range(m).some(y=>n*y%m===0&&(x*y-1)%m===0);
   ok(fixed===(image.size===n));ok(!extend||image.size===m);
   ok((fixed&&extend)===(image.size===m&&image.size===n));
   tests++;surj+=Number(fixed);both+=Number(fixed&&extend);failedExtension+=Number(fixed&&!extend);
  }
 ok(failedExtension>0);
 out({test:"fixed points and extension of identity",tests,surj,both,failedExtension});
 for(const m of [2,3,4,6]){
   const Q=square(m);
   for(const x of Q)for(const y of Q){
    const same=(x[0]+x[1]-y[0]-y[1])%m===0;
    const orbit=range(m).some(z=>(x[0]-y[0]-z)%m===0&&(x[1]-y[1]+z)%m===0);
    ok(same===orbit);
   }
   out({test:"antidiagonal quotient",m,orbits:new Set(Q.map(x=>(x[0]+x[1])%m)).size});
 }
 const H=square(2).filter(f=>f[0]===0&&square(2).every(([i,j])=>f[i^j]===(f[i]^f[j])));
 ok(H.length===2);out({test:"monoid homomorphisms",H});
}
localTests(o=>console.log(JSON.stringify(o)));

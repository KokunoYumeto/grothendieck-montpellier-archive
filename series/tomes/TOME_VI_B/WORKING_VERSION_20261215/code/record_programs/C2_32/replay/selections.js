console.log(JSON.stringify((()=>{
const out=[],assert=(b,m)=>{if(!b)throw Error(m)};
const tuples=(k,n)=>n===0?[[]]:tuples(k,n-1).flatMap(x=>Array.from({length:k},(_,i)=>[...x,i]));
const rank=rows=>{
 let r=0;
 for(let j=0;j<(rows[0]||[]).length&&r<rows.length;j++){
  let i=rows.findIndex((row,a)=>a>=r&&row[j]!==0);if(i===-1)continue;
  [rows[i],rows[r]]=[rows[r],rows[i]];
  let z=rows[r][j];for(let t=j;t<rows[r].length;t++)rows[r][t]/=z;
  for(let a=r+1;a<rows.length;a++){let h=rows[a][j];for(let t=j;t<rows[a].length;t++)rows[a][t]-=rows[r][t]*h}
  r++;
 }return r;
};
const choose=(x,n)=>n>x?0:n===0?1:x*choose(x-1,n-1)/n;
let c=0,mu=0;
for(let k=1;k<=5;k++)for(let n=2;n<=3;n++){
 const faces=Array.from({length:1<<k},(_,b)=>Array.from({length:k},(_,i)=>i).filter(i=>b&(1<<i))).filter(a=>a.length<=n);
 let checked=0;
 for(let u of faces.filter(a=>a.length))for(let l=1;l<=n;l++)for(let a of tuples(k,l)){
  const maps=tuples(u.length,l).filter(v=>v.every((z,i)=>u[z]===a[i]));
  const h=+a.every(i=>u.includes(i));assert(maps.length===h,"adjunction");
  mu+=+(maps.filter(v=>new Set(v).size===u.length).length!==h);checked++;
 }
 c+=checked;
 const F=Array.from({length:n+1},(_,d)=>faces.filter(a=>a.length===d));
 const ranks=F.map((T,d)=>d?rank(T.map(a=>F[d-1].map(b=>a.reduce((s,x,i)=>s+((i&1)?-1:1)*+(a.filter(y=>y!==x).join()===b.join()),0)))):0);
 let b=F.map((T,i)=>T.length-ranks[i]-(ranks[i+1]||0));
 assert(b.every((v,i)=>v===(i===n?choose(k-1,n):0)),"rank");
 out.push({k,n,checked,augmentedBetti:b});
}
assert(mu>0,"surjections failed to break");
let exp=0,muts=0;
for(let p of [2,3,5,7,11])for(let m=1;m<=9;m++){
 let bound=p**m,t=0;
 for(let i=1;i<=m;i++)t+=p**(m-i);
 assert(t<bound&&t===(bound-1)/(p-1),"augmentation survival");exp++;
 if(p*t>=bound)muts++;
}
assert(muts===exp,"power mutation");
const chooseChar=(p,z)=>(1-2*z)%p===0;
assert(!chooseChar(5,1)&&chooseChar(5,3),"mapping torus");
return {out,c,forbiddenSelections:mu,nonzeroProducts:exp,vanishingPoweredProducts:muts,mappingTorus5:[1,3].map(z=>[z,chooseChar(5,z)])};
})()));
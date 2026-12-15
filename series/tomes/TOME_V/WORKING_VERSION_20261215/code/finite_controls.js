"use strict";
function rankMod2(input, ncols) {
  const a=input.map(row=>row.map(x=>x&1));
  let r=0;
  for(let col=0;col<ncols;col++){
    let p=r;
    while(p<a.length&&!a[p][col])p++;
    if(p===a.length)continue;
    [a[p],a[r]]=[a[r],a[p]];
    for(let i=0;i<a.length;i++) if(i!==r&&a[i][col]) for(let j=col;j<ncols;j++)a[i][j]^=a[r][j];
    r++;
  }
  return r;
}
function subsets(n,k){
  const ans=[];
  function go(start,v){if(v.length===k){ans.push(v.slice());return;}
    for(let i=start;i<n;i++){v.push(i);go(i+1,v);v.pop();}}
  go(0,[]);return ans;
}
function simplexBoundaryBetti(vertices){
 const faces=Array.from({length:vertices-1},(_,d)=>subsets(vertices,d+1));
 const ranks=faces.map((fs,d)=>{
   if(d===0)return 0;
   const lower=faces[d-1], index=new Map(lower.map((f,i)=>[f.join(","),i]));
   const matrix=Array.from({length:lower.length},()=>Array(fs.length).fill(0));
   fs.forEach((f,j)=>f.forEach((_,k)=>matrix[index.get(f.filter((_,i)=>i!==k).join(","))][j]=1));
   return rankMod2(matrix,fs.length);
 });
 return faces.map((fs,d)=>fs.length-ranks[d]-(ranks[d+1]||0)-(d===0?1:0));
}
function sl2Orbits(p){
 const matrices=[];
 for(let a=0;a<p;a++)for(let b=0;b<p;b++)for(let c=0;c<p;c++)for(let d=0;d<p;d++)
   if(((a*d-b*c)%p+p)%p===1)matrices.push([a,b,c,d]);
 const point=new Set(),line=new Set();let pointStab=0,lineStab=0;
 function inverse(a){for(let v=1;v<p;v++)if(a*v%p===1)return v;throw Error("no inverse");}
 for(const [a,b,c,d] of matrices){
   point.add(a+","+c);
   line.add(a===0?"infinity":String(c*inverse(a)%p));
   if(a===1&&c===0)pointStab++;
   if(c===0)lineStab++;
 }
 return {p,group:matrices.length,pointOrbit:point.size,lineOrbit:line.size,pointStabilizer:pointStab,lineStabilizer:lineStab};
}
const intervalControls=[
 {pair:"interval, empty",dimC0:2,dimC1:1,rankD:rankMod2([[1,1]],2)},
 {pair:"interval, one endpoint",dimC0:1,dimC1:1,rankD:rankMod2([[1]],1)},
 {pair:"interval, both endpoints",dimC0:0,dimC1:1,rankD:rankMod2([[]],0)}
].map(x=>({...x,H0:x.dimC0-x.rankD,H1:x.dimC1-x.rankD}));
const boundaryControls=Array.from({length:7},(_,i)=>({vertices:i+2,reducedBetti:simplexBoundaryBetti(i+2)}));
const torsionControls=[2,3,5,7].map(sl2Orbits);
for(const c of intervalControls){
 const expected=c.pair==="interval, empty"?[1,0]:c.pair==="interval, one endpoint"?[0,0]:[0,1];
 if(c.H0!==expected[0]||c.H1!==expected[1])throw Error("interval control failed");
}
for(const c of boundaryControls)if(c.reducedBetti.some((b,i)=>b!==(i===c.vertices-2?1:0)))throw Error("boundary control failed");
for(const c of torsionControls)if(c.group!==c.p*(c.p*c.p-1)||c.pointOrbit!==c.p*c.p-1||c.lineOrbit!==c.p+1||c.pointStabilizer!==c.p||c.lineStabilizer!==c.p*(c.p-1))throw Error("orbit control failed");
return {intervalControls,boundaryControls,torsionControls};

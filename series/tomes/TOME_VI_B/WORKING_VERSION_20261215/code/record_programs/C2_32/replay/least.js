function leastSubmoduleTest(){
 const elements=Array.from({length:81},(_,i)=>i),digit=(a,k)=>Math.floor(a/3**k)%3;
 const add=(a,b)=>[0,1,2,3].reduce((s,i)=>s+3**i*((digit(a,i)+digit(b,i))%3),0);
 const t=a=>3*digit(a,0)+27*digit(a,2),key=A=>[...A].sort((x,y)=>x-y).join(',');
 const sums=elements.map(a=>elements.map(b=>add(a,b)));
 function extra(U,x){let S=new Set(U);for(let u of U){let y=sums[u][x];S.add(y);S.add(sums[y][x])}return S}
 const span=(U,x)=>extra(extra(U,x),t(x)),sets=[new Set([0])],seen=new Set(['0']);
 for(let U of sets)for(let x of elements)if(!U.has(x)){let V=span(U,x),k=key(V);if(!seen.has(k)){seen.add(k);sets.push(V)}}
 let shapes=[0,0,0],fail=0,controls=0;
 for(let a of elements.filter(x=>t(x)===0))for(let b of elements){
  let L=sets.filter(U=>U.has(a)&&U.has(b)),K=elements.filter(v=>L.every(U=>U.has(v)));
  let gen=span(span([0],a),b),tk=new Set(K.map(t)),mu=Math.round(Math.log(K.length/tk.size)/Math.log(3));
  if(key(gen)!==key(K)||mu>2)fail++;
  shapes[mu]++;
  if(!elements.some(x=>key(span([0],x))===key(K)))controls++
 }
 return {submodules:sets.length,shapes,fail,controls}
}
console.log(JSON.stringify(leastSubmoduleTest()))

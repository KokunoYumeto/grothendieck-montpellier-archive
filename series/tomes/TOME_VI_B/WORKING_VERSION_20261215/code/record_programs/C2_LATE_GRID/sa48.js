function gridCheck(){
 let out=[]
 for(let a of [[2,2],[2,2,2],[2,3,3],[3,2,3,2],[2,2,2,2,2]]){
 const d=a.length,xx=a.reduce((t,x)=>t.flatMap(w=>Array.from({length:2*x+1},(_,i)=>w.concat(i))),[[]])
 const bd=x=>x.some((k,i)=>k===0||k===2*a[i])
 const le=(x,y)=>x.every((k,i)=>y[i]===k||k%2===0&&Math.abs(y[i]-k)===1)
 const anchors=xx.filter(x=>x[0]===0&&x[1]===0&&x.slice(2).every(k=>k%2))
 let seen=new Set(),checks=0,shared=0,pairs=0,previous=new Set()
 for(let w of anchors){
   let S=xx.filter(x=>x[0]<2&&x[1]<2&&x.slice(2).every((k,j)=>k===w[j+2]))
   let V=S.filter(bd)
   if(S.length!==4||V.length!==3||S.some(z=>seen.has(z)))throw Error('shape')
   S.forEach(z=>seen.add(z))
   for(let [Y,D] of [[xx,S],[xx.filter(bd),V]]){
    if(Y.some(y=>D.some(x=>le(x,y))&&!D.includes(y)))throw Error('cosieve')
    for(let x of Y){
      let uppers=D.filter(y=>le(x,y));if(!uppers.length)continue
      let r=[...w];r[0]=+(x[0]>0);r[1]=+(x[1]>0)
      if(!uppers.some(y=>le(r,y)&&le(y,r))||uppers.some(y=>!le(r,y)))throw Error('adjunction')
      if(Y===xx){if(previous.has(x))shared++;previous.add(x)}
      checks++
    }
   }
 }
 for(let t of xx.filter(v=>!bd(v))){
   let J=t.map((x,i)=>x===1?0:x===2*a[i]-1?2*a[i]:-1)
   if(J.every(x=>x===-1))continue
   let lo=t.reduce((w,k)=>w.flatMap(u=>(k%2?[k-1,k,k+1]:[k]).map(j=>u.concat(j))),[[]]).filter(bd)
   let z=J.map((v,i)=>v<0?t[i]:v)
   for(let x of lo){
     let r=x.map((u,i)=>u===J[i]?u:t[i])
     if(!bd(r)||!le(x,r)||!le(z,r)||!le(r,t))throw Error('slice contraction')
     pairs++
   }
 }
 out.push({a,grid:xx.length,anchors:anchors.length,checks,overlap:shared,pairs})
 }
 return out
}
console.log(JSON.stringify(gridCheck()))

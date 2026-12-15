function checkTriangleSplitting(){
 let laws=['aac','ccd','dae','bbf','fbe','abg','gge'],names=Array.from('abcdefg')
 let P=['000',...names.flatMap(a=>['0'+a+a,a+'0'+a]),...laws]
 let maps=['000','001','002','011','012','022','111','112','122','222']
 const action=(t,g)=>[[0,1],[1,2],[0,2]].map(([i,j])=>g[i]===g[j]?'0':t['011202'.match(/../g).indexOf(g[i]+g[j])]).join('')
 let q=maps.map(f=>maps.map(m=>['012','011','112','111'].reduce((u,z,i)=>u+[1,-1,-1,1][i]*(Array.from(m,l=>z[l]).join('')===f),0)))
 function inverse(A){
   let d=A.length;A=A.map((r,i)=>[...r,...r.map((v,k)=>+(i===k))])
   let sign=1
   for(let j=0;j<d;j++){
    let u=A.findIndex((r,i)=>i>=j&&Math.abs(r[j])===1)
    if(u<0){
     // Euclidean elimination in the active column. Use row additions only.
     for(let i=j+1;i<d;i++)while(A[i][j]!==0){
       let b=Math.trunc(A[j][j]/A[i][j])
       A[j]=A[j].map((x,h)=>x-b*A[i][h])
       ;[A[j],A[i]]=[A[i],A[j]];sign=-sign
     }
     if(Math.abs(A[j][j])!==1)throw Error('not unimodular')
     u=j
    }
    if(u!==j){sign=-sign;[A[j],A[u]]=[A[u],A[j]]}
    let c=A[j][j];sign*=c;A[j]=A[j].map(x=>x*c)
    for(let i=0;i<d;i++)if(i!==j){let b=A[i][j];A[i]=A[i].map((x,h)=>x-b*A[j][h])}
   }
   return [A.map(r=>r.slice(d)),sign]
 }
 let rows=[P.map(x=>+(x==='000'))]
 for(let t of laws)for(let g of ['012','002','022'])rows.push(P.map(x=>maps.reduce((n,m,i)=>n+q[i][maps.indexOf(g)]*(action(t,m)===x),0)))
 let [inv,d]=inverse(rows)
 let entries=0
 for(let i=0;i<22;i++)for(let j=0;j<22;j++){
   if(inv[i].reduce((s,c,h)=>s+c*rows[h][j],0)!==+(i===j))throw Error('wrong integral inverse')
   entries++
 }
 for(let i=0;i<10;i++)for(let j=0;j<10;j++)if(q[i].reduce((s,c,h)=>s+c*q[h][j],0)!==q[i][j])throw Error('not a projector')
 console.log(JSON.stringify({unit:d,entries,projectorTrace:q.reduce((s,r,i)=>s+r[i],0),largestInverseEntry:Math.max(...inv.flat().map(Math.abs))}))
}
checkTriangleSplitting()

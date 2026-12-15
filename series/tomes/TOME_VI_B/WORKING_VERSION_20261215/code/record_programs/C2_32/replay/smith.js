function verifyRankAndCocycle(){
 const check=(t,s)=>{if(!t)throw Error(s)}
 let cells=0, divisible=0, zeroAugmentation=0, controls=0
 // Two arbitrary syzygies of (X-1,Y-1) added to the diagonal Smith comparison.
 for(let p of [2,3,5,7])for(let m=1;m<=12;m++)for(let n=1;n<=12;n++){
   const z=()=>new Int32Array(m*n), mod=t=>(t%p+p)%p
   const at=(u,v)=>((u%m+m)%m)*n+((v%n+n)%n)
   const shift=(U,i,j)=>{let T=z();for(let a=0;a<m;a++)for(let b=0;b<n;b++)T[at(a+i,b+j)]=U[at(a,b)];return T}
   const plus=(U,V,sign=1)=>U.map((u,i)=>mod(u+sign*V[i]))
   const diff=(U,i,j)=>plus(shift(U,i,j),U,-1)
   const product=(U,V)=>{let T=z();for(let i=0;i<m;i++)for(let j=0;j<n;j++)if(V[at(i,j)])T=plus(T,shift(U,i,j),V[at(i,j)]);return T}
   let a=z(),d=z();for(let i=0;i<m;i++)a[at(i,0)]++;for(let j=0;j<n;j++)d[at(0,j)]++
   for(let h=0;h<4;h++){
    let u=z().map((_,i)=>mod(i*i+3*i+h)),v=z().map((_,i)=>mod(h*i*i+i-2))
    let A=plus(a,diff(u,0,1)),B=diff(u,1,0).map(t=>mod(-t)),C=diff(v,0,1),D=plus(d,diff(v,1,0),-1)
    let det=plus(product(A,D),product(B,C),-1)
    check(det.every(t=>t===1),'norm sum')
    if(m*n%p===0){divisible++;if(mod(det.reduce((x,y)=>x+y,0))===0)zeroAugmentation++}
    A[0]=mod(A[0]+1);let broken=plus(product(A,D),product(B,C),-1)
    if(!broken.every(t=>t===1))controls++
    cells++
   }
 }
 check(controls>0&&divisible===zeroAugmentation,'negative controls')
 // Solve the triangular action independently from the presentation by reindexing all vertex pairs.
 let triangles=['000',...'abcdefg'.split('').flatMap(x=>['0'+x+x,x+'0'+x]),'aac','ccd','dae','bbf','fbe','abg','gge']
 let M=Array.from({length:27},(_,i)=>[Math.floor(i/9),Math.floor(i/3)%3,i%3]).filter(([i,j,k])=>i<=j&&j<=k)
 let values=t=>[[0,t[0],t[2]],[null,0,t[1]],[null,null,0]]
 let op=(t,[i,j,k])=>[values(t)[i][j],values(t)[j][k],values(t)[i][k]].join('')
 let cases=0
 for(let t of triangles)for(let x of M)for(let y of M){check(op(op(t,x),y)===op(t,y.map(j=>x[j])),'right action');cases++}
 return {cells,divisible,zeroAugmentation,controls,cases}
}
console.log(JSON.stringify(verifyRankAndCocycle()))

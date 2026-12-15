const text = obj => console.log(JSON.stringify(obj))
function runFiniteSieveChecks(){
  const range=n=>Array.from({length:n},(_,k)=>k),check=(b,s)=>{if(!b)throw Error(s)}
  const labels="abcdefg",laws=["aac","ccd","dae","bbf","fbe","abg","gge"]
  const M=[]
  for(let i of range(3))for(let j of range(3))for(let k of range(3))if(i<=j&&j<=k)M.push(''+i+j+k)
  const comp=(u,v)=>Array.from(v,i=>u[i]).join('')
  const P=['000',...Array.from(labels,c=>'0'+c+c),...Array.from(labels,c=>c+'0'+c),...laws]
  function act(x,u){
   let edge=(i,j)=>i===j?'0':i==='0'?(j==='1'?x[0]:x[2]):x[1]
   return edge(u[0],u[1])+edge(u[1],u[2])+edge(u[0],u[2])
  }
  check(new Set(P).size===22,'basis')
  let tests=0
  for(let x of P)for(let u of M){
    check(P.includes(act(x,u)),'closed action')
    for(let v of M){check(act(x,comp(u,v))===act(act(x,u),v),'associativity');tests++}
  }
  function det(A){A=A.map(r=>r.map(BigInt));let sign=1n,d=1n
   for(let j=0;j<A.length-1;j++){
    let i=A.findIndex((r,i)=>i>=j&&r[j]!==0n);if(i<0)return 0n
    if(i!==j){[A[j],A[i]]=[A[i],A[j]];sign=-sign}
    for(let i=j+1;i<A.length;i++)for(let k=j+1;k<A.length;k++){
      let z=A[i][k]*A[j][j]-A[i][j]*A[j][k];check(z%d===0n,'Bareiss division');A[i][k]=z/d
    } d=A[j][j]
   }
   return sign*A.at(-1).at(-1)
  }
  let C=laws.map(x=>Array.from(labels,k=>Number(x[0]===k)+Number(x[1]===k)-Number(x[2]===k)))
  let V=[P.map(x=>Number(x==='000'))]
  for(let z of laws)for(let w of ['002','022','012']){
   let col=P.map(x=>Number(x===act(z,w))-Number(x===act(z,comp('011',w)))-Number(x===act(z,comp('112',w)))+Number(x===act(z,'111')))
   V.push(col)
  }
  let a=det(C),b=det(V);check(a*a===1n&&b*b===1n,'integral units')
  let permutations={'0':'12345',a:'23451',b:'52143'}
  const mult=(x,y)=>Array.from(y,c=>x[Number(c)-1]).join('')
  for(let law of laws){
    let [i,j,k]=law;let m=mult(permutations[i],permutations[j])
    if(k in permutations)check(permutations[k]===m,'attaching relation '+law)
    else permutations[k]=m
  }
  const g=(x,u)=>permutations[u[0]==='0'?'0':u[0]==='1'?x[0]:x[2]]
  for(let x of P)for(let u of M)for(let v of M)
    check(g(x,comp(u,v))===mult(g(x,u),g(act(x,u),v)),'cocycle')
  check(g('a0a','000')!==g('a0a','111'),'nontrivial loop')
  let wrong=C.map(r=>r.slice());wrong[6]=wrong[5].slice()
  check(det(wrong)===0n,'control duplicated triangle')
  let arrows=M.length+P.length+1, images=new Set()
  for(let x of M)for(let y of M)images.add(comp(x,y))
  check(images.size===M.length&&M.every(u=>comp('000',u)==='000'),'monoid')
  text({M,P,arrows,tests,abelianDet:String(a),moduleDet:String(b),negativeDet:String(det(wrong)),permutations,cocycleTests:tests})
}
runFiniteSieveChecks()

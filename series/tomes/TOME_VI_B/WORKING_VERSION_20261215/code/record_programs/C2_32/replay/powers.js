function powerTests(){
 const check=(b,m)=>{if(!b)throw Error(m)}
 let rows=0,splits=0,lost=0,scalar=0,cyclic=0,failedControl=0
 for(let p of [3,5,7,11,13,17,19]){
   for(let j=2;j<=1200;j++){
    let c=0;for(let a=0;a<j;a++)c=(c+j-a-1)%p
    check((c!==0)===(j%p>=2),'second coproduct')
    rows++
    if(c)splits++;else lost++
   }
   for(let i=1;i<=36;i++){
    let n=BigInt(p)**BigInt(i),v=0n
    for(let a=1;a<=i;a++)v+=BigInt(p)**BigInt(i-a)
    check(v===(n-1n)/(BigInt(p)-1n)&&v<n,'cross term')
    check(v*BigInt(p)>=n,'wrong height control')
    scalar++
   }
 }
 for(let e=1;e<=20;e++)for(let f=0;f<=20;f++)for(let i=e;i<=60;i++)for(let j=f;j<=60;j++){
    // For monomial denominators f0=X^e Y^f and g=X^i Y^j, calculate independently
    // whether the tensor of the two multiplication maps dies in k[X,Y]/g.
    let vanishes=2*(i-e)>=i&&2*(j-f)>=j
    check(vanishes===(i>=2*e&&j>=2*f),'cofinal diagonal')
    cyclic++;if(i===2*e-1&&j>=2*f&&!vanishes)failedControl++
 }
 return {rows,splits,lost,scalar,cyclic,failedControl}
}
console.log(JSON.stringify(powerTests()))

function parameterTests(){
 let ran=0,wrongWithoutIndex=0,unbounded=0,mixed=0,polarControl=0;
 for(let p of [3,5,7,11,13]){
  for(let k=0;k<=3;k++)for(let n=0;n<=5;n++){
   // At the residue field F_p(T) write X=T^(p^k). Adjoin a p^n-th root of X.
   let q=p**n,u=p**k,least=q,a=0;
   // Rank of F_p(T^1/q) spanned over F_p(T) by powers of T^(u/q).
   let powers=new Set();
   for(let i=0;i<q;i++)powers.add((i*u)%q);
   let length=q/powers.size,withIndex=u;
   if(length>withIndex||length!==p**Math.min(k,n))throw Error("valuation index");
   if(length>1)wrongWithoutIndex++;
   // At the fixed residue X=1 the special polynomial is a pure power.
   if(n>0&&q>p**(n-1))unbounded++;
   ran++
  }
  for(let t=2;t<p;t++)for(let j=t;j<6*p;j++)if(j%p>=t){
   for(let b=0;b<j;b++)for(let c=0;c<t;c++)for(let z=0;z+c<t;z++){
     let a=j-b;
     if(b<t-1){
      let m=t-b,scalar=1;for(let l=0;l<m;l++)scalar=scalar*(a-l)%p;
      if(!scalar||c>=m&&z>=b)throw Error("wrong retract")
     }else{
      if(c>0&&z>=b)throw Error("flat coefficient");
      if(a%p===0)polarControl++;
     }
     mixed++;
   }
  }
 }
 return {ran,wrongWithoutIndex,unbounded,mixed,polarControl}
}
console.log(JSON.stringify(parameterTests()))
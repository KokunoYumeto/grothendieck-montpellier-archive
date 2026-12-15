function lateCheck(){
 let shells=0,steps=0,controls=0;
 for (let p of [2,3,5,7,11]){
  for(let n=2;n<=6;n++){
   const N=p**n;
   if(N<5000){
    for(let j=0;j<=n;j++){
     let order=p**j;
     let rep=new Set(Array.from({length:order},(_,i)=>i*(N/order)));
     if(rep.size!==order)throw Error('coset sum');
     if(order%p===0)controls++;
    }
   }
   for(let x=0;x<2**n;x++)for(let y=0;y<2**n;y++){
    let sums=[0,0];
    let d=i=>((x>>i)&1)-((y>>i)&1);
    for(let j=0;j<n;j++){
     let step=N/(p**j);
     if(p%step===0)sums[0]+=d(j);
     if(1%step===0)sums[1]+=d(j);
    }
    if(sums[0]-sums[1]!==d(n-1))throw Error("shell");
    shells++;
   }
  }
  for(let w=1;w<=257;w++){
   let m=1;while(p**(m-1)*(p-1)<=w)m++;
   let degree=0;
   for(let n=m;n<=m+7;n++){
    degree=p*degree+w;
    if(degree>=p**n||degree!==w*(p**(n-m+1)-1)/(p-1))throw Error("exponent");
    steps++;
   }
  }
 }
 return {shells,steps,controls}
}
console.log(JSON.stringify(lateCheck()))
const text=x=>console.log(JSON.stringify(x));
// Finite checks of the tower recurrence and of the translation obstruction.
// Each limit assertion in the text uses an independent infinite argument.
let tails=0,balances=0,witnesses=0,negative=0;
for(const p of [2,3,5,7]){
  for(let n=2;n<=15;n++){
    for(let seed=0;seed<42;seed++){
      const b=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i>j?0:((seed+1)*(i+1)+j*j+i*j)%p));
      const a=b.map((row,i)=>row.map((_,j)=>b.slice(i,j+1).reduce((s,v)=>(s+v[j])%p,0)));
      for(let i=0;i<n;i++)for(let j=i;j<n;j++){
        if((a[i][j]-(a[i+1]?.[j]??0)+p)%p!==b[i][j])throw Error('recurrence');
        tails++;
      }
    }
    let prev=0;
    for(let j=0;j<n;j++){
      const v=Array.from({length:n},(_,i)=>+(i===j));
      const bySum=v.reduce((a,b)=>(a+b)%p,0);
      if(bySum!==1)throw Error('image');
      for(let i=0;i<n;i++){
        let d=v.slice();d[i]--;
        if(d.reduce((a,b)=>a+b,0)!==0)throw Error('balanced');
        balances++;
      }
      witnesses++;
      // The false alternative that raw sequence equality is quotient equality.
      if(j&&v[0]!==prev)negative++;
      if(!j)prev=v[0];
    }
  }
}
if(negative!==420)throw Error('control count '+negative);
text({tails,balances,witnesses,negative});

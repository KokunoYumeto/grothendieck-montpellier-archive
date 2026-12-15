function towerTests(){
function power(x,n,p){let u=1;for(let i=0;i<n;i++)u=u*x%p;return u}
function rank(m,p){let a=m.map(r=>r.slice()),i=0;for(let j=0;j<a.length;j++){let t=a.findIndex((r,h)=>h>=i&&r[j]!==0);if(t<0)continue;[a[t],a[i]]=[a[i],a[t]];for(let l=i+1;l<a.length;l++){let k=a[l][j];a[l]=a[l].map((v,c)=>(p*p+v*a[i][j]-k*a[i][c])%p)}i++}return i}
function mul(a,b,p){return a.map(r=>r.map((_,j)=>r.reduce((s,t,k)=>s+t*b[k][j],0)%p))}
function anti(v){return v.map((_,i)=>v.map((__,j)=>v[i+j-v.length+1]||0))}
let records=[],controls=[],cuts=0,odd=0,shuffle=[];
for(let p of [3,5,7])for(let h=2;h<=5;h++){
 let total=0,classes=Array(h+1).fill(0);
 for(let q=0;q<p**h;q++){
  let v=Array.from({length:h},(_,i)=>Math.floor(q/p**i)%p);
  let e=v.findIndex(x=>x!==0);if(e<0)e=h;
  let a=anti(v),b=a;for(let i=1;i<=3;i++){b=mul(a,b,p);if(rank(b,p)!==h-e)throw Error('rank drop')}
  classes[e]++;total++
 }
 records.push([p,h,total,classes]);
 if(h<p)for(let j=h+1;j<6*p;j++){
 let v=1n;for(let i=1;i<=h+1;i++)v=v*BigInt(j-i+1)/BigInt(i);
 if(j%p>=h+1&&v%BigInt(p)===0n)throw Error('unexpected zero');
 if(j%p===h&&v%BigInt(p)===0n)odd++;
 }
}
for(let p of [3,5,7,11,13])for(let w=1;w<=160;w++){
 let m=2;while(BigInt(w)*BigInt(p)>=BigInt(p-1)*BigInt(p)**BigInt(m-1))m++;
 for(let n=m;n<=m+12;n++){
 let ord=0n;for(let i=m;i<=n;i++)ord+=BigInt(w)*BigInt(p)**BigInt(n-i);
 if(ord>=BigInt(p)**BigInt(n-1))throw Error('modulus reached');cuts++
 }
}
for(let p of [3,5,7,11,13]){let failed=0,ok=0;
 for(let x=1;x<p;x++)for(let y=1;y<p;y++){
  let b=1,prod=[[1,0],[0,1]],zeros=0,control=[[1,0],[0,1]],expected=0;
  for(let i=0;i<2*(p-1);i++){
   let d=(1+y*power(x,i,p))%p;
   let a=[[d,b*(x-1)%p],[0,b]];
   prod=mul(a,prod,p);control=mul([[d,0],[0,b]],control,p);
   if(!d)zeros++;
   if(i===p-2)expected=zeros;
   if(i===p-1&&expected===1&&d&&x!==1){if(rank(prod,p)!==1)throw Error('lost single line');if(rank(control,p)===0)failed++}
   b=b*d%p
  }
  if(rank(prod,p)!==(zeros?0:2))throw Error('CRT pattern');
  ok++;
 }
 controls.push([p,ok,failed])
}
function top(e,w){
 let N=e*w,ones=0,bdy=new Map(),bad=new Map();
 function add(m,k,n){m.set(k,(m.get(k)||0)+n)}
 function rec(rest,blocks,sign){
  if(rest.length){
    let x=rest[0];
    function pick(used,avail,n,sg){
     if(used.length===e){rec(avail,[...blocks,used],sg);return}
     for(let k=n;k<avail.length;k++)pick([...used,avail[k]],avail.filter((_,j)=>j!==k),k,k%2?-sg:sg)
    }
    pick([x],rest.slice(1),0,sign);return
  }
  ones++;
  for(let t=1;t<N;t++){
   if(blocks.some(B=>B.includes(t)&&B.includes(t+1)))continue;
   let key=blocks.map(B=>B.map(x=>x>t?x-1:x).join(',')).sort().join('/');
   add(bdy,key,sign*(t%2?-1:1));add(bad,key,t%2?-1:1)
  }
 }
 rec(Array.from({length:N},(_,i)=>i+1),[],1);
 let non=m=>[...m.values()].filter(v=>v!==0).length;
 if(non(bdy))throw Error('boundary');return [e,w,ones,bdy.size,non(bad)]
}
for(let pair of [[2,2],[2,3],[2,4],[2,5],[2,6],[4,2],[4,3],[8,2]])shuffle.push(top(...pair));
return {records,controls,cuts,odd,shuffle}
}
console.log(JSON.stringify(towerTests()))

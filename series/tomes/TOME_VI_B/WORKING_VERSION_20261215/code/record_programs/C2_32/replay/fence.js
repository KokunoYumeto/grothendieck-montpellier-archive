const fence=(d)=>{let dims=Array.from({length:d},(_,i)=>i+1),prod=dims.reduce((a,n)=>a*(n+1),1),tuples=[];
function put(i,a){if(i===d){tuples.push(a);return}for(let j=0;j<=dims[i];j++)put(i+1,[...a,j])}put(0,[]);
let key=a=>a.join(','),seen=new Map([[key(tuples[0]),0]]),q=[tuples[0]];
function step(a,i,b,rev){if(i===d){let k=key(b);if(!seen.has(k)){seen.set(k,seen.get(key(a))+1);q.push(b)}return}let x=a[i];step(a,i+1,[...b,x],rev);if(x%2===rev)for(let t of [x-1,x+1])if(t>=0&&t<=dims[i])step(a,i+1,[...b,t],rev)}
for(let a of q){step(a,0,[],0);step(a,0,[],1)}
if(seen.size!==prod||seen.get(key(dims))!==d||tuples.some(a=>seen.get(key(a))!==Math.max(...a)))throw Error('zigzag');
return [d,prod,seen.get(key(dims)),!!(seen.get(key(dims))<=d-1)]}
; console.log(JSON.stringify([1,2,3,4,5,6].map(fence)))
function booleanTest(){
const subs=(a,b)=>(a&b)===a, label=x=>x===7?2:x%4?1:0, weak=(x,y)=>subs(x,y)&&label(x)===label(y), V=Array.from({length:8},(_,i)=>i);
let counts=[],crit=0,notweak=0;
for(let top of V){let q=V.filter(x=>subs(x,top)), f=q.filter(t=>q.every(x=>q.every(y=>!weak(x,y)||weak(x&t,y&t))));
let wrong=0;for(let x of f)for(let y of f)for(let t of q)if(weak(x,y)){crit++;if(!weak(x&t,y&t))wrong++}
if(wrong)throw Error('b');
if([3,7].includes(top)){
 let r=x=>[0,3,7][label(x)];for(let x of q){
 if(!f.includes(r(x))||!weak(x&r(x),x)||!weak(x&r(x),r(x))||f.includes(x)&&!f.includes(x&r(x)))throw Error('a');
 }}
counts.push(f)}
let J=counts[7].concat([5]), distinguish=x=>+(x===5||x===7);
for(let x of J)for(let y of J)if(subs(x,y)){
 if(distinguish(x)>distinguish(y)||weak(x,y)&&distinguish(x)!==distinguish(y))throw Error('c')
}
for(let x of [1,3,5])for(let y of [1,3,5])if(weak(x,y)&&distinguish(x)!==distinguish(y))notweak++;
return {counts,crit,notweak}
}
console.log(JSON.stringify(booleanTest()))
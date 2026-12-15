function chainTest(dims,cut=5,primes=[2,3,5]){
// The nonidentity maps in the index T. A map out of i is a list of j selections.
let morph=[{i:1,f:[0,0]},{i:2,f:[0]},{i:2,f:[1]},{i:2,f:[1,0]},{i:2,f:[0,0]},{i:2,f:[1,1]}];
let compose=(a,b)=>{let f=morph[b].f.map(x=>morph[a].f[x]);return morph.findIndex(o=>o.i===morph[a].i&&o.f.join()==f.join())}
let chains=[[],[],[]];for(let i of [1,2]){let walk=(p,a,x)=>{if(!chains[i][p])chains[i][p]=[];chains[i][p].push(a);if(p<cut+1)morph.forEach(({i:k,f},h)=>{if(x===k)walk(p+1,a.concat(h),f.length)})};walk(0,[],i)}
// A nonbase simplex of a wedge of simplicial spheres consists of the sphere number and its surjective list of vertices.
function tuples(i,q){let Y=['*'];for(let [s,m] of dims.entries()){function seq(t,x){if(t.length===q+1){if(x===m)Y.push(s+':'+t);return}seq(t+x,x);if(x<m)seq(t+(x+1),x+1)}seq('0',0)}
 let r=[];function join(x){if(x.length<i){for(let y of Y)join([...x,y]);return}if(x.every(t=>t==='*'))return;for(let j=0;j<q;j++)if(!x.some(y=>y!=='*'&&y[j+2]!==y[j+3]))return;r.push(x)}join([]);return r}
let face=(y,j)=>{if(y==='*')return y;let t=y.slice(2),v=t.slice(0,j)+t.slice(j+1);return new Set(v).size===new Set(t).size?y.slice(0,2)+v:'*'};
let id=(i,c,x)=>i+'~'+c.join('')+'~'+x.join('/'),base=[],key=[];
for(let n=0;n<=cut+1;n++){let B=[],J=new Map();for(let p=0;p<=n;p++)for(let i of [1,2])for(let x of tuples(i,n-p))for(let c of chains[i][p]){J.set(id(i,c,x),B.length);B.push([i,c,x])}base.push(B);key.push(J)}
let mat=[[]];
for(let n=1;n<=cut+1;n++)mat[n]=base[n].map(([i,c,x])=>{
 let a=new Map(),p=c.length,q=n-p;
 function add(t,src,w,b){let u=key[n-1].get(id(src,w,b));if(u!==undefined)a.set(u,(a.get(u)||0)+(-1)**t)}
 if(p){let f=morph[c[0]].f;add(0,f.length,c.slice(1),f.map(v=>x[v]));for(let j=1;j<p;j++){let m=compose(c[j-1],c[j]);if(m>=0)add(j,i,[...c.slice(0,j-1),m,...c.slice(j+1)],x)}
 add(p,i,c.slice(0,-1),x)}
 if(q)for(let j=0;j<=q;j++)add(p+j,i,c,x.map(y=>face(y,j)));
 let err=new Map();for(let [k,h] of a)for(let [l,z] of mat[n-1][k])err.set(l,(err.get(l)||0)+h*z);
 if([...err.values()].some(Boolean))throw Error('boundary squared');return [...a].filter(([j,t])=>t!==0)
})
let hom={};for(let l of primes){let rank=mat.map(cols=>{let piv=new Map(),mod=v=>((v%l)+l)%l;
 for(let col of cols){let v=new Map(col.map(([r,t])=>[r,mod(t)]).filter(([r,t])=>t));
 while(v.size){let r=Math.max(...v.keys()),t=v.get(r);if(!piv.has(r)){let a=1;while(mod(t*a)!==1)a++;piv.set(r,[...v].map(([s,w])=>[s,mod(w*a)]));break}
 for(let [s,w] of piv.get(r)){let b=mod((v.get(s)||0)-t*w);if(b)v.set(s,b);else v.delete(s)}}}return piv.size});
 hom[l]=base.slice(0,-1).map((B,i)=>B.length-rank[i]-rank[i+1])}
return {dims,chains:base.map(z=>z.length),hom}}

console.log(JSON.stringify([[1], [2], [1, 1], [1, 2], [2, 2], [3]].map(z=>chainTest(z))))
let bad; try{(function chainTest(dims,cut=5,primes=[2,3,5]){
// The nonidentity maps in the index T. A map out of i is a list of j selections.
let morph=[{i:1,f:[0,0]},{i:2,f:[0]},{i:2,f:[1]},{i:2,f:[1,0]},{i:2,f:[0,0]},{i:2,f:[1,1]}];
let compose=(a,b)=>{let f=morph[b].f.map(x=>morph[a].f[x]);return morph.findIndex(o=>o.i===morph[a].i&&o.f.join()==f.join())}
let chains=[[],[],[]];for(let i of [1,2]){let walk=(p,a,x)=>{if(!chains[i][p])chains[i][p]=[];chains[i][p].push(a);if(p<cut+1)morph.forEach(({i:k,f},h)=>{if(x===k)walk(p+1,a.concat(h),f.length)})};walk(0,[],i)}
// A nonbase simplex of a wedge of simplicial spheres consists of the sphere number and its surjective list of vertices.
function tuples(i,q){let Y=['*'];for(let [s,m] of dims.entries()){function seq(t,x){if(t.length===q+1){if(x===m)Y.push(s+':'+t);return}seq(t+x,x);if(x<m)seq(t+(x+1),x+1)}seq('0',0)}
 let r=[];function join(x){if(x.length<i){for(let y of Y)join([...x,y]);return}if(x.every(t=>t==='*'))return;for(let j=0;j<q;j++)if(!x.some(y=>y!=='*'&&y[j+2]!==y[j+3]))return;r.push(x)}join([]);return r}
let face=(y,j)=>{if(y==='*')return y;let t=y.slice(2),v=t.slice(0,j)+t.slice(j+1);return new Set(v).size===new Set(t).size?y.slice(0,2)+v:'*'};
let id=(i,c,x)=>i+'~'+c.join('')+'~'+x.join('/'),base=[],key=[];
for(let n=0;n<=cut+1;n++){let B=[],J=new Map();for(let p=0;p<=n;p++)for(let i of [1,2])for(let x of tuples(i,n-p))for(let c of chains[i][p]){J.set(id(i,c,x),B.length);B.push([i,c,x])}base.push(B);key.push(J)}
let mat=[[]];
for(let n=1;n<=cut+1;n++)mat[n]=base[n].map(([i,c,x])=>{
 let a=new Map(),p=c.length,q=n-p;
 function add(t,src,w,b){let u=key[n-1].get(id(src,w,b));if(u!==undefined)a.set(u,(a.get(u)||0)+(-1)**t)}
 if(p){let f=morph[c[0]].f;add(0,f.length,c.slice(1),f.map(v=>x[v]));for(let j=1;j<p;j++){let m=compose(c[j-1],c[j]);if(m>=0)add(j,i,[...c.slice(0,j-1),m,...c.slice(j+1)],x)}
 add(p,i,c.slice(0,-1),x)}
 if(q)for(let j=0;j<=q;j++)add(j,i,c,x.map(y=>face(y,j)));
 let err=new Map();for(let [k,h] of a)for(let [l,z] of mat[n-1][k])err.set(l,(err.get(l)||0)+h*z);
 if([...err.values()].some(Boolean))throw Error('boundary squared');return [...a].filter(([j,t])=>t!==0)
})
let hom={};for(let l of primes){let rank=mat.map(cols=>{let piv=new Map(),mod=v=>((v%l)+l)%l;
 for(let col of cols){let v=new Map(col.map(([r,t])=>[r,mod(t)]).filter(([r,t])=>t));
 while(v.size){let r=Math.max(...v.keys()),t=v.get(r);if(!piv.has(r)){let a=1;while(mod(t*a)!==1)a++;piv.set(r,[...v].map(([s,w])=>[s,mod(w*a)]));break}
 for(let [s,w] of piv.get(r)){let b=mod((v.get(s)||0)-t*w);if(b)v.set(s,b);else v.delete(s)}}}return piv.size});
 hom[l]=base.slice(0,-1).map((B,i)=>B.length-rank[i]-rank[i+1])}
return {dims,chains:base.map(z=>z.length),hom}}

)([1,2]);}catch(e){bad=String(e)}; console.log(JSON.stringify({bad,a:chainTest([3],7,[2,3])}))
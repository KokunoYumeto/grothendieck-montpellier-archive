// Independent normalized chain check for the selection calculation.
// Run with node sa42qa.js. Uses no tables of derived functors.
function selections(items,n,start=0,chosen=[],out=[]) {
  if(chosen.length===n){out.push(chosen.slice());return out;}
  for(let i=start;i+n-chosen.length<=items.length;i++){
    chosen.push(items[i]);selections(items,n,i+1,chosen,out);chosen.pop();
  }
  return out;
}
function vectors(q,m,r){
  const cuts=selections(Array.from({length:q},(_,i)=>1<<i),m).map(row=>row.reduce((a,b)=>a+b,0)).sort((a,b)=>a-b);
  return selections(cuts,r).filter(v=>v.reduce((a,b)=>a|b,0)===(1<<q)-1);
}
function faces(v,q){
  const out=new Map();
  for(let j=0;j<=q;j++){
    let w=[],sign=(-1)**j;
    for(const s of v){
      if((j===0 && s&1)||(j===q && s&(1<<(q-1)))||(j>0 && j<q && ((s>>(j-1))&3)===3)){sign=0;break}
      const a=j===0?s>>1:(s&((1<<j)-1))|((s>>j)<<(j-1));
      if(w.includes(a)){sign=0;break}
      for(const b of w)if(b>a)sign*=-1;
      w.push(a);
    }
    if(!sign)continue;
    if(w.reduce((a,b)=>a|b,0)!==(1<<(q-1))-1)continue;
    const key=w.sort((a,b)=>a-b).join(',');
    out.set(key,(out.get(key)||0)+sign);
  }
  return out;
}
function rank(columns,p){
  const basis=new Map();
  for(const original of columns){
    const col=new Map([...original].filter(([k,a])=>a%p!==0));
    while(col.size){
      let i=Infinity;
      for(const j of col.keys())if(j<i)i=j;
      const pivot=col.get(i);
      if(!basis.has(i)){
        let u=1;while(((u*pivot%p)+p)%p!==1)u++;
        for(const [j,a] of col)col.set(j,a*u%p);
        basis.set(i,col);break;
      }
      for(const [j,b] of basis.get(i)){
        const a=((col.get(j)||0)-pivot*b)%p;
        if(a===0)col.delete(j);else col.set(j,a);
      }
    }
  }
  return basis.size;
}
const primes=[2,3,5,7];
for(const [m,r] of [[1,2],[1,3],[1,4],[2,1],[2,2],[2,3],[2,4],[3,2],[3,3],[4,2]]){
  const v=[],d=[];
  for(let q=0;q<=m*r;q++){
    v[q]=vectors(q,m,r);
    const ids=new Map((v[q-1]||[]).map((w,i)=>[w.join(','),i]));
    d[q]=v[q].map(w=>new Map([...faces(w,q)].map(([k,a])=>{
      if(!ids.has(k))throw Error("unknown face");
      return [ids.get(k),a];
    })));
    if(q)for(const col of d[q]){
      const z=new Map();
      for(const [i,a] of col)for(const [j,b] of d[q-1][i])z.set(j,(z.get(j)||0)+a*b);
      if([...z.values()].some(x=>x!==0))throw Error('d^2 failure');
    }
  }
  const check=[];
  for(const p of primes){
    const ranks=d.map(rows=>rank(rows,p));
    const h=v.map((rows,i)=>rows.length-ranks[i]-(ranks[i+1]||0));
    const expected=m%2===1||p===2||r%p<=1;
    if(h.some(x=>x<0)||h.some(x=>x!==0)!==expected)throw Error('weight failure '+[m,r,p,h]);
    check.push('F'+p+'='+h.map((x,i)=>x?i+'^'+x:'').filter(x=>x).join(','));
  }
  console.log('m='+m+' r='+r+' dims='+v.map(x=>x.length).join(',')+' '+check.join(' '));
}
console.log('Passed: d^2=0 over Z, all 40 nonvanishing checks. Empty entries mean zero. i^a records dimension a in degree i before the shift by r-1.');

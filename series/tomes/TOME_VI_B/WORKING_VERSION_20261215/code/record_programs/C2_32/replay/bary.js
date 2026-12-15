function runBarycentresChecks() {
  const assert = (b,t) => {if(!b) throw new Error(t)};
  const tests = [];
  // A simplex of Delta^d/boundary is represented by the positions
  // at which the underlying surjection increases.
  function words(q,d,n) {
    const full=(1<<q)-1, cuts=[], answer=[];
    for(let u=0;u<=full;++u) {
      let c=0;
      for(let v=u;v;v&=v-1) ++c;
      if(c===d) cuts.push(u);
    }
    function extend(w,i,a) {
      if(w.length===n) {
        if(a===full) answer.push(w);
        return;
      }
      for(let j=i;j<cuts.length;++j) extend([...w,cuts[j]],j,a|cuts[j]);
    }
    extend([],0,0);
    return answer;
  }
  function boundary(w,q,basis) {
    const out = new Map();
    // Extreme faces are zero by coverage of first and last cut.
    for(let i=1;i<q;++i) {
      const pair=3<<(i-1);
      if(w.some(u=>(u&pair)===pair)) continue;
      const next=w.map(u=>(u&((1<<i)-1))|((u&~((1<<i)-1))>>1)).sort((a,b)=>a-b);
      const idx=basis.get(next.join());
      assert(idx!==undefined,'missing face');
      const v=(out.get(idx)||0)+(i%2?-1:1);
      if(v) out.set(idx,v); else out.delete(idx);
    }
    return out;
  }
  function rank(cols,p) {
    const piv=new Map(),residue=x=>((x%p)+p)%p;
    for(const c of cols) {
      const b=new Map();
      for(const [i,v] of c) if(residue(v)) b.set(i,residue(v));
      while(b.size) {
        let i=-1; for(const j of b.keys()) if(i<j)i=j;
        const v=b.get(i);
        if(!piv.has(i)) {
          let inv=1;
          while(residue(inv*v)!==1) ++inv;
          for(const [j,a] of b) b.set(j,residue(inv*a));
          piv.set(i,b); break;
        }
        for(const [j,a] of piv.get(i)) {
          const z=residue((b.get(j)||0)-v*a);
          if(z) b.set(j,z); else b.delete(j);
        }
      }
    }
    return piv.size;
  }
  for(const d of [1,2,3,4]) for(let n=1;n<=(d===1?6:d===2?4:d===3?3:2);++n) {
    let basis=new Map(), last=[], dims=[], ranks={}, series={};
    for(let p of [2,3,5,7]) ranks[p]=[];
    for(let q=0;q<=d*n;++q) {
      const terms=words(q,d,n);
      const cols=terms.map(w=>boundary(w,q,basis));
      for(const c of cols) {
        const b=new Map();
        for(const [j,r] of c) for(const [i,s] of last[j])
          b.set(i,(b.get(i)||0)+r*s);
        assert(Array.from(b.values()).every(x=>x===0),'boundary squared');
      }
      for(const p in ranks)ranks[p].push(rank(cols,+p));
      dims.push(terms.length);last=cols;basis=new Map(terms.map((w,i)=>[w.join(),i]));
    }
    for(const p in ranks) {
      const r=ranks[p], B=dims.map((a,i)=>a-r[i]-(r[i+1]||0));
      const nz=B.some(x=>x>0);
      assert(B.every(x=>x>=0),'negative Betti number');
      assert(nz===(d===1?n===1:d%2===0||n%p<2),'support failure '+[d,n,p]);
      series[p]=B.map((b,i)=>b?i+'^'+b:'').filter(Boolean).join('+')||'0';
    }
    tests.push({dimension:d,weight:n,simplexCounts:dims,nonzeroBetti:series});
  }
  return JSON.stringify(tests,null,1)+'\n';
}
process.stdout.write(runBarycentresChecks());

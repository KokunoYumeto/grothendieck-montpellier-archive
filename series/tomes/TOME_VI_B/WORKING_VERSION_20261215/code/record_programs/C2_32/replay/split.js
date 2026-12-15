// Standalone ES2020 controls, independent of package dependencies.
(function (print) {
  const assert = (ok, message) => { if (!ok) throw Error(message) }
  function power(a,b,p) {
    let v=1
    for (let i=0;i<b;i++) v=v*a%p
    return v
  }
  const mod=(a,p)=>(a%p+p)%p
  let fox=0,wrong=0,roots=0
  // Trace every letter as a path, distinct formal edges z,b.
  for(const p of [2,3,5,7,11,13,17,19,23,29,31,37,41,43])
    for(const m of [3,5])
      for(let t=1;t<p;t++) {
        let f=0,g=0
        for(let j=0;j<m;j++) {
          f+=(-1)**j*power(t,j,p)
          if(j%2) g+=power(t,j,p)
        }
        f=mod(f,p)
        assert(mod((1+t)*f-1-power(t,m,p),p)==0,'cyclotomic')
        if(!f && p!=m) {
          roots++
          assert(power(t,p==2?m:2*m,p)==1,'order')
        }
        for(let q=1;q<p;q++) {
          let prefix=1,B=0,Z=0,lastB=0
          const letter=(b,inverse)=>{
            const v=b?q:t
            if(inverse) prefix=prefix*power(v,p-2,p)%p
            const s=(inverse?-prefix:prefix)
            if(b) B+=s
            else Z+=s
            if(!inverse) prefix=prefix*v%p
          }
          for(let j=0;j<m;j++) {
            assert(prefix==(j%2?q:1),'prefix')
            lastB=B
            for(let i=0;i<j;i++) letter(false,false)
            letter(true,j%2==1)
            for(let i=0;i<j;i++) letter(false,true)
          }
          assert(prefix==q && mod(B-f,p)==0 && mod(Z-(1-q)*g,p)==0,'chain')
          if(q!=1) {
            const corrupted=lastB+q*(B-lastB)
            assert(mod(corrupted-f,p)!=0,'erroneous final prefix')
            wrong++
          }
          fox++
        }
      }
  print({fox,wrong,roots})
  // In F_3[z]/Phi_10 test 10th power one and exclude smaller orders.
  const v=[1,0,0,0],trace=[]
  let w=v
  for(let j=1;j<=10;j++) {
    const [a,b,c,d]=w
    w=[-d,a+d,b-d,c+d].map(n=>mod(n,3))
    if(String(w)==String(v)) trace.push(j)
  }
  assert(String(trace)=='10','p=3 power')
  print({phi10_returns:trace})
  let survivors=0,earlyDeaths=0,endpoints=0
  for(const p of [2,3,5,7,11,13,17,19,23]) {
    const P=BigInt(p)
    for(let b=1n;b<=150n;b++) {
      let U=1n
      while((U-1n)*(P-1n)<=b) U*=P
      let D=U,E=1n,early=0n,F=1n
      for(let i=0;i<60;i++) {
        assert(E<D && E*(P-1n)==(D/U)*(P-1n)+b*((D/U)-1n),'late powers')
        if(early>=F) earlyDeaths++
        survivors++
        D*=P
        E=E*P+b
        F*=P
        early=early*P+b
      }
    }
    for(let d=2;d<p;d++)
      for(let r=d;r<3*p;r++)
        for(let s=1;s<=2*p;s++) {
          const h=Math.min(r%p,(r+s)%p)
          if(h<=d) continue
          const w=r%p==h?r:r+s,b=w-h+1
          assert(b>0 && b%p==1 && d-1+1<h,'weight and generic dimension')
          endpoints++
        }
  }
  assert(earlyDeaths>0,'need an early-stage negative control')
  print({survivors,earlyDeaths,endpoints})
  // Truncated polynomial products with square-zero independent variables.
  for(let n=1;n<=15;n++) {
    let v=0
    for(let j=0;j<n;j++) {
      const bit=1<<j
      assert(!(v&bit),'square-free product survives')
      v|=bit
      assert(!!(v&bit),'repeating a variable kills the product')
    }
    assert(v==(1<<n)-1,'top monomial')
  }
  print('Independent variables, stages 1 through 15, passed')
})(x => typeof text==='function' ? text(x) : console.log(JSON.stringify(x)))

// Usage: node qa.js, in the directory containing the named sections.
const fs=require('node:fs');
const files=['fibre','minimum','arrows','equality','tests','coefficient','baire','countable','homology','finite','dimension','table'];
const labels=[],refs=new Set();
for (const f of files) {
  const t=fs.readFileSync(f+'.tex','utf8');
  const u=t.replace(/(^|[^\\])%.*/gm,'$1');
  const stack=[];
  let h=0;
  for (const m of u.matchAll(/\\(begin|end)\{([^{}]+)\}/g)){
    if(m[1]==='begin')stack.push(m[2]); else if(stack.pop()!==m[2])throw Error('bad environment '+f)}
  if(stack.length)throw Error('missing environment '+f);
  for(const x of u.replace(/\\[{}]/g,'').matchAll(/[{}]/g)){
    h+=x[0]==='{'?1:-1;if(h<0)throw Error('closing '+f)}
  if(h!==0)throw Error('unmatched '+f);
  for(const m of u.matchAll(/\\label\{([^{}]+)\}/g))labels.push(m[1]);
  for(const m of u.matchAll(/\\(?:eq)?ref\{([^{}]+)\}/g))refs.add(m[1]);
}
if(labels.length!==new Set(labels).size)throw Error('label collision');
const scope=fs.readFileSync('scope.txt','utf8').trim().split('\n').filter(Boolean).map(x=>x.split('|')[0]);
const missing=scope.filter(x=>!labels.includes(x));
if(missing.join()!=='thm:rc42-power')throw Error('scope mismatch '+missing.join());
console.log(files.length+' sections checked for matching TeX environments and braces, '+labels.length+' unique labels. The separate power theorem is supplied by FB42.');
console.log('Prior labels referenced: '+[...refs].filter(x=>!labels.includes(x)).sort().join(' '));

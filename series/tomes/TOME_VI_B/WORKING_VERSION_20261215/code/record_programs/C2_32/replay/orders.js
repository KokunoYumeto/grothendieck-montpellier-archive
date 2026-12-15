const enumerate=(m)=>{
let s=m-1,I=Array.from({length:m},(_,i)=>i),pairs=I.flatMap(i=>I.filter(j=>j>i&&i>0&&j<s).map(j=>[i,j])),stats=[0,0,0,0,0],ex=[];
for(let mask=0;mask<1<<pairs.length;mask++){
 let L=I.map(i=>I.map(j=>i==0||j==s||i==j));pairs.forEach(([i,j],k)=>{if(mask>>k&1)L[i][j]=true});
 let down=I.map(k=>I.filter(j=>L[j][k])),meet=I.map(i=>I.map(j=>down[i].find(x=>L[x][j]&&down[i].every(y=>!L[y][j]||L[y][x]))));
 if(meet.flat().includes(undefined))continue;
 let edges=I.flatMap(i=>I.filter(j=>i<j&&L[i][j]).map(j=>[i,j]));if(edges.some(([i,j])=>down[i].some(k=>!L[k][j])))continue;
 stats[0]++;let E=I.map(i=>I.map(j=>edges.findIndex(([x,y])=>x==i&&y==j)));
 let tri=edges.flatMap(([i,k],t)=>down[k].filter(j=>i<j&&j<k&&L[i][j]).map(j=>(1<<E[i][j])|(1<<E[j][k])|(1<<t)));
 let conv=down.map((a,k)=>{let v=[];for(let r=1;r<1<<m;r++){let A=I.filter(i=>r>>i&1);if(A.some(i=>!L[i][k]))continue;if(A.some(i=>A.some(j=>a.some(t=>L[i][t]&&L[t][j]&&!(r>>t&1)))))continue;let cut=0;edges.forEach(([i,j],e)=>{if(L[j][k]&&((r>>i^r>>j)&1))cut|=1<<e});v.push([r,cut])}return v});
 outer:for(let w=0;w<1<<edges.length;w++){
 if(tri.some(t=>{let h=(~w)&t;return h&&!(h&h-1)}))continue;stats[1]++;
 let W=(i,j)=>i==j||Boolean(w>>E[i][j]&1),U=edges.filter((_,k)=>w>>k&1);
 let F=down.map((a,k)=>a.filter(i=>U.every(([l,r])=>!L[r][k]||W(meet[i][l],meet[i][r]))));
 if(I.every(i=>F[s].some(x=>L[i][x]&&W(i,x))))continue;stats[2]++;
 for(let k of I){let f=F[k].reduce((a,i)=>a|1<<i,0);if(conv[k].some(([r,c])=>!(r&f)&&!(c&w)))continue outer}stats[3]++;
 for(let k of I)for(let [i,j] of U)if(F[k].includes(i)&&F[k].includes(j)&&down[k].some(t=>!W(meet[t][i],meet[t][j])))continue outer;
 stats[4]++;ex.push({L:edges.filter(([i,j])=>i>0&&j<s),W:U,F:F[s]})
 }
}return {stats,ex}}
;
console.log(JSON.stringify(enumerate(6)));
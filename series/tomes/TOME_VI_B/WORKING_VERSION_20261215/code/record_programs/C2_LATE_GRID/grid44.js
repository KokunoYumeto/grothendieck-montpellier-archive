const text = x => console.log(JSON.stringify(x));
function verifyGrid44(){
let gridCount=0,pointCount=0,noTerminal=0
for(let a=2;a<=8;a++)for(let b=2;b<=8;b++){
let X=Array.from({length:2*a+1},(_,i)=>Array.from({length:2*b+1},(_,j)=>[i,j])).flat()
let U=X.filter(([i,j])=>!i||!j||i===2*a||j===2*b)
let le=(x,y)=>x.every((v,i)=>v===y[i]||v%2===0&&Math.abs(y[i]-v)===1)
let corner=0
for(let t of X){
let L=U.filter(x=>le(x,t))
let term=L.filter(x=>L.every(y=>le(y,x)))
let init=L.filter(x=>L.every(y=>le(x,y)))
let d=t.map((v,i)=>Math.min(v,2*(i?b:a)-v)),k=Math.min(...d)
if((L.length>0)!==(k<=1))throw Error('closure')
if(k===1&&Math.max(...d)===1){if(L.length!==5||init.length||term.length||L.filter(x=>L.filter(y=>le(x,y)||le(y,x)).length===3).length!==3)throw Error('corner');corner++}
else if(k<=1&&term.length!==1)throw Error('missing terminal')
pointCount++
}
if(corner!==4)throw Error('corner count')
gridCount++;noTerminal+=corner
}
return {gridCount,pointCount,noTerminal}
}
text(verifyGrid44())

export function describe(row,factor=1){
  if(row.length!==6||!row.every(v=>Number.isFinite(v)&&v>0&&v<=1e9)||
    !Number.isFinite(factor)||factor<.7||factor>1.3) throw RangeError();
  const [a,p,l,w,h,e]=row;
  if(w>l||h<a||e>1||p*p<4*Math.PI*a*.97) throw RangeError();
  const ratios=[l/w,a/h,4*Math.PI*a/(p*p),Math.sqrt(4*a/Math.PI)/l,4*a/(Math.PI*l*w),e];
  const logs=row.slice(0,5).map((v,i)=>Math.log(v*factor**[2,1,1,1,2][i]));
  return ratios.concat(logs);
}
export function predict(model,features){
  let z=model.center.map((v,i)=>(features[i]-v)/model.std[i]);
  for(const [i,{w,b}] of model.layers.entries()){
    const next=b.slice();
    for(let j=0;j<z.length;j++)
      for(let k=0;k<next.length;k++)next[k]+=w[j][k]*z[j];
    z=i===2?next:next.map(x=>Math.max(x,0));
  }
  const max=Math.max(...z),e=z.map(v=>Math.exp(v-max)),total=e.reduce((a,b)=>a+b);
  const p=e.map(v=>v/total),top=z.indexOf(max);
  return {top,p,set:model.classes.filter((_,i)=>p[i]>=model.threshold[i])};
}

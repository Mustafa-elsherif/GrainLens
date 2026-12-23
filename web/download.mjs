export function build(rows,names,factor){
  return {scale:factor,rows:rows.map(({row,size,shape,split,uncertain})=>({
    id:row.id,size:names[size.top],shape:names[shape.top],candidates:size.set,
    disagreement:split,uncertain,review:split||uncertain}))};
}
export function download(payload){
  const a=document.createElement('a');
  a.href=URL.createObjectURL(new Blob([JSON.stringify(payload,null,2)],{type:'application/json'}));
  a.download='grainlens-review.json';a.click();
  setTimeout(()=>URL.revokeObjectURL(a.href),1500);
}

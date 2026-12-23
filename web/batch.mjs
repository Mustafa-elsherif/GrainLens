import {describe,predict} from './inference.mjs';
export function parse(text){
  if(text.length>500000)throw RangeError();
  const rows=text.replace(/^\uFEFF/,'').trim().split(/\r?\n/);
  if(rows.shift()!=='id,area,perimeter,major,minor,convex,extent'||!rows.length||rows.length>2000)throw RangeError();
  const seen=new Set();
  return rows.map(row=>{
    const [id,...fields]=row.split(',');
    if(!/^[a-zA-Z0-9][a-zA-Z0-9_-]{0,39}$/.test(id)||seen.has(id)||
       !fields.every(x=>/^\d+(?:\.\d+)?$/.test(x)))throw RangeError();
    const raw=fields.map(Number);
    describe(raw);seen.add(id);return {id,raw};
  });
}
export function assess(row,models,factor){
  const x=describe(row.raw,factor);
  const [size,shape]=models.map(model=>predict(model,x));
  const split=size.top!==shape.top;
  const uncertain=size.set.length!==1||size.set[0]!==models[0].classes[size.top];
  return {row,size,shape,split,uncertain,review:split||uncertain};
}

export function summarize(items){
  const labeled=items.filter(r=>Number.isInteger(r.row.label));
  function accuracy(key){
    return labeled.length?labeled.filter(r=>r[key].top===r.row.label).length/labeled.length:null;
  }
  return {count:items.length,review:items.filter(r=>r.review).length,
    split:items.filter(r=>r.split).length,size:accuracy('size'),shape:accuracy('shape')};
}
export function filter(rows,mode){
  return rows.filter(r=>mode==='all'||r[mode]);
}

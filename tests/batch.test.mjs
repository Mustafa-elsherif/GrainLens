import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {parse,assess} from '../web/batch.mjs';
import {filter,summarize} from '../web/summary.mjs';
import {build} from '../web/download.mjs';
const models=['size','shape'].map(k=>JSON.parse(readFileSync('web/'+k+'.json')));
const csv=readFileSync('web/example.csv','utf8');
test('sample totals and review agreement',()=>{
  const items=JSON.parse(readFileSync('web/samples.json')).map(r=>assess(r,models,1));
  assert.equal(filter(items,'review').length,612);
  assert.equal(summarize(items).review,612);
});
test('private batches cannot inherit accuracy or export measurements',()=>{
  const rows=parse(csv).map(r=>assess(r,models,1));
  assert.equal(summarize(rows).size,null);
  assert.equal(build(rows,models[0].classes,1).rows[0].raw,undefined);
});
test('reject invalid IDs, duplicates and extreme numbers',()=>{
  for(const input of [csv.replace('6604','=1'),csv+csv.split('\n')[1],csv.replace('6604,','6604,Infinity,')])
    assert.throws(()=>parse(input));
});

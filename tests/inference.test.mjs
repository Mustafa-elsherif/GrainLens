import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {describe,predict} from '../web/inference.mjs';
const ref=JSON.parse(readFileSync('tests/reference.json'));
for(const name of ['shape','size'])test(name+' probability and scale parity',()=>{
  const m=JSON.parse(readFileSync('web/'+name+'.json'));
  const results=JSON.parse(readFileSync('web/benchmark.json')).models[name].neural;
  for(const {raw,[name]:p} of ref){
    predict(m,describe(raw)).p.forEach((v,i)=>assert.ok(Math.abs(v-p[i])<1e-7));
  }
  for(const {scale,accuracy,coverage} of results.shift){
    let hits=0,sets=0;
    for(const {raw,label} of ref){
      const r=predict(m,describe(raw,scale));
      hits+=Number(r.top===label);
      sets+=Number(r.set.includes(m.classes[label]));
    }
    assert.equal(hits/ref.length,accuracy);
    assert.equal(sets/ref.length,coverage);
  }
});

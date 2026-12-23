import {assess,parse} from './batch.mjs';
import {filter,summarize} from './summary.mjs';

export class Session{
  constructor(models,rows){
    this.models=models;this.sample=rows;
    this.load(rows);
  }
  load(rows=this.sample){
    this.source=rows;this.private=rows!==this.sample;
    this.scale(100);
  }
  scale(percent){
    this.percent=percent;
    this.results=this.source.map(r=>assess(r,this.models,percent/100));
    this.summary=summarize(this.results);
  }
  async read(file){
    if(file.size>500000)throw RangeError();
    const rows=parse(await file.text());
    this.load(rows);
  }
  select(mode){return filter(this.results,mode)}
}

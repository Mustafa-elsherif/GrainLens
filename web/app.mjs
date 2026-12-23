import {Session} from './session.mjs';
import {labels} from './text.mjs';
import {curve,geometry} from './visual.mjs';
import {download,build} from './download.mjs';
const $=id=>document.getElementById(id);
const pct=v=>v===null?'—':(v*100).toFixed(2)+'%';
function el(tag,value){
  const node=document.createElement(tag); node.textContent=value;return node;
}
function start(size,shape,samples,bench){
  const s=new Session([size,shape],samples),names=size.classes;
  let ar=true,t,selected;
  function detail(){
    const item=selected.find(r=>String(r.row.id)===$('id').value);
    $('detail').hidden=!item;$('empty').hidden=!!item;
    if(!item)return;
    geometry($('sketch'),item.row,s.percent/100);
    $('truth').textContent=t.reference+' · '+(names[item.row.label]??t.na);
    $('decision').textContent=item.review?t.review:t.ok;
    $('answers').replaceChildren(...[item.size,item.shape].map((r,i)=>{
      const block=el('div','');
      block.append(el('b',t.models[i]+' · '+names[r.top]+' '+pct(r.p[r.top])),
         el('p',t.set+' · '+(r.set.join(' / ')||t.none)));
      return block;
    }));
  }
  function choose(){
    const old=$('id').value;
    selected=s.select($('filter').value);
    $('id').replaceChildren(...selected.map(r=>new Option('#'+r.row.id,r.row.id)));
    if(selected.some(r=>String(r.row.id)===old))$('id').value=old;
    $('export').disabled=!selected.length;
    detail();
  }
  function render(){
    $('scale').value=s.percent;
    $('pct').textContent=s.percent+'%';
    $('source').textContent=s.private?t.source:t.demo;
    const m=s.summary;
    $('cards').replaceChildren(...[m.count,m.review,pct(m.size),pct(m.shape)].map((v,i)=>{
      const d=el('div',t.cards[i]);d.className='card';d.append(el('strong',v));return d;
    }));
    curve($('chart'),bench,s.percent);
    choose();
  }
  function language(){
    t=ar?labels.ar:labels.en;
    document.documentElement.lang=ar?'ar':'en';
    document.documentElement.dir=ar?'rtl':'ltr';
    $('lang').textContent=ar?'English':'العربية';
    document.querySelectorAll('[data-i]').forEach(n=>n.textContent=t[n.dataset.i]);
    const mode=$('filter').value;
    $('filter').replaceChildren(...['all','review','split','uncertain'].map((v,i)=>new Option(t.filters[i],v)));
    $('filter').value=mode||'all';
    const head=el('tr','');
    head.append(...[t.scale,...t.models].map(x=>el('th',x)));
    $('scores').replaceChildren(head,...bench.models.size.neural.shift.map((r,j)=>{
      const tr=el('tr','');
      tr.append(...[pct(r.scale),pct(r.accuracy),pct(bench.models.shape.neural.shift[j].accuracy)].map(x=>el('td',x)));
      return tr;
    }));
    render();
  }
  $('lang').onclick=()=>{ar=!ar;language()};
  $('scale').oninput=()=>{s.scale(Number($('scale').value));render()};
  $('restore').onclick=()=>{s.scale(100);render()};
  $('id').onchange=detail;
  $('filter').onchange=choose;
  $('export').onclick=()=>download(build(selected,names,s.percent/100));
  $('reset').onclick=()=>{
    s.load();$('file').value='';$('warning').textContent='';$('filter').value='all';render();
  };
  $('file').onchange=async()=>{
    const file=$('file').files[0];
    if(!file)return;
    $('file').disabled=$('reset').disabled=true;
    try{
      await s.read(file);$('filter').value='all';$('warning').textContent='';render();
    }catch{
      $('file').value='';$('warning').textContent=t.bad;
    }finally{$('file').disabled=$('reset').disabled=false}
  };
  language();$('lab').hidden=false;$('loading').hidden=true;
}
Promise.all(['size','shape','samples','benchmark'].map(async k=>{
  const r=await fetch(k+'.json');if(!r.ok)throw Error();return r.json();
})).then(d=>start(...d)).catch(()=>$('loading').textContent='تعذّر تحميل التجربة · Data unavailable');

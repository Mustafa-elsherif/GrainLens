const NS='http://www.w3.org/2000/svg';
function svg(root,name,attrs,text=''){
  const el=document.createElementNS(NS,name);
  for(const [k,v] of Object.entries(attrs))el.setAttribute(k,v);
  el.textContent=text;root.append(el);return el;
}
export function curve(root,benchmark,percent){
  root.replaceChildren();
  const x=p=>53+(p-70)*7,y=v=>172-v*150;
  for(const tick of [.25,.50,.75,1]){
    svg(root,'path',{d:'M53 '+y(tick)+'H473',stroke:'#dfdcd4'});
    svg(root,'text',{x:2,y:y(tick)+4},Math.round(100*tick)+'%');
  }
  for(let i=70;i<=130;i+=10)svg(root,'text',{x:x(i),y:193,'text-anchor':'middle'},i+'%');
  svg(root,'path',{d:'M'+x(percent)+' 12V172',stroke:'#807262','stroke-dasharray':'4 4'});
  for(const [name,color] of [['shape','#913f26'],['size','#176c51']]){
    const points=benchmark.models[name].neural.shift.map(r=>[x(r.scale*100),y(r.accuracy),r.accuracy]);
    svg(root,'polyline',{points:points.map(([a,b])=>a+','+b).join(' '),stroke:color,'stroke-width':3,fill:'none'});
    for(const [cx,cy,val] of points){
      const dot=svg(root,'circle',{cx,cy,r:4.5,fill:color});
      svg(dot,'title',{},(val*100).toFixed(2)+'%');
    }
  }
}
export function geometry(root,row,scale){
  root.replaceChildren();
  const [,,major,minor]=row.raw;
  const f=114/Math.max(650,major);
  svg(root,'rect',{width:320,height:152,rx:16,fill:'#f0ebdc'});
  for(let i=10;i<320;i+=15)svg(root,'path',{d:'M'+i+' 133v'+(i%30===10?10:5),stroke:'#a79f8e'});
  for(const [k,style] of [[scale,{fill:'#bd6a3b'}],[1,{fill:'none',stroke:'#4b3522','stroke-dasharray':'5 4'}]]){
    svg(root,'ellipse',{cx:160,cy:67,rx:major*f*k,ry:minor*f*k,...style});
  }
  svg(root,'path',{d:'M'+(160-major*f*scale)+' 67h'+major*2*f*scale,stroke:'white'});
}

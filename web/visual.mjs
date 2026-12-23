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

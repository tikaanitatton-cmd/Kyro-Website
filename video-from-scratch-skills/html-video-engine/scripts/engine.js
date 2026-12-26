/* Deterministic timeline engine for code-drawn video.
 * Every visual state is a pure function of time t (seconds): window.__seek(t).
 * No CSS animations, no setTimeout, no requestAnimationFrame: the renderer steps time itself,
 * so the output is identical on every run and never drops frames.
 *
 * API (all times in seconds):
 *   const T = Timeline({duration: 12});
 *   T.show('#scene1', 0, 4);                       // element exists only from 0 to 4 (display toggled)  // 4th arg = display value when visible (default "block"; use "flex" for flex scenes)
 *   T.to('#title', {opacity:1, y:0}, 0.3, 0.6, {from:{opacity:0,y:40}, ease:'expoOut'});
 *   T.stagger('.word', {opacity:1,y:0}, 1.0, 0.5, 0.06, {from:{opacity:0,y:30}});
 *   T.counter('#num', 0, 1250, 2, 1.2, {prefix:'$', decimals:0});   // number count-up
 *   T.on(t => draw(t));                            // canvas/SVG hook, called on every seek
 *   T.ready();                                     // call once after defining everything
 * Animatable props: opacity, x, y, scale, scaleX, scaleY, rotate (deg), blur (px), plus
 * any numeric CSS custom property written as '--name'. Colors: use two stacked elements and fade.
 */
(function(){
  const EASE={
    linear:t=>t,
    easeIn:t=>t*t*t,
    easeOut:t=>1-Math.pow(1-t,3),
    easeInOut:t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2,
    expoOut:t=>t===1?1:1-Math.pow(2,-10*t),
    backOut:t=>{const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(t-1,3)+c1*Math.pow(t-1,2)},
    spring:t=>{ if(t===0||t===1) return t; return 1-Math.exp(-6*t)*Math.cos(10*t) },
    snap:t=>t<1?0:1
  };
  const TRANSFORM=['x','y','scale','scaleX','scaleY','rotate'];
  const DEFAULTS={opacity:1,x:0,y:0,scale:1,scaleX:1,scaleY:1,rotate:0,blur:0};
  function Timeline(opts){
    const tw=[], shows=[], hooks=[], counters=[], state=new Map();
    const duration=opts.duration;
    function els(sel){ return typeof sel==='string'?Array.from(document.querySelectorAll(sel)):(sel.length!==undefined?Array.from(sel):[sel]); }
    function st(el){ if(!state.has(el)) state.set(el,Object.assign({},DEFAULTS)); return state.get(el); }
    function applyEl(el){
      const s=st(el);
      el.style.opacity=s.opacity;
      const tr=`translate(${s.x}px,${s.y}px) rotate(${s.rotate}deg) scale(${s.scale*s.scaleX},${s.scale*s.scaleY})`;
      el.style.transform=tr;
      el.style.filter=s.blur>0.01?`blur(${s.blur}px)`:'none';
      for(const k in s){ if(k.startsWith('--')) el.style.setProperty(k,s[k]); }
    }
    const api={
      duration,
      show(sel,start,end,disp){ els(sel).forEach(e=>shows.push({e,start,end,disp})); return api; },
      to(sel,props,start,dur,o){
        o=o||{}; const ease=EASE[o.ease||'easeOut']; if(!ease) throw new Error('unknown ease '+o.ease);
        els(sel).forEach((e,i)=>{ const d=(o.delayEach||0)*i; tw.push({e,props,from:o.from||null,start:start+d,dur,ease}); });
        return api;
      },
      stagger(sel,props,start,dur,gap,o){ o=Object.assign({},o,{delayEach:gap}); return api.to(sel,props,start,dur,o); },
      counter(sel,from,to,start,dur,o){ o=o||{}; els(sel).forEach(e=>counters.push({e,from,to,start,dur,o,ease:EASE[o.ease||'easeOut']})); return api; },
      on(fn){ hooks.push(fn); return api; },
      seek(t){
        // 1. reset every animated element to defaults then replay tweens in order (pure function of t)
        const touched=new Set(); tw.forEach(x=>touched.add(x.e));
        touched.forEach(e=>{ state.set(e,Object.assign({},DEFAULTS)); });
        // initial 'from' state of each element = from of its earliest tween, applied before it starts
        const byEl=new Map(); tw.forEach(x=>{ if(!byEl.has(x.e)) byEl.set(x.e,[]); byEl.get(x.e).push(x); });
        byEl.forEach((list,e)=>{
          list.sort((a,b)=>a.start-b.start);
          const s=st(e);
          const first=list[0]; if(first.from) Object.assign(s,first.from);
          list.forEach(x=>{
            const keys=Object.keys(x.props);
            // implicit from: current value (after earlier tweens) unless explicit
            if(t<x.start){ if(x.from) keys.forEach(k=>{ if(k in x.from) s[k]=x.from[k]; }); return; }
            const p=Math.min(1,Math.max(0,(t-x.start)/x.dur)), k2=x.ease(p);
            keys.forEach(k=>{
              const a=(x.from&&k in x.from)?x.from[k]:(k in s?s[k]:(DEFAULTS[k]!==undefined?DEFAULTS[k]:0));
              s[k]=a+(x.props[k]-a)*k2;
            });
          });
          applyEl(e);
        });
        shows.forEach(x=>{ x.e.style.display=(t>=x.start&&t<x.end)?(x.disp||'block'):'none'; });
        counters.forEach(c=>{
          const p=Math.min(1,Math.max(0,(t-c.start)/c.dur)); const v=c.from+(c.to-c.from)*c.ease(p);
          const d=c.o.decimals||0; let txt=v.toFixed(d); if(c.o.commas!==false){ const parts=txt.split('.'); parts[0]=parts[0].replace(/\B(?=(\d{3})+(?!\d))/g,','); txt=parts.join('.'); }
          c.e.textContent=(c.o.prefix||'')+txt+(c.o.suffix||'');
        });
        hooks.forEach(fn=>fn(t));
      },
      ready(){
        window.__duration=duration;
        window.__seek=t=>{ api.seek(t); };
        window.__ready=true;
        api.seek(0);
      }
    };
    return api;
  }
  window.Timeline=Timeline; window.EASE=EASE;
})();

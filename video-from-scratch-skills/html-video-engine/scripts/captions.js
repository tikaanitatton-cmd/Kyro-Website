/* Deterministic word-by-word captions for engine.js timelines.
 *   Captions({words:[{w,s,e}], el:'#caps', maxWords:3, maxChars:18, activeClass:'on'})
 * Groups words into short lines (2-4 words, break on punctuation), shows one group at a time,
 * highlights the active word. Call inside T.on(...) via the returned function:
 *   const C = Captions({...}); T.on(C);
 * Style the container (#caps) and .cw (word) / .cw.on (active) in your CSS.
 * Keep captions inside the safe zone (above ~y 1440 on 1080x1920; clear of the right 14%).
 */
(function(){
  window.Captions=function(o){
    const host=document.querySelector(o.el), words=o.words, maxW=o.maxWords||3, maxC=o.maxChars||18;
    const groups=[]; let cur=[], chars=0;
    words.forEach((w,i)=>{
      cur.push(w); chars+=w.w.length+1;
      const brk=/[.!?,;:]$/.test(w.w)||cur.length>=maxW||chars>=maxC;
      if(brk||i===words.length-1){ groups.push(cur); cur=[]; chars=0; }
    });
    const spans=groups.map(g=>g.map(w=>{ const s=document.createElement('span'); s.className='cw'; s.textContent=w.w; return s; }));
    let shown=-1;
    return function(t){
      let gi=-1;
      for(let i=0;i<groups.length;i++){ const g=groups[i]; const end=(groups[i+1]?groups[i+1][0].s:g[g.length-1].e+0.25); if(t>=g[0].s-0.05&&t<end){ gi=i; break; } }
      if(gi!==shown){ host.textContent=''; if(gi>=0) spans[gi].forEach((s,k)=>{ host.appendChild(s); host.appendChild(document.createTextNode(' ')); }); shown=gi; }
      if(gi>=0) groups[gi].forEach((w,k)=>{ const s=spans[gi][k]; const on=t>=w.s; s.classList.toggle(o.activeClass||'on',t>=w.s&&t<(groups[gi][k+1]?groups[gi][k+1].s:w.e+0.2)); s.style.visibility=on?'visible':'hidden'; });
    };
  };
})();

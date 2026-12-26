# Recipes (all deterministic, engine.js)

**Word-by-word headline**: wrap each word in `<span class="w">` (inline-block, margin-right .22em). `T.stagger('#h1 .w',{opacity:1,y:0},0.3,0.5,0.1,{from:{opacity:0,y:70},ease:'expoOut'})`.

**Wipe reveal (clip)**: `<div class="clip"><div class="in">TEXT</div></div>` with `.clip{overflow:hidden}`; tween `.in` from `y:110%`-equivalent px (`from:{y:140}` to `{y:0}`).

**Count-up stat**: `T.counter('#num',0,1250,2,1.4,{prefix:'$',ease:'expoOut'})`. Always end on the exact claimed number and hold it at least 1 s.

**Screen shake / hit**: `T.on(t=>{const k=Math.max(0,1-(t-4.0)/0.25); el.style.translate=`${Math.sin(t*90)*14*k}px ${Math.cos(t*70)*10*k}px`})`.

**Parallax drift**: two layers, `x = -t*8` and `x = -t*20`; slow (4-25 px/s) so it reads as depth, not motion sickness.

**Progress / loading bar**: set width in `T.on` from `t`; the only place `linear` is right.

**Logo reveal**: logo fades in with `scale .9 -> 1` over 0.5 s `backOut`, hold 1.2 s, nothing else moving. Use client files only.

**Seeded randomness**: `function rnd(seed){return function(){seed|=0;seed=seed+0x6D2B79F5|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}`.

**Glitch (use sparingly)**: for 0.15 s duplicate a text layer at +/-6 px in cyan/magenta with `mix-blend-mode:screen`.

**Transitions between scenes**: overlap scene A exit and scene B entrance by 0.2 s; use a 0.15 s whip (x slide 80 px with blur 12 px) timed to a whoosh SFX.

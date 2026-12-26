---
name: animated-stats-and-charts
description: Animate numbers, bar charts, line charts, progress rings and comparison graphics in a from-scratch video using engine.js (HTML/SVG/canvas). Use for stat reveals, before/after comparisons, price breakdowns, process timelines and any data the video must show honestly.
---

# Animated stats and charts

## Honesty rules (non-negotiable)
Only use numbers the client or a cited source provided. Show the source in small text when it is a statistic ("Source: ..."). Charts start at zero; no truncated axes; no cherry-picked ranges; label units. If you have no data, use clearly labelled placeholders (`[CLIENT STAT]`) and never ship a fabricated figure.

## Count-up number
`T.counter('#num', 0, 1250, 3.4, 1.4, {prefix:'$', ease:'expoOut'})`. Land on the exact value, hold 1 s+, add a hit SFX on landing. Use `suffix:'%'` for percentages, `decimals:1` where needed.

## Bar chart (SVG, driven by t)
```html
<svg id="bars" width="900" height="600"></svg>
<script>
const data=[{l:'Wash',v:30},{l:'Wax',v:55},{l:'Ceramic',v:95}], max=100, el=document.getElementById('bars');
T.on(t=>{ el.innerHTML=data.map((d,i)=>{
  const p=EASE.expoOut(Math.min(1,Math.max(0,(t-3.4-i*0.15)/0.7))), h=d.v/max*480*p;
  return `<rect x="${60+i*290}" y="${520-h}" width="220" height="${h}" rx="14" fill="${i==2?'#ff5a1f':'#3a465a'}"/>
          <text x="${170+i*290}" y="560" text-anchor="middle" fill="#fff" font-size="40">${d.l}</text>
          <text x="${170+i*290}" y="${510-h}" text-anchor="middle" fill="#fff" font-size="48" font-weight="800">${Math.round(d.v*p)}</text>`}).join('') });
</script>
```
Highlight the one bar that carries the message with the accent; others neutral.

## Progress ring
SVG circle with `stroke-dasharray=circumference`, `stroke-dashoffset = C*(1-p)`, `p` from `EASE.easeOut`. Centre a counter inside.

## Before/after slider
Two stacked images (client photos only), `clip-path: inset(0 X% 0 0)` where X sweeps 100 -> 0 over 1.2 s using `T.on`. Label BEFORE/AFTER. Never stage or alter results; only real client photos.

## Timeline / process (3-5 steps)
Circles on a line; each step's circle scales in (0.3 s `backOut`) on its spoken word, label fades below. Connect with a line drawn by `scaleX`. Max 5 steps.

## Layout
One chart per scene, at least 40% of the frame, labels 40 px+ on 1080 wide, no legends if direct labels fit, 2.5-4 s per chart.

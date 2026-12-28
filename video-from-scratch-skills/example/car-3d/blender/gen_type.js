// Renders the giant behind-the-car words to transparent PNGs (same layout code as index.html). node gen_type.js
const {chromium}=require('playwright'); const fs=require('fs'), path=require('path');
const TXT={hook:[['SWIRL','MARKS?'],['#ffffff','#ff5a1f']],watch:[['WATCH','THIS.'],['#ffffff','#ff5a1f']],corr:[['PAINT','CORRECTED.'],['#ffffff','#ff5a1f']],zero:[['ZERO','SWIRLS.'],['#ffffff','#ff5a1f']],book:[['BOOK','NOW.'],['#ffffff','#ff5a1f']]};
(async()=>{const b=await chromium.launch(); const p=await b.newPage(); await p.setContent('<canvas id=c></canvas>');
 await p.evaluate(()=>document.fonts.load('900 200px Inter'));
 for(const k in TXT){ const url=await p.evaluate(([lines,cols])=>{const c=document.getElementById('c'),x=c.getContext('2d'); c.width=2048;
  const fs=lines.map(l=>{x.font='900 300px Inter, Helvetica, Arial, sans-serif'; x.letterSpacing='-9px'; return Math.min(640,300*1900/x.measureText(l).width);});
  c.height=Math.ceil(fs.reduce((a,f)=>a+f*0.86,0)+80); x.clearRect(0,0,c.width,c.height); let y=40;
  lines.forEach((l,i)=>{ y+=fs[i]*0.80; x.font=`900 ${fs[i]}px Inter, Helvetica, Arial, sans-serif`; x.letterSpacing=`${-fs[i]*0.03}px`; x.textAlign='center'; x.shadowColor='rgba(0,0,0,0.75)'; x.shadowBlur=70; x.shadowOffsetY=18; x.fillStyle=cols[i]; x.fillText(l,1024,y); x.shadowColor='transparent'; y+=fs[i]*0.06; });
  return c.toDataURL('image/png');},TXT[k]);
  fs.writeFileSync(path.join(__dirname,'type',k+'.png'),Buffer.from(url.split(',')[1],'base64')); console.log(k);}
 await b.close();})();

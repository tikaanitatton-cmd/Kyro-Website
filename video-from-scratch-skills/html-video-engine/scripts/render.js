#!/usr/bin/env node
/* Render an HTML timeline (see engine.js) to MP4, frame by frame.
 * Usage: node render.js <scene.html> <out.mp4> [--fps 30] [--width 1080] [--height 1920]
 *                       [--audio mix.wav] [--crf 18] [--from 0] [--to 99999] [--png]
 * Needs: Node, playwright (chromium installed), ffmpeg on PATH.
 * First arg may be an http(s) URL (needed for pages that load ES modules / glTF files: serve the folder with `python3 -m http.server`).
 * WebGL (three.js) works headless through SwiftShader (software): about 2-4 s per 1080x1920 frame; render chunks in parallel with --from/--to and concat.
 * Set NODE_PATH to a folder containing playwright if it is installed globally.
 * Silent video if --audio is omitted. Use --from/--to (seconds) to render a short preview range.
 */
const {spawn}=require('child_process');
const path=require('path');
let chromium; try{ ({chromium}=require('playwright')); }catch(e){ console.error('playwright not found. npm i playwright (or set NODE_PATH).'); process.exit(2); }
const a=process.argv.slice(2);
if(a.length<2){ console.error('usage: render.js scene.html out.mp4 [--fps 30] [--width 1080] [--height 1920] [--audio f] [--crf 18] [--from s] [--to s] [--png]'); process.exit(1); }
const isUrl=/^https?:\/\//.test(a[0]); const html=isUrl?a[0]:path.resolve(a[0]), out=path.resolve(a[1]);
const opt=(n,d)=>{ const i=a.indexOf('--'+n); return i>=0?a[i+1]:d; };
const fps=+opt('fps',30), W=+opt('width',1080), H=+opt('height',1920), crf=opt('crf','18'), audio=opt('audio',null);
const from=+opt('from',0), toArg=+opt('to',1e9), png=a.includes('--png'), seq=opt('seq',null);   // --seq <dir> : write transparent PNG frames (needs ?overlay=1 style pages) instead of an mp4
(async()=>{
  const browser=await chromium.launch({args:['--force-color-profile=srgb','--font-render-hinting=none','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
  const page=await browser.newPage({viewport:{width:W,height:H},deviceScaleFactor:1});
  page.on('pageerror',e=>{ console.error('PAGE ERROR:',e.message); });
  page.on('console',m=>{ if(m.type()==='error') console.error('CONSOLE ERROR:',m.text()); });
  await page.goto(isUrl?html:'file://'+html);
  await page.waitForFunction(()=>window.__ready===true,null,{timeout:180000});
  await page.evaluate(()=>document.fonts.ready);
  const duration=await page.evaluate(()=>window.__duration);
  const end=Math.min(toArg,duration), n=Math.round((end-from)*fps);
  console.log(`rendering ${n} frames (${from}s-${end}s at ${fps} fps, ${W}x${H})`);
  const fs=require('fs'); if(seq) fs.mkdirSync(seq,{recursive:true});
  const args=['-y','-loglevel','error','-f','image2pipe','-framerate',String(fps),'-c:v',png?'png':'mjpeg','-i','-'];
  if(audio) args.push('-ss',String(from),'-i',path.resolve(audio),'-t',String(end-from));
  args.push('-c:v','libx264','-preset','medium','-crf',crf,'-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart','-r',String(fps));
  if(audio) args.push('-c:a','aac','-b:a','192k','-ar','48000','-shortest');
  args.push(out);
  const ff=seq?null:spawn('ffmpeg',args,{stdio:['pipe','inherit','inherit']});
  if(ff) ff.stdin.on('error',()=>{});
  const t0=Date.now();
  for(let i=0;i<n;i++){
    const t=from+i/fps;
    await page.evaluate(t=>window.__seek(t),t);
    if(seq){ await page.screenshot({type:'png',omitBackground:true,path:path.join(seq,String(Math.round(t*fps)).padStart(4,'0')+'.png')}); if(i%60===0) process.stdout.write(`\r${i}/${n}`); continue; }
    const buf=await page.screenshot(png?{type:'png'}:{type:'jpeg',quality:95});
    if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r));
    if(i%60===0) process.stdout.write(`\r${i}/${n}`);
  }
  if(ff){ ff.stdin.end();
  await new Promise(r=>ff.on('close',r)); }
  await browser.close();
  console.log(`\ndone in ${((Date.now()-t0)/1000).toFixed(1)}s -> ${out}`);
})().catch(e=>{ console.error(e); process.exit(1); });

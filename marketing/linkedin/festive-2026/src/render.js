// node render.js still <piece> <out.png> [t]   |   node render.js frames <piece> <dir> [fps]
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
(async()=>{const [mode,piece,out,arg]=process.argv.slice(2);
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:1400},deviceScaleFactor:1});
 const url='file://'+path.resolve(__dirname,'stage.html')+'?piece='+piece+(mode==='still'&&arg?'&t='+arg:'');
 await p.goto(url);await p.waitForFunction('window.READY===true',null,{timeout:60000});
 const st=await p.$('#stage');
 if(mode==='still'){await st.screenshot({path:out});}
 else{const fps=+(arg||30);const dur=await p.evaluate('window.DUR');fs.mkdirSync(out,{recursive:true});
  const n=Math.round(dur*fps);for(let i=0;i<n;i++){await p.evaluate(t=>window.seek(t),i/fps);await st.screenshot({path:`${out}/f${String(i).padStart(4,'0')}.png`});}
  console.log('frames',n);}
 await b.close()})();

const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file:///home/user/Project-del-Don/brag-output/work/index.html');await p.evaluate(()=>window.ready());
const r=await p.evaluate(()=>{window.render(19.5);const o=[];document.querySelectorAll('.scene').forEach(s=>{s.style.display='block';s.querySelectorAll('.el').forEach(e=>{if(!e.classList.contains('tee')&&!e.classList.contains('row')){const g=document.createRange();g.selectNodeContents(e);const bb=g.getBoundingClientRect();o.push([e.textContent.trim().slice(0,22),Math.round(bb.left),Math.round(bb.right),Math.round(bb.top),Math.round(bb.bottom)])}})});return o});
r.forEach(x=>console.log(x.join(' | ')));await b.close()})();

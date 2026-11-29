const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.goto('file:///home/user/Project-del-Don/brag-output-2026-11-29-215044/work/index.html');await p.evaluate(()=>window.ready());
 const ts=process.argv.slice(2).map(Number);
 for(const t of ts){await p.evaluate(t=>window.render(t),t);await p.screenshot({path:`/home/user/Project-del-Don/brag-output-2026-11-29-215044/work/stills/t${t.toFixed(2)}.png`})}
 await b.close();
})();

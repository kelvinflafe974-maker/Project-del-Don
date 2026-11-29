const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.goto('file:///home/user/Project-del-Don/brag-output-2026-11-29-213539/work/index.html');await p.evaluate(()=>window.ready());
 const ff=spawn('ffmpeg',['-y','-f','image2pipe','-framerate','30','-c:v','png','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','16','-preset','medium','video_silent.mp4'],{stdio:['pipe','inherit','inherit']});
 for(let f=0;f<600;f++){await p.evaluate(t=>window.render(t),f/30);const buf=await p.screenshot({type:'png'});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();
})();

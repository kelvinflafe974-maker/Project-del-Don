beat=0.5
D=[ # name, badge, tile, alt, beats, bg, fg
 ("God Is Working On Me","Bestseller","gwom-purple","gwom-mustard-gold",3,"#6a2bb5","#fff",110),
 ("GIVE","Bestseller","give-burgundy","give-sand",2,"#c9a24b","#0a0f1e",200),
 ("Redeemed","New","redeemed-black-front","redeemed-white-front",2,"#0b3a84","#fff",190),
 ("Pray Until Something Happens","New","puh-cream","puh-black-front",3,"#d9a521","#0a0f1e",104),
 ("PRAY","","pray-blue-black","pray-bottle-green",2,"#f6ecd6","#0a0f1e",200),
 ("Worship","New","worship-white","worship-black",2,"#0a0f1e","#fff",190),
 ("Praise","New","praise-black",None,2,"#5c1328","#fff",190),
 ("Powered By The Holy Spirit","New","holy-sand","holy-burgundy",4,"#c9a24b","#0a0f1e",112),
 ("Big Plans, Bigger God","New","plans-front","plans-back",3,"#0b3a84","#fff",112),
]
sc=[];t=2.0;rot=[-3,3]
for i,(n,b,tile,alt,nb,bg,fg,fs) in enumerate(D):
    s=t;e=t+nb*beat;r=rot[i%2];sw=1.0 if nb>2 else 0.5
    h=f'<div class="scene" id="d{i}" data-s="{s}" data-e="{e}" style="background:{bg};color:{fg}">\n'
    h+=f'  <div class="el cnt" data-k="up" data-t="{s}" data-d=".15" style="top:262px;left:60px;width:200px;text-align:left;color:{fg}">{i+1:02d}/09</div>\n'
    h+=f'  <img class="el tee" data-k="pop" data-r="{r}" data-t="{s}" data-d=".3" src="img/{tile}.jpg">\n'
    if alt: h+=f'  <img class="el tee" data-k="pop" data-r="{r}" data-t="{s+sw}" data-d=".12" src="img/{alt}.jpg">\n'
    if b: h+=f'  <div class="el sticker" data-k="pop" data-r="8" data-t="{s+0.25}" data-d=".25" style="top:262px;left:620px;width:auto;background:{fg};color:{bg}">{b}</div>\n'
    h+=f'  <div class="el name" data-k="slam" data-t="{s+0.25}" data-d=".2" style="top:1130px;font-size:{fs}px;color:{fg}">{n}</div>\n</div>\n'
    sc.append(h);t=e
assert abs(t-13.5)<1e-9,t
wall=['gwom-purple','give-burgundy','redeemed-black-front','puh-cream','pray-blue-black','worship-white','praise-black','holy-sand','plans-front']
w='<div class="scene" id="wall" data-s="13.5" data-e="16.5" style="background:#0a0f1e;color:#c9a24b">\n  <div class="el name" data-k="slam" data-t="13.5" data-d=".2" style="top:262px;font-size:92px;color:#c9a24b">The whole collection</div>\n'
for k,n in enumerate(wall):
    w+=f'  <img class="el wt" data-k="pop" data-r="{[-2,2,-1][k%3]}" data-t="{13.75+0.25*k}" data-d=".2" src="img/{n}.jpg" style="left:{60+(k%3)*280}px;top:{420+(k//3)*348}px">\n'
w+='</div>\n'
hook='''<div class="scene" id="h" data-s="0" data-e="2.0" style="background:#c9a24b;color:#0a0f1e">
  <div class="el cnt" data-k="up" data-t="0" data-d=".2" style="top:640px;color:#0a0f1e">DK FaithWear · Ghana</div>
  <div class="el name" data-k="slam" data-t="0.0" data-d=".2" style="top:700px;font-size:300px;color:#0a0f1e">Wear</div>
  <div class="el name" data-k="slam" data-t="0.5" data-d=".2" style="top:960px;font-size:300px;color:#0a0f1e">the</div>
  <div class="el name" data-k="slam" data-t="1.0" data-d=".2" style="top:1220px;font-size:300px;color:#0b3a84">Word.</div>
</div>
'''
out='''<div class="scene" id="o" data-s="16.5" data-e="20.0" data-last="1" style="background:#0a0f1e;color:#c9a24b">
  <div class="el cnt" data-k="up" data-t="16.5" data-d=".2" style="top:560px;color:#e3c47a">Create your own</div>
  <div class="el name" data-k="slam" data-t="16.5" data-d=".25" style="top:620px;font-size:150px;color:#c9a24b">DK FaithWear</div>
  <div class="el name" data-k="slam" data-t="17.0" data-d=".2" style="top:830px;font-size:84px;color:#fff">Tees from GHS 60</div>
  <div class="el" data-k="pop" data-r="-2" data-t="17.5" data-d=".25" style="top:1030px"><span class="btn">Order on WhatsApp</span></div>
  <div class="el url" data-k="up" data-t="18.0" data-d=".25" style="top:1200px">dk-faithwear.netlify.app</div>
</div>
'''
css='''<style>
@import url(fonts/local.css);
:root{--night:#0a0f1e;--gold:#c9a24b}
*{box-sizing:border-box;margin:0;padding:0}
body{background:#0a0f1e;width:1080px;height:1920px;overflow:hidden}
#stage{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'Inter',sans-serif}
.scene{position:absolute;inset:0;display:none}
.el{position:absolute;opacity:0;left:60px;width:820px;text-align:center}
.name{font-family:'Anton',sans-serif;text-transform:uppercase;line-height:.96;letter-spacing:.01em}
.cnt{font-family:'Inter';font-weight:600;font-size:26px;letter-spacing:.3em;text-transform:uppercase}
.tee{left:150px;top:310px;width:640px;height:800px;object-fit:cover;border-radius:6px;box-shadow:16px 16px 0 #0a0f1e}
.wt{width:270px;height:338px;object-fit:cover;border-radius:4px}
.sticker{font-family:'Inter';font-weight:700;font-size:26px;letter-spacing:.14em;text-transform:uppercase;padding:14px 26px;border-radius:999px;white-space:nowrap}
.btn{display:inline-block;background:#c9a24b;color:#0a0f1e;font-family:'Anton';font-size:68px;text-transform:uppercase;padding:22px 56px;border-radius:8px;box-shadow:10px 10px 0 #fff}
.url{font-family:'Inter';font-weight:500;font-size:40px;color:#efe7d6}
#flash{position:absolute;inset:0;background:#fff;opacity:0;pointer-events:none;z-index:9}
</style>'''
js='''<script>
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const oc=p=>1-Math.pow(1-p,3);
const ob=p=>{const c=1.7;return 1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2)};
const scenes=[...document.querySelectorAll('.scene')];
const cuts=scenes.map(s=>+s.dataset.s).filter(x=>x>0);
window.render=function(t){
  for(const s of scenes){
    const S=+s.dataset.s,E=+s.dataset.e,on=t>=S&&t<E;
    s.style.display=on?'block':'none';if(!on)continue;
    s.querySelectorAll('.el').forEach(el=>{
      const a=+el.dataset.t,d=+(el.dataset.d||.3),p=clamp((t-a)/d),k=el.dataset.k,r=+(el.dataset.r||0);
      let op=1,tf='';
      if(k==='slam'){op=clamp(p*5);tf=`scale(${1+.55*(1-oc(p))})`}
      else if(k==='pop'){op=clamp(p*6);tf=`rotate(${r+(1-oc(p))*-9}deg) scale(${.72+.28*ob(p)})`}
      else{op=oc(p);tf=`translateY(${(1-oc(p))*40}px)`}
      if(t<a)op=0;
      if(el.classList.contains('tee')&&p>=1)tf+=` translateY(${Math.sin((t-a)*5)*6}px)`;
      el.style.opacity=op;el.style.transform=tf;
    });
  }
  let f=0;for(const c of cuts){const d=t-c;if(d>=0&&d<.12)f=.75*(1-d/.12)}
  document.getElementById('flash').style.opacity=f;
};
window.ready=async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.complete?1:new Promise(r=>i.onload=i.onerror=r)));};
</script>'''
open('index.html','w').write('<!doctype html><html><head><meta charset="utf-8">'+css+'</head><body><div id="stage">\n'+hook+''.join(sc)+w+out+'<div id="flash"></div></div>'+js+'</body></html>')
print('ok')

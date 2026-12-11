B=60/72
def T(n): return round(n*B,4)
GOLD="#c9a24b"
sc=[];cut=[]
def scene(id,s,e,w,body,z=.06,bg=None):
    cut.append((s,w))
    st=f' style="background:{bg}"' if bg else ''
    return f'<div class="scene" id="{id}" data-s="{s}" data-e="{e}" data-w="{w}" data-z="{z}"{st}><div class="inner">\n{body}</div></div>\n'
# S1 hook 0-4b
s1=f'''<div class="glow" style="background:radial-gradient(800px 900px at 50% 38%,rgba(201,162,75,.30),rgba(10,15,30,0) 70%)"></div>
<img class="el logo" data-k="tee" data-t="0.0" data-d="1.0" src="img/logo.png" style="left:110px;top:330px;width:720px">
<div class="el big" data-k="track" data-ls0=".14" data-ls1=".04" data-t="{T(2)}" data-d="1.0" style="top:1120px;font-size:120px;color:#e3c47a">Wear the Word.</div>
'''
S=[scene("s1",0,T(4),"start",s1,.10)]
# S2 verse 4b-9b
t0=T(4);t1=T(9)
s2=f'''<div class="mos"></div>
<div class="el kick" data-k="fade" data-t="{t0+.2}" data-d=".5" style="top:430px">Our foundation</div>
<div class="el big" data-k="rise" data-t="{t0+.5}" data-d=".6" style="top:520px;font-size:104px;color:#fff;white-space:nowrap;left:0!important;width:940px!important">For I am not</div>
<div class="el big" data-k="rise" data-t="{t0+.9}" data-d=".6" style="top:640px;font-size:104px;color:#fff;white-space:nowrap;left:0!important;width:940px!important">ashamed of the</div>
<div class="el big" data-k="rise" data-t="{t0+1.3}" data-d=".6" style="top:760px;font-size:104px;color:#e3c47a;white-space:nowrap;left:0!important;width:940px!important">gospel of Christ</div>
<div class="el kick" data-k="fade" data-t="{t0+2.0}" data-d=".6" style="top:930px">Romans 1:16</div>
'''
S.append(scene("s2",t0,t1,"wipe",s2,.05))
# S3 four designs, 2 beats each
des=[("GIVE","Bestseller","give-burgundy"),("Redeemed","New","redeemed-black-front"),("Worship","New","worship-white"),("Praise","New","praise-black")]
t=t1
for i,(n,b,img) in enumerate(des):
    e=t+T(2)
    body=f'''<div class="glow" style="background:radial-gradient(760px 760px at 50% 38%,rgba(201,162,75,.38),rgba(10,15,30,0) 70%)"></div>
<img class="el tee" data-k="tee" data-t="{t}" data-d=".6" src="img/{img}.jpg">
<div class="el kick" data-k="fade" data-t="{t+.35}" data-d=".4" style="top:1150px">{b}</div>
<div class="el big" data-k="track" data-ls0=".16" data-ls1=".06" data-t="{t+.35}" data-d=".9" style="top:1205px;font-size:140px;color:#fff">{n}</div>
'''
    S.append(scene(f"d{i}",round(t,4),round(e,4),"wipe" if i==0 else "dip",body,.07)); t=e
# S4 wall 4b
p0=T(17);p1=T(22)
frames=''.join(f'<img class="pf" src="img/push/f{i:03d}.jpg">' for i in range(1,101))
sp=f'''<div class="pushv" data-p0="{p0}">{frames}</div><div class="pshade"></div>
<div class="el kick" data-k="fade" data-t="{p0+2.2}" data-d=".4" style="top:1250px">New</div>
<div class="el big" data-k="track" data-ls0=".16" data-ls1=".05" data-t="{p0+2.2}" data-d=".9" style="top:1305px;font-size:66px;color:#fff">Pray Until Something Happens</div>
'''
S.append(scene("push",round(p0,4),round(p1,4),"wipe",sp,.0))
w0=T(22);w1=T(26)
wall=['gwom-purple','give-burgundy','redeemed-black-front','puh-cream','pray-blue-black','worship-white','praise-black','holy-sand','plans-front']
s4=f'<div class="el big" data-k="track" data-ls0=".12" data-ls1=".05" data-t="{w0+.1}" data-d=".8" style="top:262px;font-size:92px;color:{GOLD}">The collection</div>\n'
for k,n in enumerate(wall):
    s4+=f'<img class="el wt" data-k="tile" data-t="{round(w0+.5+.2*k,3)}" data-d=".45" src="img/{n}.jpg" style="left:{60+(k%3)*280}px;top:{420+(k//3)*348}px">\n'
S.append(scene("wall",round(w0,4),round(w1,4),"wipe",s4,.04))
# S5 outro 3b
o0=T(26)
s5=f'''<div class="glow" style="background:radial-gradient(800px 800px at 50% 35%,rgba(201,162,75,.28),rgba(10,15,30,0) 70%)"></div>
<img class="el logo" data-k="tee" data-t="{o0+.1}" data-d=".8" src="img/logo.png" style="left:190px;top:330px;width:560px">
<div class="el big" data-k="rise" data-t="{o0+.6}" data-d=".5" style="top:950px;font-size:76px;color:#fff">Tees from GHS 60</div>
<div class="el" data-k="rise" data-t="{o0+1.0}" data-d=".5" style="top:1100px"><span class="btn">Order on WhatsApp</span></div>
<div class="el url" data-k="fade" data-t="{o0+1.5}" data-d=".5" style="top:1270px">dk-faithwear.netlify.app</div>
'''
S.append(scene("o",round(o0,4),25.0,"wipe",s5,.04).replace('data-w="wipe"','data-w="wipe" data-last="1"'))
css='''<style>
@import url(fonts/local.css);
*{box-sizing:border-box;margin:0;padding:0}
body{background:#0a0f1e;width:1080px;height:1920px;overflow:hidden}
#stage{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'Inter',sans-serif;background:#0a0f1e;color:#fff}
.scene{position:absolute;inset:0;display:none;background:linear-gradient(180deg,#0a0f1e,#070a14)}
.inner{position:absolute;inset:0;transform-origin:50% 55%}
.glow,.mos{position:absolute;inset:0}
.el{position:absolute;opacity:0;left:60px;width:820px;text-align:center}
.big{font-family:'Anton',sans-serif;text-transform:uppercase;line-height:1;left:0!important;width:940px!important;white-space:nowrap}
.kick{font-family:'Inter';font-weight:500;font-size:26px;letter-spacing:.42em;text-transform:uppercase;color:#c9a24b;left:0!important;width:940px!important;padding-left:.42em}
.logo{height:auto}
.tee{left:150px;top:300px;width:640px;height:800px;object-fit:cover;box-shadow:0 40px 90px rgba(0,0,0,.6)}
.wt{width:270px;height:338px;object-fit:cover;outline:1.5px solid rgba(201,162,75,.6);outline-offset:-1.5px}
.btn{display:inline-block;background:#c9a24b;color:#0a0f1e;font-family:'Anton';font-size:60px;letter-spacing:.06em;text-transform:uppercase;padding:22px 56px}
.url{font-family:'Inter';font-weight:500;font-size:38px;letter-spacing:.08em;color:#efe7d6;left:0!important;width:940px!important}
.pushv{position:absolute;inset:0;background:#000;overflow:hidden}.pf{position:absolute;left:0;top:-260px;width:1080px;height:1920px;object-fit:cover;display:none}.pshade{position:absolute;left:0;right:0;bottom:0;height:760px;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.85) 60%)}
.mos{opacity:.14;overflow:hidden}
.mos .c{position:absolute;top:0;width:360px}.mos img{display:block;width:360px;height:450px;object-fit:cover}
#wipe{position:absolute;top:-100px;height:2120px;width:1800px;left:0;background:linear-gradient(90deg,#0a0f1e 0%,#c9a24b 30%,#e3c47a 52%,#c9a24b 74%,#0a0f1e 100%);transform:translateX(-2000px) skewX(-10deg);z-index:8}
#dip{position:absolute;inset:0;background:#000;opacity:0;z-index:7;pointer-events:none}
#vig{position:absolute;inset:0;z-index:9;pointer-events:none;background:radial-gradient(ellipse at 50% 50%,rgba(0,0,0,0) 45%,rgba(0,0,0,.6) 100%)}
#grain{position:absolute;inset:-60px;z-index:10;pointer-events:none;opacity:.09;mix-blend-mode:overlay;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>")}
</style>'''
cuts_js=[(s,w) for s,w in cut]
js='''<script>
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const oc=p=>1-Math.pow(1-p,3);
const scenes=[...document.querySelectorAll('.scene')];
const tees=['gwom-purple','give-burgundy','praise-black','pray-bottle-green','puh-cream','holy-burgundy'];
document.querySelectorAll('.mos').forEach(m=>{[0,1,2].forEach(i=>{let h='<div class="c" style="left:'+i*360+'px">';for(let k=0;k<8;k++)h+='<img src="img/'+tees[(k*2+i)%6]+'.jpg">';m.insertAdjacentHTML('beforeend',h+'</div>')})});
const cuts=scenes.map(s=>({c:+s.dataset.s,w:s.dataset.w})).filter(x=>x.c>0);
const pf=[...document.querySelectorAll('.pf')];let pl=-1;
window.render=function(t){
  const pv=document.querySelector('.pushv');const pi=Math.max(0,Math.min(99,Math.floor((t-(+pv.dataset.p0))*24)));
  if(pi!==pl){if(pl>=0)pf[pl].style.display='none';pf[pi].style.display='block';pl=pi}
  for(const s of scenes){
    const S=+s.dataset.s,E=+s.dataset.e,on=t>=S&&t<E;
    s.style.display=on?'block':'none';if(!on)continue;
    const inner=s.firstElementChild;inner.style.transform=`scale(${1+(+s.dataset.z)*(t-S)/(E-S)})`;
    s.querySelectorAll('.mos .c').forEach((c,i)=>c.style.transform=`translateY(${-((t*(40+i*15))%1800)}px)`);
    s.querySelectorAll('.el').forEach(el=>{
      const a=+el.dataset.t,d=+(el.dataset.d||.5),p=clamp((t-a)/d),k=el.dataset.k;let op=oc(p),tf='';
      if(k==='track'){el.style.letterSpacing=(+el.dataset.ls0+(+el.dataset.ls1-+el.dataset.ls0)*oc(p))+'em'}
      else if(k==='rise'){tf=`translateY(${(1-oc(p))*36}px)`}
      else if(k==='tile'){tf=`scale(${1.1-.1*oc(p)})`}
      else if(k==='tee'){tf=`scale(${.93+.07*oc(p)})`}
      el.style.opacity=t<a?0:op;el.style.transform=tf;
    });
  }
  let x=-2000,dip=0;
  for(const {c,w} of cuts){
    if(w==='wipe'){const u=(t-(c-.25))/.5;if(u>=0&&u<=1)x=-1800+u*2880}
    else if(w==='dip'){if(t>=c-.15&&t<c)dip=(t-(c-.15))/.15;else if(t>=c&&t<c+.3)dip=1-(t-c)/.3}
  }
  document.getElementById('wipe').style.transform=`translateX(${x}px) skewX(-10deg)`;
  document.getElementById('dip').style.opacity=dip;
  document.getElementById('grain').style.backgroundPosition=`${(Math.floor(t*24)*53)%300}px ${(Math.floor(t*24)*97)%300}px`;
};
window.ready=async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.complete?1:new Promise(r=>i.onload=i.onerror=r)));};
</script>'''
open('index_push.html','w').write('<!doctype html><html><head><meta charset="utf-8">'+css+'</head><body><div id="stage">\n'+''.join(S)+'<div id="wipe"></div><div id="dip"></div><div id="vig"></div><div id="grain"></div></div>'+js+'</body></html>')
print(cut)

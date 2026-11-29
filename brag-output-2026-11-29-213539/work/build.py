import json
from PIL import Image
beat=0.5
designs=[ # name, badge, tile, alt, beats
 ("God Is Working On Me","Bestseller","gwom-purple","gwom-mustard-gold",3),
 ("GIVE","Bestseller","give-burgundy","give-sand",3),
 ("Redeemed","New","redeemed-black-front","redeemed-white-front",3),
 ("Pray Until Something Happens","New","puh-cream","puh-black-front",4),
 ("PRAY","","pray-blue-black","pray-bottle-green",3),
 ("Worship","New","worship-white","worship-black",3),
 ("Praise","New","praise-black",None,3),
 ("Powered By The Holy Spirit","New","holy-sand","holy-burgundy",4),
 ("Big Plans, Bigger God","New","plans-front","plans-back",4),
]
def glow(n):
    im=Image.open(f'img/{n}.jpg').convert('RGB');w,h=im.size;r,g,b=im.getpixel((int(w*.3),int(h*.62)))
    mx,mn=max(r,g,b),min(r,g,b)
    if mx==0 or (mx-mn)/mx<.3: return (201,162,75)
    return (r,g,b)
S=''; t=2.0; cuts=[0.0,2.0]; 
scenes=[]
for i,(name,badge,tile,alt,nb) in enumerate(designs):
    D=nb*beat; s=t; e=t+D
    gr,gg,gb=glow(tile); fs=84 if len(name)<=12 else (70 if len(name)<=22 else 62)
    h=f'<div class="scene" id="d{i}" data-s="{s}" data-e="{e}" data-x=".15">\n'
    h+=f'  <div class="glow" style="background:radial-gradient(700px 700px at 50% 38%,rgba({gr},{gg},{gb},.55),rgba(10,15,30,0) 70%)"></div>\n'
    h+=f'  <div class="el kick" data-t="{s}" data-d=".25" style="top:262px;font-size:24px">{i+1:02d} / 09</div>\n'
    h+=f'  <img class="el tee" data-nofx="1" data-k="pop" data-t="{s}" data-d=".35" data-float="1" src="img/{tile}.jpg" style="left:150px;top:320px;width:640px;height:800px">\n'
    if alt: h+=f'  <img class="el tee" data-nofx="1" data-k="fade" data-t="{s+1.0}" data-d=".2" data-float="1" src="img/{alt}.jpg" style="left:150px;top:320px;width:640px;height:800px">\n'
    if badge: h+=f'  <div class="el kick" data-t="{s+0.25}" data-d=".25" style="top:1166px;font-size:24px">{badge}</div>\n'
    h+=f'  <div class="el lux" data-t="{s+0.25}" data-d=".3" style="top:1214px;font-size:{fs}px;font-style:italic;white-space:normal;left:60px!important;width:820px!important;line-height:1.08">{name}</div>\n</div>\n'
    scenes.append(h); cuts.append(e); t=e
assert abs(t-17.0)<1e-6,t
mos=''.join(f'<div class="col" data-speed="{sp}" style="left:{l}px"></div>' for sp,l in((300,0),(-220,360),(380,720)))
hook=f'''<div class="scene" id="s0" data-s="0" data-e="2.0" data-x=".15">
  {mos}
  <div class="el kick" data-t="0.0" data-d=".3" style="top:690px">DK FaithWear &nbsp;·&nbsp; Ghana</div>
  <div class="el lux" data-t="0.0" data-d=".4" style="top:770px;font-size:150px">Wear the</div>
  <div class="el lux" data-t="0.5" data-d=".4" style="top:930px;font-size:190px"><em>Word.</em></div>
</div>
'''
out=f'''<div class="scene" id="s10" data-s="17.0" data-e="20.0" data-last="1">
  <div class="el kick" data-t="17.0" data-d=".4" style="top:600px;font-size:26px">Create your own</div>
  <div class="el lux" data-t="17.0" data-d=".5" style="top:670px;font-size:108px">DK <em>FaithWear</em></div>
  <div class="el sub" data-t="17.5" data-d=".4" style="top:850px">Tees from GHS 60</div>
  <div class="el" data-k="pop" data-t="18.0" data-d=".45" style="top:1000px"><span class="btn">Order on WhatsApp</span></div>
  <div class="el mono" data-t="18.5" data-d=".4" style="top:1170px">dk-faithwear.netlify.app</div>
</div>
'''
tpl=open('../../brag-output/work/index.html').read()
head=tpl[:tpl.index('<div id="stage">')+len('<div id="stage">')]
js=tpl[tpl.index('<script>'):]
head=head.replace('site/fonts/local.css','fonts/local.css').replace('.col{position','.glow{position:absolute;inset:0}\n.col{position')
js=js.replace('if(q>0){op*=1-q;','if(q>0){if(!el.dataset.nofx)op*=1-q;')
js=js.replace('site/assets/img/products/','img/').replace("const q=s.dataset.last?0:clamp((t-(E-.3))/.3);","const X=+(s.dataset.x||.3);const q=s.dataset.last?0:clamp((t-(E-X))/X);")
js=js.replace("const tees=['gwom-purple','give-sand','holy-burgundy','pray-bottle-green'];","const tees=['gwom-purple','give-burgundy','praise-black','pray-bottle-green','puh-cream','holy-burgundy'];").replace("tees[(k+i)%4]","tees[(k*2+i)%6]")
html=head+'\n'+hook+''.join(scenes)+out+'\n</div>\n'+js
open('index.html','w').write(html)
print(cuts)

import numpy as np, re, wave
SR=44100; D=20.0; N=int(SR*D); BPM=120; beat=60/BPM
html=open('index.html').read()
cuts=sorted(set(float(x) for x in re.findall(r'class="scene"[^>]*data-s="([\d.]+)"',html)))
ticks=sorted(set(float(x) for x in re.findall(r'data-t="([\d.]+)"',html)))
ticks=[t for t in ticks if t not in cuts and t>0.1]
rng=np.random.default_rng(7)
def mid(n): return 440*2**((n-69)/12)
def env(n,a,d,s=0.0):
    t=np.arange(n)/SR; return np.minimum(t/max(a,1e-4),1)*np.exp(-t/d)
def add(buf,t,x,g=1.0):
    i=int(t*SR); j=min(N,i+len(x))
    if i<N: buf[i:j]+=x[:j-i]*g
def lp(x,fc):
    a=np.exp(-2*np.pi*fc/SR); y=np.zeros_like(x); s=0.0
    for i in range(len(x)): s=(1-a)*x[i]+a*s; y[i]=s
    return y
def tone(f,dur,a=0.01,d=0.3,harm=(1,)):
    n=int(dur*SR); t=np.arange(n)/SR
    x=sum(np.sin(2*np.pi*f*(k+1)*t)/(k+1) for k in range(len(harm)))
    return x*env(n,a,d)
chords=[(57,[57,60,64]),(53,[53,57,60]),(48,[48,55,64]),(55,[55,59,62])]  # Am F C G (root, notes)
ch=lambda b:chords[(b//4)%4]
drums=np.zeros(N); bass=np.zeros(N); pad=np.zeros(N); mel=np.zeros(N); fx=np.zeros(N)
nb=int(D/beat)
for b in range(nb+1):
    t=b*beat; root,notes=ch(b)
    # pad: one per chord, on chord start
    if b%4==0:
        dur=min(4*beat+0.8,D-t)
        n=int(dur*SR); tt=np.arange(n)/SR
        x=sum(np.sin(2*np.pi*mid(m+d)*tt)*(1 if d==0 else .5) for m in notes for d in (0,))+0
        x=sum(np.sin(2*np.pi*mid(m)*tt*(1+dt))for m in notes for dt in(-.003,.003))
        e=np.minimum(tt/0.5,1)*np.minimum((dur-tt)/0.8,1).clip(0,1)
        add(pad,t,lp(x*e,1400)*0.05)
    if t>=2.0-1e-6 and t<D-0.3:
        # kick
        n=int(0.28*SR);tt=np.arange(n)/SR
        k=np.sin(2*np.pi*(46*tt+ (90-46)*0.05*(1-np.exp(-tt/0.05)))*1)*np.exp(-tt/0.11)
        add(drums,t,k,0.75)
        if b%2==1:
            cl=lp(rng.standard_normal(int(0.14*SR)),7000); cl=(cl-lp(cl,1200))*np.exp(-np.arange(len(cl))/(SR*0.035)); add(drums,t,cl,0.9)
        # soft hat offbeat
        h=lp(rng.standard_normal(int(0.05*SR)),9000); h=h-lp(h,3000)
        add(drums,t+beat/2,h*np.exp(-np.arange(len(h))/(SR*0.012)),0.16)
        add(drums,t+beat/4,h*np.exp(-np.arange(len(h))/(SR*0.008)),0.07)
        # bass
        add(bass,t,lp(tone(mid(root-24+0),beat*0.95,0.01,0.35,(1,2)),500),0.42)
    # arp pluck every half beat from 6.0
    if t>=2.0-1e-6 and t<D-0.4:
        for h2 in (0,1):
            tt2=t+h2*beat/2
            note=notes[(b*2+h2)%3]+12
            add(mel,tt2,lp(tone(mid(note),0.5,0.004,0.16,(1,2,3)),2800),0.10)
# hook motif before drums: sparse bell on beats 0 and 2
for t in (0.0,beat*2):
    add(mel,t,tone(mid(81),1.2,0.004,0.5,(1,2)),0.06)
# sfx: riser into each cut, boom on cut, ticks on entries
def whoosh(dur):
    n=int(dur*SR); x=lp(rng.standard_normal(n),3000)-lp(rng.standard_normal(n)*0,200)
    x=lp(x,2500)*np.linspace(0,1,n)**2; return x
for c in cuts:
    if c>0.01:
        add(fx,c-0.35,whoosh(0.35),0.10)
        root=ch(int(round(c/beat)))[0]
        add(fx,c,tone(mid(root-12),0.7,0.003,0.25),0.22)
for t in ticks:
    root,notes=ch(int(t/beat+1e-6))
    f=mid(notes[1]+24)
    add(fx,t,tone(f,0.35,0.002,0.09,(1,2)),0.05)
# final chord swell tail
add(fx,16.5,tone(mid(69),2.0,0.002,0.9,(1,2,3)),0.07)
dry=drums+bass+pad+mel+fx
# reverb on pad/mel/fx
ir_n=int(1.4*SR); ir=rng.standard_normal(ir_n)*np.exp(-np.arange(ir_n)/(SR*0.35)); ir=lp(ir,4500); ir/=np.abs(ir).sum()**0.5
wet_src=pad+mel+fx
wet=np.fft.irfft(np.fft.rfft(wet_src,N+ir_n)*np.fft.rfft(ir,N+ir_n))[:N]
mix=dry+wet*0.9
mix*=np.minimum(1,(D-np.arange(N)/SR)/0.5)  # 0.5s fade tail
mix*=0.89/np.abs(mix).max()
w=wave.open('music.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
w.writeframes((mix*32767).astype(np.int16).tobytes());w.close()
print('cuts',cuts,'ticks',len(ticks),'peak',np.abs(mix).max())

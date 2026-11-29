import numpy as np, re, wave
SR=44100;D=20.0;N=int(SR*D);B=60/72
rng=np.random.default_rng(11)
html=open('index.html').read()
sc=[(float(s),w) for s,w in re.findall(r'data-s="([\d.]+)" data-e="[\d.]+" data-w="(\w+)"',html)]
main=[s for s,w in sc if w=='wipe'];dips=[s for s,w in sc if w=='dip']
ticks=sorted(set(float(x) for x in re.findall(r'data-t="([\d.]+)"',html)))
def mid(n):return 440*2**((n-69)/12)
def lp(x,fc):
    a=np.exp(-2*np.pi*fc/SR);y=np.empty_like(x);s=0.0
    for i in range(len(x)):
        s=(1-a)*x[i]+a*s;y[i]=s
    return y
def add(buf,t,x,g=1.0):
    i=int(t*SR);j=min(N,i+len(x))
    if 0<=i<N:buf[i:j]+=x[:j-i]*g
def tone(f,dur,a=0.01,d=0.3,h=(1,)):
    n=int(dur*SR);t=np.arange(n)/SR
    x=sum(np.sin(2*np.pi*f*(k+1)*t)/(k+1) for k in range(len(h)))
    return x*np.minimum(t/max(a,1e-4),1)*np.exp(-t/d)
chords=[[57,60,64],[53,57,60],[48,55,64],[55,59,62]]
drone=np.zeros(N);pad=np.zeros(N);hit=np.zeros(N);fx=np.zeros(N);bell=np.zeros(N)
tt=np.arange(N)/SR
drone+=np.sin(2*np.pi*55*tt)*0.35*np.minimum(tt/1.5,1)+np.sin(2*np.pi*110*tt)*0.08
# pad per chord (4 beats)
for k in range(int(D/(4*B))+1):
    t=k*4*B;ch=chords[k%4];dur=min(4*B+1.2,D-t)
    if dur<=0:break
    n=int(dur*SR);x=np.arange(n)/SR
    s=sum(np.sin(2*np.pi*mid(m)*x*(1+dt)) for m in ch for dt in(-.004,.004))
    e=np.minimum(x/1.0,1)*np.clip((dur-x)/1.2,0,1)
    add(pad,t,lp(s*e,1200),0.05)
# heartbeat low pulse from verse onward
def kick(g):
    n=int(0.5*SR);x=np.arange(n)/SR
    return np.sin(2*np.pi*(42*x+30*0.07*(1-np.exp(-x/0.07))))*np.exp(-x/0.18)*g
t=main[0]
while t<D-0.8:
    add(hit,t,kick(.55));t+=B
# booms + risers on main cuts
def boom():
    n=int(2.2*SR);x=np.arange(n)/SR
    b=np.sin(2*np.pi*(34*x+40*0.25*(1-np.exp(-x/0.25))))*np.exp(-x/0.9)
    nz=lp(rng.standard_normal(n),900)*np.exp(-x/0.5)
    return b*0.9+nz*0.8
def riser(dur):
    n=int(dur*SR);x=np.arange(n)/SR
    nz=rng.standard_normal(n);y=lp(nz,2500)-lp(nz,400)
    return y*(x/dur)**2.2
for c in main:
    add(hit,c,boom(),0.9);add(fx,c-1.0,riser(1.0),0.22)
for c in dips:
    n5=int(.5*SR);add(hit,c,kick(1.0)+lp(rng.standard_normal(n5),700)*np.exp(-np.arange(n5)/(SR*.12)),0.6)
# bells on text reveals (high, sparse)
last=-9
for t in ticks:
    if t-last<0.45 or t<0.3 or t>19.0:continue
    last=t;root=chords[int(t/(4*B))%4]
    add(bell,t,tone(mid(root[1]+24),1.4,0.003,0.5,(1,2,3)),0.05)
# final held chord
add(bell,17.5,tone(mid(69),2.5,0.01,1.2,(1,2)),0.08)
dry=drone+pad+hit+fx+bell
ir_n=int(2.4*SR);ir=rng.standard_normal(ir_n)*np.exp(-np.arange(ir_n)/(SR*0.7));ir=lp(ir,3500);ir/=np.abs(ir).sum()**0.5
src=pad+bell+fx+hit*0.4
wet=np.fft.irfft(np.fft.rfft(src,N+ir_n)*np.fft.rfft(ir,N+ir_n))[:N]
mix=dry+wet*0.9
mix=np.tanh(mix*0.9)
mix*=np.minimum(1,(D-tt)/0.8)
mix*=0.80/np.abs(mix).max()
w=wave.open('music.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
w.writeframes((mix*32767).astype(np.int16).tobytes());w.close()
print('main',main,'dips',dips,'peak',np.abs(mix).max())

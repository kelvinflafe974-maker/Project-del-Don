import numpy as np, re, wave
SR=44100;D=25.0;N=int(SR*D);B=60/72
rng=np.random.default_rng(5)
html=open('index_push.html').read()
sc=[(float(s),w) for s,w in re.findall(r'data-s="([\d.]+)" data-e="[\d.]+" data-w="(\w+)"',html)]
main=[s for s,w in sc if w=='wipe'];dips=[s for s,w in sc if w=='dip']
ticks=sorted(set(float(x) for x in re.findall(r'data-t="([\d.]+)"',html)))
mid=lambda n:440*2**((n-69)/12)
def lp(x,fc):
    a=np.exp(-2*np.pi*fc/SR);y=np.empty_like(x);s=0.0
    for i in range(len(x)):
        s=(1-a)*x[i]+a*s;y[i]=s
    return y
def add(buf,t,x,g=1.0):
    i=int(t*SR);j=min(N,i+len(x))
    if 0<=i<N:buf[i:j]+=x[:j-i]*g
def pluck(f,dur=0.9,d=0.28):
    n=int(dur*SR);t=np.arange(n)/SR
    x=sum(a*np.sin(2*np.pi*f*(k+1)*t)*np.exp(-t*(k*3)) for k,a in enumerate((1,.45,.25,.12,.06)))
    return x*np.minimum(t/0.004,1)*np.exp(-t/d)
# C G Am F, 4 beats each: (bass, triad)
chords=[(36,[60,64,67]),(43,[59,62,67]),(45,[60,64,69]),(41,[60,65,69])]
ch=lambda t:chords[int(t/(4*B))%4]
pad=np.zeros(N);arp=np.zeros(N);bass=np.zeros(N);drums=np.zeros(N);fx=np.zeros(N);bell=np.zeros(N)
tt=np.arange(N)/SR
for k in range(int(D/(4*B))+1):
    t=k*4*B;b,tri=chords[k%4];dur=min(4*B+1.0,D-t)
    if dur<=0:break
    n=int(dur*SR);x=np.arange(n)/SR
    s=sum(np.sin(2*np.pi*mid(m-12)*x*(1+dt)+0.4*np.sin(2*np.pi*4.5*x)*0.01) for m in tri for dt in(-.003,0,.003))
    e=np.minimum(x/0.8,1)*np.clip((dur-x)/1.0,0,1)
    add(pad,t,lp(s*e,1600),0.05)
# arpeggio: quarter-beat eighths from the verse; sparse in the hook
step=B/2;t=0.0;i=0
while t<D-0.8:
    b,tri=ch(t)
    if t<main[0]:
        if i%2==0:add(arp,t,pluck(mid(tri[i//2%3]+12),1.2,0.4),0.10)
    else:
        pat=[0,1,2,1,2,1,2,1]
        add(arp,t,lp(pluck(mid(tri[pat[i%8]%3]+(12 if i%8>3 else 0))),4500),0.10)
    t+=step;i+=1
# bass on beats, drums
for bi in range(int(D/B)):
    t=bi*B
    if t>=main[0]-1e-6 and t<D-0.8:
        b,_=ch(t);add(bass,t,lp(pluck(mid(b+12),B*0.95,0.35),500),0.28)
        n=int(0.35*SR);x=np.arange(n)/SR
        add(drums,t,np.sin(2*np.pi*(50*x+30*0.05*(1-np.exp(-x/0.05))))*np.exp(-x/0.12),0.45)
    if t>=main[1]-1e-6 and t<D-0.8:
        if bi%2==1:
            cl=lp(rng.standard_normal(int(.14*SR)),6500);cl=(cl-lp(cl,1500))*np.exp(-np.arange(len(cl))/(SR*.04));add(drums,t,cl,0.55)
        for h in (0.5,):
            hh=lp(rng.standard_normal(int(.05*SR)),9500);hh=hh-lp(hh,4000)
            add(drums,t+B*h,hh*np.exp(-np.arange(len(hh))/(SR*.012)),0.12)
# wipes: bright riser + chime + soft thump
def riser(dur):
    n=int(dur*SR);x=np.arange(n)/SR;nz=rng.standard_normal(n);y=lp(nz,7000)-lp(nz,2500)
    return y*(x/dur)**2
for c in main:
    add(fx,c-0.9,riser(0.9),0.16)
    root=ch(c)[1]
    add(bell,c,pluck(mid(root[0]+24),1.6,0.7)+pluck(mid(root[2]+12),1.6,0.7)*0.6,0.12)
    n=int(0.5*SR);x=np.arange(n)/SR
    add(drums,c,np.sin(2*np.pi*(45*x+25*0.08*(1-np.exp(-x/0.08))))*np.exp(-x/0.2),0.6)
for c in dips:
    add(bell,c,pluck(mid(ch(c)[1][2]+24),1.0,0.4),0.10)
last=-9
for t in ticks:
    if t-last<0.45 or t<0.3 or t>24.0:continue
    last=t;add(bell,t,pluck(mid(ch(t)[1][1]+24),0.9,0.3),0.05)
# resolved C major ending
for m in (72,76,79,84):add(bell,21.667,pluck(mid(m),2.4,1.1),0.08)
dry=pad+arp+bass+drums+fx+bell
ir_n=int(1.8*SR);ir=rng.standard_normal(ir_n)*np.exp(-np.arange(ir_n)/(SR*0.5));ir=lp(ir,5000);ir/=np.abs(ir).sum()**0.5
src=pad+arp*0.7+bell+fx
wet=np.fft.irfft(np.fft.rfft(src,N+ir_n)*np.fft.rfft(ir,N+ir_n))[:N]
mix=dry+wet*0.8
mix*=np.minimum(1,(D-tt)/0.8)
mix=np.tanh(mix*1.0);mix*=0.80/np.abs(mix).max()
w=wave.open('music_push.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
w.writeframes((mix*32767).astype(np.int16).tobytes());w.close();print('peak',np.abs(mix).max())

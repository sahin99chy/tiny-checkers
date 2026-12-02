import json,os,urllib.request as u
R=(1,1,-1,-1);F=(-1,1,-1,1)
T=[-1]*128;J=[-1]*128
MA=(0,0,2,4,7,11,16,0)
PM=[0]*32;PK=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  a=r+R[d];b=f+F[d]
  if 0<=a<8 and 0<=b<8:T[q*4+d]=a*4+(b>>1)
  a=r+2*R[d];b=f+2*F[d]
  if 0<=a<8 and 0<=b<8:J[q*4+d]=a*4+(b>>1)
 m=MA[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f==0 or f==7:m-=1
 if r==0:m+=(0,8,4,8)[f>>1]
 PM[q]=m;PK[q]=3*(min(f,7-f)+min(r,7-r))-6
B=W=K=S=QC=0;ST=[]
M=100000;TT={}
N=0;BD=16000
def jp(st,q,kg,ds,oc,th,tk,ms):
 a=0
 for d in ds:
  l=J[q*4+d]
  if l<0 or (oc>>l)&1:continue
  m=T[q*4+d]
  if not (th>>m)&1:continue
  a=1;t=tk|(1<<m);o=oc&~(1<<m);h=th&~(1<<m)
  if not kg and (l>27 if S==0 else l<4):
   ms.append(st|l<<5|1<<10|t<<11)
  else:jp(st,l,kg,ds,o,h,t,ms)
 if not a and tk:
  ms.append(st|q<<5|tk<<11)
def gen():
 us=B if S==0 else W;th=W if S==0 else B;oc=B|W;ms=[];qs=[]
 p=us
 while p:
  l=p&-p;q=l.bit_length()-1;p^=l
  kg=(K>>q)&1
  ds=range(4) if kg else range(2) if S==0 else range(2,4)
  jp(q,q,kg,ds,oc&~(1<<q),th,0,ms)
  for d in ds:
   t=T[q*4+d]
   if t>=0 and not (oc>>t)&1:
    cr=0 if kg else (t>27 if S==0 else t<4)
    qs.append(q|t<<5|cr<<10)
 return ms if ms else qs
def mk(m):
 global B,W,K,S,QC
 ST.append((B,W,K,S,QC))
 f=m&31;t=(m>>5)&31;c=m>>11;cr=(m>>10)&1
 kg=(K>>f)&1
 if S==0:B^=(1<<f)|(1<<t);W&=~c
 else:W^=(1<<f)|(1<<t);B&=~c
 K&=~c
 if kg:K^=(1<<f)|(1<<t)
 elif cr:K|=1<<t
 QC=0 if c else QC+1
 S^=1
def un():
 global B,W,K,S,QC
 B,W,K,S,QC=ST.pop()
def ev():
 mt=ps=n=0
 m=B
 while m:
  q=(m&-m).bit_length()-1;m&=m-1;n+=1;k=(K>>q)&1
  mt+=100+30*k;ps+=PK[q] if k else PM[q]
 m=W
 while m:
  q=(m&-m).bit_length()-1;m&=m-1;n+=1;k=(K>>q)&1
  mt-=100+30*k;ps-=PK[31-q] if k else PM[31-q]
 return (mt+ps)*(1-2*S)
def val(m):
 c=m>>11
 if c:
  k=(c&K).bit_count()
  return 1000000+k*130+(c.bit_count()-k)*100
 return 400000 if (m>>10)&1 else 0
def srch(d,a,b,qc,pl):
 global N
 N+=1
 if N>BD:raise StopIteration
 if qc>=40:return 0
 ms=gen()
 if not ms:return -M+pl
 cap=ms[0]>>11
 if d<=0 and not cap:return ev()
 key=(B,W,K,S,qc)
 e=TT.get(key);tm=0
 if e:
  ed,fl,v,vm=e
  if ed>=d:
   if fl==0:return v
   if fl==1 and v>=b:return v
   if fl==2 and v<=a:return v
  tm=vm
 ms.sort(key=lambda m:(1<<28 if m==tm else val(m)),reverse=1)
 a0=a;best=-M-1;bm=ms[0]
 for m in ms:
  mk(m)
  v=-srch(d-1,-b,-a,0 if (m>>11) else qc+1,pl+1)
  un()
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=b:break
 TT[key]=(d,0 if best>a0 and best<b else 1 if best>=b else 2,best,bm)
 return best
def parse(pos):
 global B,W,K,S,QC
 B=W=K=0
 f,s,q=pos.split()
 for i,ch in enumerate(f):
  if ch!='.':
   if ch in 'bB':B|=1<<i
   else:W|=1<<i
   if ch.isupper():K|=1<<i
 S=s!='b';QC=int(q)
def root():
 global N
 N=0;del ST[:];best=None
 try:
  for d in range(1,64):
   ms=gen()
   ms.sort(key=lambda m:(0 if m==best else 1,-val(m)))
   al=-M-1;bv=-M-1;bm=ms[0]
   for m in ms:
    mk(m)
    v=-srch(d-1,-M-1,-al,0 if (m>>11) else QC+1,1)
    un()
    if v>bv:bv=v;bm=m
    if v>al:al=v
   best=bm
   if bv>=M-160:break
 except StopIteration:pass
 return best
def pick(legal):
 if len(legal)==1:return legal[0]
 best=root()
 if best is None:return legal[0]
 f=best&31;t=(best>>5)&31;c=best>>11
 for mv in legal:
  if sq(mv[:2])==f and sq(mv[-2:])==t and cm(mv)==c:return mv
 return legal[0]
def sq(n):return ((int(n[1])-1)*8+ord(n[0])-97)//2
def cm(mv):
 c=0
 for i in range(0,len(mv)-2,2):
  a=sq(mv[i:i+2]);b=sq(mv[i+2:i+4])
  ra=a>>2;rb=b>>2
  if abs(ra-rb)!=2:continue
  fa=(a&3)*2+(ra&1);fb=(b&3)*2+(rb&1)
  d=(1 if fb>fa else 0)+(0 if rb>ra else 2)
  c|=1<<T[a*4+d]
 return c
def post(p,b):
 try:
  with u.urlopen(os.environ["MAKEFUN_ENV_URL"]+p,json.dumps(b).encode()) as x:return json.load(x)
 except Exception as e:raise SystemExit(str(e))
if __name__=="__main__":
 while 1:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   parse(g["position"])
   g=post("/move",{"game":g["game"],"move":pick(g["legal_moves"])})

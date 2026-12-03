import json,os,urllib.request as u
R=(1,1,-1,-1);F=(-1,1,-1,1)
T=[-1]*128;J=[-1]*128
A=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  a=r+R[d];b=f+F[d]
  if 0<=a<8 and 0<=b<8:T[q*4+d]=a*4+(b>>1);A[q]|=1<<T[q*4+d]
  a=r+2*R[d];b=f+2*F[d]
  if 0<=a<8 and 0<=b<8:J[q*4+d]=a*4+(b>>1)
D='OedeNPRPRQXSQRRUVUVWZX[]^baaPPPOQicgOPRQQRVRSSSWUTWWYWZZ^cbbPPPOJPSMPVSMPVYTV\\YSSY]WTYWPNTWPNVQIJPSMPVTNPW[TU\\ZSRWYXVWYPNUWQNYQH'
L=[ord(c)-80 for c in D]
B=W=K=S=QC=0;ST=[]
M=100000;TT={};HS=[0]*1024;N=0;BD=14000
def jp(s,q,g,e,o,h,k,w):
 a=0
 for d in e:
  l=J[q*4+d];m=T[q*4+d]
  if l>=0 and not(o>>l)&1 and(h>>m)&1:
   a=1;t=k|(1<<m);p=o&~(1<<m);r=h&~(1<<m)
   if not g and l>>2==7-7*S:
    w.append(s|l<<5|1<<10|t<<11)
   else:jp(s,l,g,e,p,r,t,w)
 if k and not a:
  w.append(s|q<<5|k<<11)
def gen():
 u=B if S==0 else W;h=W if S==0 else B;o=B|W;w=[];v=[]
 p=u
 while p:
  l=p&-p;q=l.bit_length()-1;p^=l
  g=(K>>q)&1
  e=range(4) if g else range(2*S,2*S+2)
  if h&A[q]:jp(q,q,g,e,o&~(1<<q),h,0,w)
  for d in e:
   if (t:=T[q*4+d])>=0 and not(o>>t)&1:
    cr=not g and t>>2==7-7*S
    v.append(q|t<<5|cr<<10)
 return w if w else v
def mk(m):
 global B,W,K,S,QC
 ST.append((B,W,K,S,QC))
 f=m&31;t=(m>>5)&31;c=m>>11;cr=(m>>10)&1
 kg=(K>>f)&1
 if S==0:B^=(1<<f)|(1<<t);W&=~c
 else:W^=(1<<f)|(1<<t);B&=~c
 K=(K&~c)^((1<<f)|(1<<t) if kg else(1<<t if cr else 0))
 QC=(QC+1)*(c==0)
 S^=1
def un():
 global B,W,K,S,QC
 B,W,K,S,QC=ST.pop()
def ev():
 mg=eg=mt=n=0
 m=B
 while m:
  q=(m&-m).bit_length()-1;m&=m-1;n+=1;k=(K>>q)&1
  mt+=100+30*k;mg+=L[q+64*k];eg+=L[32+q+64*k]
 m=W
 while m:
  q=(m&-m).bit_length()-1;m&=m-1;n+=1;k=(K>>q)&1
  mt-=100+30*k;mg-=L[31-q+64*k];eg-=L[63-q+64*k]
 if not((B|W)&~K) and not mt:return 0
 return (mt*(120-n)//96+(mg*n+eg*(24-n))//24)*(1-2*S)
def val(m):
 c=m>>11
 return 1000000+c.bit_count()*100+(c&K).bit_count()*30 if c else((m>>10)&1)*400000 or min(HS[m&1023],300000)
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
 ms.sort(key=val,reverse=1)
 if tm:ms.remove(tm);ms.insert(0,tm)
 a0=a;best=-M-1;bm=ms[0]
 for m in ms:
  mk(m)
  v=-srch(d-1,-b,-a,(m>>11==0)*(qc+1),pl+1)
  un()
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=b:
   if not(m>>11):HS[m&1023]+=d*d
   break
 TT[key]=(d,(best>=b)+(best<=a0)*2,best,bm)
 return best
def parse(pos):
 global B,W,K,S,QC
 B=W=K=0
 f,s,q=pos.split()
 for i,ch in enumerate(f):
  if ch!='.':
   x=1<<i
   if ch in 'bB':B|=x
   else:W|=x
   if ch.isupper():K|=x
 S=s!='b';QC=int(q)
def root():
 global N
 N=0;del ST[:];HS[:]=[0]*1024;best=None
 try:
  for d in range(1,64):
   ms=gen()
   ms.sort(key=lambda m:(m!=best,-val(m)))
   al=-M-1;bv=-M-1;bm=ms[0]
   for m in ms:
    mk(m)
    v=-srch(d-1,-M-1,-al,(m>>11==0)*(QC+1),1)
    un()
    if v>bv:bv=v;bm=m
    if v>al:al=v
   best=bm
   if bv>=M-160:break
 except StopIteration:pass
 return best
def pick(legal):
 if len(legal)<2:return legal[0]
 best=root()
 if best is None:return legal[0]
 f=best&31;t=(best>>5)&31;c=best>>11
 for mv in legal:
  if sq(mv[:2])==f and sq(mv[-2:])==t and cm(mv)==c:return mv
 return legal[0]
def sq(n):return (int(n[1])*8+ord(n[0])-105)//2
def cm(mv):
 c=0
 for i in range(len(mv)-2)[::2]:
  a=sq(mv[i:i+2]);b=sq(mv[i+2:i+4]);x=a>>2;y=b>>2
  if abs(x-y)==2:
   u=(a&3)*2+(x&1);v=(b&3)*2+(y&1)
   c|=1<<T[a*4+(v>u)+(y<x)*2]
 return c
def post(p,b):
 try:
  with u.urlopen(os.environ["MAKEFUN_ENV_URL"]+p,json.dumps(b).encode()) as x:return json.load(x)
 except Exception as e:raise SystemExit(e)
if __name__=="__main__":
 while 1:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   parse(g["position"])
   g=post("/move",{"game":g["game"],"move":pick(g["legal_moves"])})

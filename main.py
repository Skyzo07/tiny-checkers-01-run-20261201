import json,os
from urllib.request import*
M=10000;V=200
S=[ord(c)-36 for c in"#(##()##)*##*+##,-$%-.%&./&'/#'##0#(01()12)*23*+45,-56-.67./7#/##8#089019:12:;23<=45=>56>?67?#7##@#8@A89AB9:BC:;##<=##=>##>?##?#"]
J=[S[S[i]*4+i%4]if S[i]>=0 else-1 for i in range(128)]
P=[ord(c)-49 for c in'09591110266358847;;8<??;@AAA1110']
G=[ord(c)-54 for c in'06936<936<?9<B?99?B<9?<639<63960']
C=(15<<28,15)
def A(x,p):return x+p if x>M-128 else x-p if x<-M+128 else x
def j(a,q,k,f,l,o,t,T,c,v,h):
 y=0
 for d in range(f,l+1):
  n=J[q*4+d]
  if n<0 or o>>n&1:continue
  x=S[q*4+d]
  if not t>>x&1:continue
  y=1;w=T|1<<x;h+=[n]
  if not k and c>>n&1:v+=[(a|n<<5|1024,w,tuple(h))]
  else:j(a,n,k,f,l,o&~(1<<x),t&~(1<<x),w,c,v,h)
  h.pop()
 if not y and T:v+=[(a|q<<5,T,tuple(h))]
def g(B,W,K,s):
 u=(B,W)[s];t=(W,B)[s];o=B|W;c=C[s];a=s*2;v=[];m=u
 while m:
  q=(m&-m).bit_length()-1;m&=m-1;k=K>>q&1;j(q,q,k,0,3,o&~(1<<q),t,0,c,v,[q]) if k else j(q,q,k,a,a+1,o&~(1<<q),t,0,c,v,[q])
 if v:return v
 m=u
 while m:
  q=(m&-m).bit_length()-1;m&=m-1;k=K>>q&1;f,l=(0,3) if k else(a,a+1)
  for d in range(f,l+1):
   n=S[q*4+d]
   if n>=0 and not o>>n&1:v+=[(q|n<<5|1024*(not k and c>>n&1),0,(q,n))]
 return v
def e(B,W,K,s):
 a=b=0
 for q in range(32):
  m=1<<q;k=K&m
  if B&m:a+=V if k else 100;b+=G[q]if k else P[q]
  elif W&m:a-=V if k else 100;b-=G[31-q] if k else P[31-q]
 n=B.bit_count()+W.bit_count()
 return(a+b+a*(24-n)//96)*(1-2*s)
class R:
 def __init__(s,B,W,K,i,q,p):
  s.B=B;s.W=W;s.K=K;s.s=i;s.q=q;s.p=p;s.N=0;s.L=0;s.A=0;s.T=T;s.k=[0]*130;s.h=H;s.U=[]
 def m(s,v,w):
  f=v&31;t=v>>5&31;u=s.s;s.U+=[(s.B,s.W,s.K,s.q)];k=s.K>>f&1
  if u==0:s.B=s.B^1<<f|1<<t;s.W&=~w
  else:s.W=s.W^1<<f|1<<t;s.B&=~w
  K=s.K&~w
  if k:K^=1<<f|1<<t
  elif v>>10&1:K|=1<<t
  s.K=K;s.q=0 if w else s.q+1;s.s=1-u;s.p+=1
 def u(s):s.B,s.W,s.K,s.q=s.U.pop();s.s=1-s.s;s.p-=1
 def o(s,v,p,t,c):
  a=s.k[p]
  v.sort(key=lambda z:6 if z[0]==t and z[1]==c else 5+z[1].bit_count()*40 if z[1] else 4 if z[0]>>10&1 else 3 if z[0]==a else s.h[z[0]&1023],reverse=True)
 def n(s,d,a,b,p):
  s.N+=1
  if s.L and s.N>=s.L:s.A=1;return 0
  if s.q>=40 or s.p>=400:return 0
  if p>=128:return e(s.B,s.W,s.K,s.s)
  v=g(s.B,s.W,s.K,s.s)
  if not v:return-M+p
  if d<=0 and not v[0][1]:return e(s.B,s.W,s.K,s.s)
  if d<0:d=0
  k=(s.B,s.W,s.K,s.s,s.q);t=-1;c=0;z=s.T.get(k)
  if z:
   y,D,F,t,c=z
   if D>=d:
    x=A(y,-p)
    if F==1 or F==2 and x>=b or F==3 and x<=a:return x
  s.o(v,p,t,c);a0=a;B=-M-1;W,Q,_=v[0]
  for w,q,_ in v:
   s.m(w,q);x=-s.n(d-1,-b,-a,p+1);s.u()
   if s.A:return 0
   if x>B:B=x;W=w;Q=q
   if x>a:a=x
   if a>=b:
    if not q and not w>>10&1:s.h[w&1023]+=d*d;s.k[p]=w
    break
  y=A(B,p)
  s.T[k]=(y,d,1+(B>=b)+2*(B<=a0),W,Q)
  return B
 def r(s,Bd):
  v=g(s.B,s.W,s.K,s.s)
  if len(v)==1:return v[0],0,0
  o=[(w,q,h,0)for w,q,h in v];b=v[0];S=0;d=0
  for x in range(1,13):
   s.L=0 if x==1 or Bd==0 else Bd;s.A=0;a=-M-1;z=[]
   for w,q,h,_ in o:
    s.m(w,q);y=-s.n(x-1,-M-1,-a,1);s.u()
    if s.A:break
    z+=[(w,q,h,y)]
    if y>a:a=y
   if s.A:break
   z.sort(key=lambda t:-t[3]);o=z;b=z[0][:3];S=z[0][3];d=x
   if S>=M-128:break
  return b,S,d
def ps(p):
 t=p.split();B=W=K=0
 for i,ch in enumerate(t[0]):
  v='bBwW'.find(ch)
  if v>=0:
   if v<2:B|=1<<i
   else:W|=1<<i
   if v%2:K|=1<<i
 return B,W,K,t[1]=='w',int(t[2])
Y=[chr(97+(q%4)*2+(q//4)%2)+str(q//4+1)for q in range(32)]
T={};H=[0]*1024
def ch(p,pl=0,Bd=None):
 B,W,K,s,q=ps(p);n=B.bit_count()+W.bit_count()
 if Bd is None:Bd=4000<<((n<20)+(n<12))
 s2=R(B,W,K,s,q,pl);(v,w,h),S,d=s2.r(Bd)
 return v,w,h,S,d,s2.N
if __name__=='__main__':
 E=os.environ['MAKEFUN_ENV_URL']
 def Q(p,b):
  try:
   with urlopen(Request(E+p,data=json.dumps(b).encode()))as r:return json.load(r)
  except:return{'status':'error'}
 while 1:
  d=Q('/game',{})
  if d.get('status')=='done':break
  while d.get('status')=='your_move':
   v,w,h,Z,D,n=ch(d['position'],d['plies'])
   t=''.join(Y[x]for x in h);L=d['legal_moves']
   if t not in L:t=L[0]
   d=Q('/move',{'game':d['game'],'move':t})
   if d.get('status')=='error':d=Q('/game',{});break

import json,os,sys,random,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
def W(r,f):return r*4+(f>>1) if 0<=r<8 and 0<=f<8 else -1
S=[W(q//4+1-d//2*2,(q&3)*2+(q//4&1)+2*(d%2)-1) for q in range(32) for d in range(4)]
J=[W(q//4+2-d//2*4,(q&3)*2+(q//4&1)+4*(d%2)-2) for q in range(32) for d in range(4)]
P=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
Q=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6)
random.seed(1);Z=[random.getrandbits(64) for _ in range(129)]
M=100000;T={};N=[0];L=[0]
A=Exception
def e(b,w,k,s):
 m=p=n=0
 while b:
  l=b&-b;q=l.bit_length()-1;b^=l;n+=1;v=k>>q&1;m+=150 if v else 100;p+=Q[q] if v else P[q]
 while w:
  l=w&-w;q=l.bit_length()-1;w^=l;n+=1;v=k>>q&1;m-=150 if v else 100;p-=Q[31-q] if v else P[31-q]
 v=m+p+m*(24-n)//96;return v if s==0 else -v
def j(t,q,g,a,b,o,f,n,O,C):
 h=0
 for i in range(a,b+1):
  l=J[q*4+i];v=S[q*4+i]
  if l<0 or o>>l&1 or not f>>v&1:continue
  h=1;w=n|1<<v
  if not g and C>>l&1:O.append(t|l<<5|1024|w<<11)
  else:j(t,l,g,a,b,o^1<<v,f^1<<v,w,O,C)
 if not h and n:O.append(t|q<<5|n<<11)
def g(b,w,k,s):
 u=b if s==0 else w;f=w if s==0 else b;o=b|w;C=15<<28 if s==0 else 15;O=[]
 v=u
 while v:
  l=v&-v;q=l.bit_length()-1;v^=l;c=k>>q&1;a=0 if c or s==0 else 2;B=3 if c or s else 1;j(q,q,c,a,B,o^1<<q,f,0,O,C)
 if O:return O
 v=u
 while v:
  l=v&-v;q=l.bit_length()-1;v^=l;c=k>>q&1;a=0 if c or s==0 else 2;B=3 if c or s else 1
  for i in range(a,B+1):
   t=S[q*4+i]
   if t>=0 and not o>>t&1:O.append(q|t<<5|(1024 if not c and C>>t&1 else 0))
 return O
def y(B,W,K,s,m,h,q):
 f=m&31;t=m>>5&31;n=m>>11;a=K>>f&1;c=a or m>>10&1;h^=Z[(s*2+a)*32+f]^Z[(s*2+c)*32+t]^Z[128];v=n
 while v:l=v&-v;w=l.bit_length()-1;v^=l;h^=Z[((1-s)*2+(K>>w&1))*32+w]
 if s==0:B=(B^1<<f)|1<<t;W&=~n
 else:W=(W^1<<f)|1<<t;B&=~n
 K&=~n
 if c:K|=1<<t
 if a:K^=1<<f
 return B,W,K,h,0 if n else q+1
def F(B,W,K,s,q,h,D,a,b,p):
 N[0]+=1
 if N[0]>L[0]:raise A
 if q>=40:return 0
 m=g(B,W,K,s)
 if not m:return -M+p
 c=m[0]>>11!=0
 if p>=128 or D<=0 and not c:return e(B,W,K,s)
 k=h^q;t=T.get(k);v=-1
 if t:
  v=t[3]
  if t[0]>=D:
   x=t[2];x+=-p if x>M-200 else p if x<-M+200 else 0
   if t[1]==1 or t[1]==2 and x>=b or t[1]==3 and x<=a:return x
 o=[]
 for n in m:
  t=n>>11;u=(1<<30) if n==v else (1<<29)+(t.bit_count()*2+(t&K).bit_count())*50+(n>>10&1)*1024 if t else (1<<28) if n>>10&1 else 0;o.append((-u,n))
 o.sort();a0=a;B2=-M-1;w=m[0];f=1
 for _,n in o:
  R2,W2,K2,h2,q2=y(B,W,K,s,n,h,q)
  x=-F(R2,W2,K2,s^1,q2,h2,D-1,-b if f else -a-1,-a,p+1)
  if not f and a<x<b:x=-F(R2,W2,K2,s^1,q2,h2,D-1,-b,-a,p+1)
  f=0
  if x>B2:B2=x;w=n
  if x>a:a=x
  if a>=b:break
 x=B2+(p if B2>M-200 else -p if B2<-M+200 else 0);T[k]=(D,1+(B2>=b)+2*(B2<=a0),x,w);return B2
def R(B,W,K,s,q,h):
 m=g(B,W,K,s)
 if len(m)==1:return m[0]
 L[0]=9000+(24-(B|W).bit_count())*700
 if len(T)>500000:T.clear()
 O=m;X=m[0];N[0]=0
 for d in range(1,65):
  a=-M-1;C=[]
  try:
   for n in O:
    R2,W2,K2,h2,q2=y(B,W,K,s,n,h,q);x=-F(R2,W2,K2,s^1,q2,h2,d-1,-M-1,-a,1)
    if x>a:a=x;C.append((x,n))
    else:C.append((x-1,n))
  except A:break
  C.sort(reverse=1);O=[n for _,n in C];X=O[0]
  if C[0][0]>=M-200:break
 return X
def V(p):
 t,s,q=p.split();s=0 if s=='b' else 1;q=int(q);B=W=K=0;v=Z[128] if s else 0
 for i,c in enumerate(t):
  if c=='.':continue
  x=1<<i;u=c.isupper();w=2*(c in 'wW');v^=Z[(w+u)*32+i]
  if w:W|=x
  else:B|=x
  if u:K|=x
 return B,W,K,s,q,v
def t(m,L):
 f=m&31;E2=m>>5&31;k=m>>11
 for s in L:
  Q=[(ord(b)-49)*4+((ord(a)-97)>>1) for a,b in zip(s[0::2],s[1::2])]
  if Q[0]!=f or Q[-1]!=E2:continue
  V2=0
  for a,b in zip(Q,Q[1:]):
   if abs((b>>2)-(a>>2))==2:V2|=1<<((a+b)//2+(((a&3)+(b&3))&1&((a>>2)&1)))
  if V2==k:return s
 return L[0]
def p(a,b):
 Q=u.Request(E+a,json.dumps(b).encode())
 try:
  with u.urlopen(Q) as z:return json.load(z)
 except:sys.exit(1)
while 1:
 z=p("/game",{})
 if z["status"][0]=="d":break
 while z["status"][0]=="y":
  B,W,K,s,q,H=V(z["position"]);m=R(B,W,K,s,q,H);z=p("/move",{"game":z["game"],"move":t(m,z["legal_moves"])})

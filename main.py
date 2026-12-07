import json,os,urllib.request as R
U=os.environ["MAKEFUN_ENV_URL"]
S=[];J=[]
for s in range(32):
 r,f=s>>2,((s&3)<<1)|(s>>2&1);t=[];j=[]
 for d,g in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,c=r+d,f+g;e,h=r+2*d,f+2*g
  t.append(a*4+(c>>1)if 0<=a<8 and 0<=c<8 else -1);j.append(e*4+(h>>1)if 0<=e<8 and 0<=h<8 else -1)
 S.append(t);J.append(j)
D={"b":(0,1),"w":(2,3),"B":(0,1,2,3),"W":(0,1,2,3)}
def G(b,sd):
 C=[];Q=[]
 for s in range(32):
  p=b[s]
  if p=="."or p.lower()!=sd:continue
  def F(bd,q,pa,jm):
   p=bd[q];ok=0
   for d in D[p]:
    m=S[q][d];l=J[q][d]
    if l>=0:
     x=bd[m]
     if x!="."and x.lower()!=p.lower()and bd[l]==".":
      n=bd[:];n[l]=p;n[q]=".";n[m]=".";ok=1
      if(p=="b"and l>=28)or(p=="w"and l<4):C.append((pa+(l,),jm+(m,)))
      else:F(n,l,pa+(l,),jm+(m,))
   if not ok and len(pa)>1:C.append((pa,jm))
  F(b,s,(s,),())
  for d in D[p]:
   t=S[s][d]
   if t>=0 and b[t]==".":Q.append(((s,t),()))
 return(C,1)if C else(Q,0)
def A(b,pa,jm):
 n=b[:];p=n[pa[0]];n[pa[0]]="."
 for m in jm:n[m]="."
 n[pa[-1]]=p.upper()if(p=="b"and pa[-1]>=28)or(p=="w"and pa[-1]<4)else p
 return n
M=[8,12,12,8,4,0,0,0,2,6,2,6,6,10,14,10,10,16,20,16,18,24,28,24,30,36,40,36,0,50,50,0]
K=[0,0,0,0,0,4,4,0,4,8,8,4,8,10,10,8,8,10,10,8,4,8,8,4,0,4,4,0,0,0,0,0]
V={".":0,"b":100,"B":290,"w":100,"W":290}
def E(b,sd):
 s=0
 for i,p in enumerate(b):
  if p=="b":s+=100+M[i]
  elif p=="B":s+=290+K[i]
  elif p=="w":s-=100+M[31-i]
  elif p=="W":s-=290+K[31-i]
 return s if sd=="b"else-s
N=[0];L=[12000];T={}
class X(Exception):pass
def O(s):return"w"if s=="b"else"b"
def Q(b,sd,nc,a,be):
 N[0]+=1
 if N[0]>L[0]:raise X()
 if nc>=40:return 0
 mv,cp=G(b,sd)
 if not mv:return-100000
 if not cp:return E(b,sd)
 z=-10**9;mv.sort(key=lambda mj:-sum(V[b[m]]for m in mj[1]))
 for pa,jm in mv:
  v=-Q(A(b,pa,jm),O(sd),0,-be,-a)
  if v>z:z=v
  if z>a:a=z
  if a>=be:break
 return z
def H(b,sd,dp,nc,a,be,pl):
 N[0]+=1
 if N[0]>L[0]:raise X()
 if nc>=40:return 0
 mv,cp=G(b,sd)
 if not mv:return-100000+pl
 if dp<=0:return Q(b,sd,nc,a,be)if cp else E(b,sd)
 k=(tuple(b),sd,dp);h=T.get(k)
 if h is not None:return h[0]
 if cp:mv.sort(key=lambda mj:-sum(V[b[m]]for m in mj[1]))
 else:mv.sort(key=lambda mj:-(M[mj[0][-1]]if b[mj[0][0]]=="b"else M[31-mj[0][-1]]if b[mj[0][0]]=="w"else K[mj[0][-1]]))
 z=-10**9;bm=None
 for mj in mv:
  v=-H(A(b,mj[0],mj[1]),O(sd),dp-1,0 if cp else nc+1,-be,-a,pl+1)
  if v>z:z=v;bm=mj
  if z>a:a=z
  if a>=be:break
 T[k]=(z,bm);return z
def C(pos,legal):
 f=pos.split();b=list(f[0]);sd=f[1];nc=int(f[2]);mv,cp=G(b,sd)
 nm=lambda s:"abcdefgh"[((s&3)<<1)|(s>>2&1)]+str((s>>2)+1)
 tx=lambda mj:"".join(nm(s)for s in mj[0])
 if len(mv)==1:return tx(mv[0])if tx(mv[0])in legal else legal[0]
 T.clear();N[0]=0
 if cp:mv.sort(key=lambda mj:-sum(V[b[m]]for m in mj[1]))
 np=sum(1 for c in b if c!=".")
 L[0]=20000 if np<=10 else 12000
 mx=11 if np<=8 else 9 if np<=14 else 8;bst=mv[0]
 for dp in(3,5,7,9,11):
  if dp>mx:break
  cur=None;cv=-10**18
  try:
   for mj in mv:
    v=-H(A(b,mj[0],mj[1]),O(sd),dp-1,0 if cp else nc+1,-10**9,10**9,1)
    if v>cv:cv=v;cur=mj
  except X:break
  if cur is not None:bst=cur
  if N[0]>L[0]:break
 m=tx(bst);return m if m in legal else legal[0]
def P(p,body):
 r=R.Request(U+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 with R.urlopen(r)as x:return json.load(x)
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":g=P("/move",{"game":g["game"],"move":C(g["position"],g["legal_moves"])})

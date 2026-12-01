import json,os,urllib.request as u
U=os.getenv("MAKEFUN_ENV_URL")
M=100000;L=25000
ST=[];JP=[];MT=[];KT=[];AD=[0,0,2,4,7,11,16,0]
for q in range(32):
 r=q//4;f=(q%4)*2+r%2;s=[];j=[];m=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a=r+dr;b=f+df;c=r+2*dr;d=f+2*df
  s.append(a*4+b//2 if 0<=a<8 and 0<=b<8 else -1)
  j.append(c*4+d//2 if 0<=c<8 and 0<=d<8 else -1)
 ST.append(s);JP.append(j)
 a=AD[r]+3*(2<=r<=5 and 2<=f<=5)-(f==0 or f==7)
 if r==0:a+=8*(f in(2,6))+4*(f==4)
 MT.append(a);KT.append(3*(min(f,7-f)+min(r,7-r))-6)
CC=(15<<28,15)
def W(e,sd):return range(0 if e else 2*sd,4 if e else 2+2*sd)
def J(s,c,g,sd,o,t,k,ms):
 z=0
 for d in W(g,sd):
  l=JP[c][d]
  if l<0 or o>>l&1:continue
  i=ST[c][d]
  if not t>>i&1:continue
  z=1;y=k|1<<i
  if not g and (CC[sd]>>l&1):ms.append((s,l,y,1))
  else:J(s,l,g,sd,o&~(1<<i),t&~(1<<i),y,ms)
 if k and not z:ms.append((s,c,k,0))
def G(b,w,k,sd):
 u=b if sd==0 else w;t=w if sd==0 else b;o=b|w;ms=[];p=u
 while p:
  l=p&-p;p^=l;s=l.bit_length()-1
  J(s,s,k>>s&1,sd,o&~l,t,0,ms)
 return ms
def g(b,w,k,sd):
 ms=G(b,w,k,sd)
 if ms:return ms
 u=b if sd==0 else w;o=b|w;p=u
 while p:
  l=p&-p;p^=l;s=l.bit_length()-1;e=k>>s&1
  for d in W(e,sd):
   t=ST[s][d]
   if t>=0 and not o>>t&1:ms.append((s,t,0,1 if not e and (CC[sd]>>t&1) else 0))
 return ms
def Y(b,w,k,sd,m):
 f,t,cp,cr=m
 if sd==0:b=b&~(1<<f)|1<<t;w&=~cp
 else:w=w&~(1<<f)|1<<t;b&=~cp
 x=k>>f&1 or cr;k&=~(1<<f)&~cp;k|=x<<t
 return b,w,k
def E(b,w,k,sd):
 s=0;mt=0;pc=b.bit_count()+w.bit_count();kv=130+(20-pc)*6 if pc<20 else 130
 for x,sg in((b,1),(w,-1)):
  while x:
   l=x&-x;x^=l;q=l.bit_length()-1;r=q if sg>0 else 31-q
   if k>>q&1:s+=sg*(kv+KT[r]);mt+=sg*kv
   else:s+=sg*(100+MT[r]);mt+=sg*100
 s+=mt*(24-pc)//96
 return s if sd==0 else -s
N=0;TT={};KI=[[0,0] for _ in range(128)]
class AB(Exception):pass
def O(m,k,pl):
 f,t,cp,cr=m;v=0
 if cp:
  x=cp;vv=0
  while x:
   l=x&-x;x^=l;q=l.bit_length()-1;vv+=100+30*(k>>q&1)
  v+=vv*10
 if cr:v+=500
 v+=9000 if m==KI[pl][0] else 8000 if m==KI[pl][1] else 0
 return v
def Q(b,w,k,sd,a,be,pl,nc):
 global N;N+=1
 if N>L:raise AB
 if nc>=40:return 0
 s=E(b,w,k,sd)
 if s>=be:return be
 if s>a:a=s
 ms=g(b,w,k,sd)
 if not ms:return -M+pl
 cp=ms if ms[0][2] else []
 if not cp:return a
 cp.sort(key=lambda m:-O(m,k,pl))
 for m in cp:
  v=-Q(*Y(b,w,k,sd,m),1-sd,-be,-a,pl+1,0)
  if v>=be:return be
  if v>a:a=v
 return a
def S(b,w,k,sd,d,a,be,pl,nc):
 global N;N+=1
 if N>L:raise AB
 if nc>=40:return 0
 if d<=0:return Q(b,w,k,sd,a,be,pl,nc)
 ky=b|w<<32|k<<64|sd<<96;e=TT.get(ky);bm=0
 if e and e[0]>=d:
  if e[2]==0 or e[2]==1 and e[1]>=be or e[2]==2 and e[1]<=a:return e[1]
  bm=e[3]
 ms=g(b,w,k,sd)
 if not ms:return -M+pl
 ao=a;bs=-M-1
 ms.sort(key=lambda m:(-9*M if m==bm else -O(m,k,pl)))
 for m in ms:
  v=-S(*Y(b,w,k,sd,m),1-sd,d-1,-be,-a,pl+1,0 if m[2] else nc+1)
  if v>bs:bs=v;bm=m
  if v>=be:
   if not m[2]:KI[pl][1]=KI[pl][0];KI[pl][0]=m
   TT[ky]=(d,bs,1,bm);return bs
  if v>a:a=v
 TT[ky]=(d,bs,0 if bs>ao else 2,bm);return bs
def B(b,w,k,sd,mv,nc):
 global N;N=0;bm=mv[0][0]
 for d in range(20):
  try:
   sc={}
   for s,m in mv:
    v=-S(*Y(b,w,k,sd,m),1-sd,d,-M,2*M,1,0 if m[2] else nc+1);sc[m]=v
   mv.sort(key=lambda x:-sc[x[1]]);bm=mv[0][0]
  except AB:break
 return bm
def P(p,bo):
 q=u.Request(U+p,data=json.dumps(bo).encode())
 try:
  with u.urlopen(q) as r:return json.load(r)
 except:raise
def R(p):
 f=p.split();b=w=k=0
 for i,ch in enumerate(f[0]):
  c=ch.lower()
  if c=='b':b|=1<<i
  elif c=='w':w|=1<<i
  if ch.isupper():k|=1<<i
 return b,w,k,f[1]=='w',int(f[2])
while 1:
 a=P("/game",{})
 if a["status"]=="done":break
 while a["status"]=="your_move":
  b,w,k,sd,nc=R(a["position"]);lg=a["legal_moves"]
  if len(lg)==1:mv=lg[0]
  else:
   mv2=[]
   for s in lg:
    pp=[(int(b)-1)*4+(ord(a)-97)//2 for a,b in zip(s[::2],s[1::2])]
    cp=sum(1<<((a+b)//2+(a//4&1)) for a,b in zip(pp,pp[1:]) if abs(a-b)>6)
    cr=not k>>pp[0]&1 and CC[sd]>>pp[-1]&1
    mv2.append((s,(pp[0],pp[-1],cp,cr)))
   mv=B(b,w,k,sd,mv2,nc)
  a=P("/move",{"game":a["game"],"move":mv})

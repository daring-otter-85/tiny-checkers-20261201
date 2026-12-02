import json,os
from urllib.request import*
U=os.environ["MAKEFUN_ENV_URL"]
FA=0x0101010101010101;FH=FA<<7
DK=0xAA55AA55AA55AA55
A=[4,3,8,15,25,40,60,100]
C=[0,2,5,8,8,5,2,0]
R=range(8)
def T(V):return [V[r]+C[f] for r in R for f in R]
PM=T(A);PW=T(A[::-1])
N=0;LIM=20000;TT={}
class X(Exception):pass
def bits(b):
 while b:
  l=b&-b;yield l.bit_length()-1;b^=l
def S(B,T,v):return sum(v+T[s] for s in bits(B))
def ev(b):
 return S(b[0],PM,100)+200*b[1].bit_count()-S(b[2],PW,100)-200*b[3].bit_count()
def parse(p):
 t=p.split();B=[0,0,0,0]
 for i,ch in enumerate(t[0]):
  if ch!='.':
   r=i//4;f=(i%4)*2+r%2;B["bBwW".index(ch)]|=1<<(r*8+f)
 return tuple(B),1 if t[1]=='b' else -1,int(t[2])
def appl(b,s,frm,to,caps,crown,king):
 B=list(b);o=0 if s>0 else 2;e=2-o
 if king:B[o+1]=(B[o+1]&~(1<<frm))|(1<<to)
 elif crown:B[o+1]|=1<<to;B[o]&=~(1<<frm)
 else:B[o]=(B[o]&~(1<<frm))|(1<<to)
 B[e]&=~caps;B[e+1]&=~caps
 return tuple(B)
def ap(b,s,m):return appl(b,s,m[0],m[1][-1],m[2],m[3],m[4])
def sh(P,d,E):
 mk=FA if d in (7,-9) else FH
 return ((P&~mk)<<d)&E if d>0 else ((P&~mk)>>-d)&E
def jmp(b,s,frm,cur,caps,path,king,out):
 E=b[2]|b[3] if s>0 else b[0]|b[1]
 last=7 if s>0 else 0
 if not king and cur//8==last:
  out.append((frm,path,caps,1,0));return
 ds=[7,9,-7,-9] if king else ([7,9] if s>0 else [-7,-9])
 r,f=cur//8,cur%8;fd=0
 for d in ds:
  dr=1 if d>0 else -1;df=-1 if d in (7,-9) else 1
  lr,lf=r+2*dr,f+2*df
  if not(0<=lr<8 and 0<=lf<8):continue
  md=(r+dr)*8+f+df;ld=lr*8+lf
  if (E>>md)&1 and not((b[0]|b[1]|b[2]|b[3])>>ld)&1:
   fd=1;jmp(appl(b,s,cur,ld,1<<md,0,king),s,frm,ld,caps|(1<<md),path+(ld,),king,out)
 if not fd:out.append((frm,path,caps,0,king))
def gen(b,s,c=0):
 o=0 if s>0 else 2;e=2-o
 M,K,E=b[o],b[o+1],b[e]|b[e+1]
 EM=~(b[0]|b[1]|b[2]|b[3])&DK
 last=7 if s>0 else 0
 GS=((M,[7,9] if s>0 else [-7,-9],0),(K,[7,9,-7,-9],1))
 cap=[]
 for P,ds,king in GS:
  for d in ds:
   for l in bits(sh(sh(P,d,E),d,EM)):
    f=l-2*d;m=1<<(l-d);jmp(appl(b,s,f,l,m,0,king),s,f,l,m,(f,l),king,cap)
 if cap or c:return cap
 out=[]
 for P,ds,king in GS:
  for d in ds:
   for t in bits(sh(P,d,EM)):
    f=t-d;cr=1 if not king and t//8==last else 0
    out.append((f,(f,t),0,cr,king))
 return out
def q(b,s,a,bb,qd,nc):
 global N;N+=1
 if N>LIM:raise X
 st=ev(b) if s>0 else -ev(b)
 if nc>24:st=st*(40-nc)//16
 if qd>12:return st
 if st>=bb:return bb
 if st>a:a=st
 ms=gen(b,s,1)
 for m in ms:
  v=-q(ap(b,s,m),-s,-bb,-a,qd+1,0)
  if v>a:a=v
  if a>=bb:return bb
 return a
def ab(b,s,d,a,bb,ply,nc):
 global N;N+=1
 if N>LIM:raise X
 if d<=0:return q(b,s,a,bb,0,nc)
 key=b+(s,)
 e=TT.get(key)
 if e and e[0]>=d and(e[2]==0 or(e[2]==1 and e[1]>=bb)or(e[2]==2 and e[1]<=a)):return e[1]
 ms=gen(b,s)
 if not ms:return -99999+ply
 if e and e[3] and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 else:ms.sort(key=lambda m:(-m[2].bit_count(),-m[3]))
 best=-10**9;bmv=None;fl=0
 for m in ms:
  v=-ab(ap(b,s,m),-s,d-1,-bb,-a,ply+1,0 if m[2] else nc+1)
  if v>best:best=v;bmv=m
  if v>a:a=v
  if a>=bb:fl=1;break
 TT[key]=(d,best,fl,bmv)
 return best
def nm(sq):return chr(97+sq%8)+str(sq//8+1)
def ns(m):return "".join(nm(x) for x in m[1])
def choose(b,s,nc,legal):
 global N,LIM
 ms=gen(b,s);ls=set(legal)
 ms=[m for m in ms if ns(m) in ls]
 if not ms:return legal[0]
 if len(ms)==1:return ns(ms[0])
 pc=sum(x.bit_count() for x in b)
 LIM=18000 if pc>18 else 30000 if pc>11 else 50000
 best=ms[0]
 for d in range(1,10):
  N=0
  try:
   bv=-10**9;bb=None;a=-10**9
   for m in ms:
    v=-ab(ap(b,s,m),-s,d-1,-10**9,-a,1,0 if m[2] else nc+1)
    if v>bv:bv=v;bb=m
    if v>a:a=v
   best=bb;ms.remove(bb);ms.insert(0,bb)
  except X:break
 return ns(best)
def post(path,body):
 req=Request(U+path,data=json.dumps(body).encode())
 try:
  with urlopen(req) as r:return json.load(r)
 except Exception as e:raise SystemExit(e)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 TT.clear()
 while g["status"]=="your_move":
  try:mv=choose(*parse(g["position"]),g["legal_moves"])
  except Exception:mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})

import json,os,sys,http.client as H
u=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1);o,p=u.split("/")[2].split(":");p=int(p)
C=H.HTTPConnection(o,p,timeout=30)
def post(q,b):
 global C
 for _ in range(3):
  try:
   C.request("POST",q,json.dumps(b),{"content-type":"application/json"});r=C.getresponse();d=r.read()
   if r.status<400:return json.loads(d)
  except Exception:pass
  C=H.HTTPConnection(o,p,timeout=30)
 raise SystemExit
D=((-1,-1),(-1,1),(1,-1),(1,1));ST=[];JP=[];NM=[]
for s in range(32):
 r=s//4;f=(s%4)*2+(r&1);a=[];c=[]
 for dr,df in D:
  r1=r+dr;f1=f+df;a.append(r1*4+f1//2 if 0<=r1<8 and 0<=f1<8 else -1)
  r2=r+2*dr;f2=f+2*df;c.append(r2*4+f2//2 if 0<=r2<8 and 0<=f2<8 else -1)
 ST.append(tuple(a));JP.append(tuple(c));NM.append("abcdefgh"[f]+str(r+1))
PM=tuple((i//4)*7+(4 if i<4 else 0)+(2 if (i%4)*2+(i//4&1) in(3,4) else 0) for i in range(32))
PK=tuple(9-int(abs(i//4-3.5)+abs((i%4)*2+(i//4&1)-3.5)) for i in range(32))
MR=tuple((7-i//4)*4+i%4 for i in range(32))
TT={};N=[0];LIM=12000;KL=[[0]*2 for _ in range(96)]
class AB(Exception):pass
def ds(p,s):return range(4) if abs(p)==2 else(2,3)if s>0 else(0,1)
def ev(b):
 t=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;t+=(100+PM[i])if p==1 else(175+PK[i])if p==2 else-(100+PM[MR[i]])if p==-1 else-(175+PK[MR[i]])
 return t*(48-n)//24
def jf(b,s,i,p,pa,ca,out):
 f=0
 for d in ds(p,s):
  m=ST[i][d];t=JP[i][d]
  if m>=0 and t>=0 and b[m]*s<0 and b[t]==0:
   q=b[m];b[m]=0;b[i]=0;cr=abs(p)==1 and(t>=28 if s>0 else t<4);b[t]=2*s if cr else p
   if cr:out.append((tuple(pa+[t]),tuple(ca+[m])))
   else:jf(b,s,t,b[t],pa+[t],ca+[m],out)
   b[t]=0;b[m]=q;b[i]=p;f=1
 if not f and ca:out.append((tuple(pa),tuple(ca)))
def gen(b,s):
 o=[];q=[]
 for i,p in enumerate(b):
  if p*s>0:
   jf(b,s,i,p,[i],[],o)
   for d in ds(p,s):
    t=ST[i][d]
    if t>=0 and b[t]==0:q.append(((i,t),()))
 return o or q
def ap(b,m):
 p=b[m[0][0]];b[m[0][0]]=0;vs=[]
 for c in m[1]:vs.append(b[c]);b[c]=0
 t=m[0][-1];b[t]=2*(1 if p>0 else -1) if abs(p)==1 and(t>=28 if p>0 else t<4) else p
 return p,tuple(vs)
def un(b,m,r):
 p,vs=r;t=m[0][-1];b[t]=0
 for c,v in zip(m[1],vs):b[c]=v
 b[m[0][0]]=p
def neg(b,s,d,a,be,y):
 N[0]+=1
 if N[0]>LIM:raise AB
 ms=gen(b,s)
 if not ms:return -10000
 if d<=0 and not ms[0][1]:return ev(b)*s
 k=(tuple(b),s);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 if ms[0][1]:ms.sort(key=lambda m:-sum(abs(b[c]) for c in m[1]))
 else:
  for q in KL[y]:
   if q in ms:ms.remove(q);ms.insert(0,q)
 if e and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 v=-10001;bm=None;a0=a;f=1
 for m in ms:
  p=ap(b,m)
  if f:sc=-neg(b,-s,d-1,-be,-a,y+1);f=0
  else:
   sc=-neg(b,-s,d-1,-a-1,-a,y+1)
   if a<sc<be:sc=-neg(b,-s,d-1,-be,-a,y+1)
  un(b,m,p)
  if sc>v:v=sc;bm=m
  if v>a:a=v
  if a>=be:
   if not m[1]:KL[y][1]=KL[y][0];KL[y][0]=m
   break
 TT[k]=(d,v,0 if v>a0 and v<be else 1 if v>=be else 2,bm)
 return v
def choose(b,s,legal):
 if len(legal)==1:return legal[0]
 ms=gen(b,s);N[0]=0;best=ms[0];prev=None
 e=TT.get((tuple(b),s))
 if e and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 try:
  for d in range(1,40):
   v=-10001;bb=best;a=-10001;f=1
   for m in ms:
    p=ap(b,m)
    if f:sc=-neg(b,-s,d-1,-10001,-a,1);f=0
    else:
     sc=-neg(b,-s,d-1,-a-1,-a,1)
     if a<sc:sc=-neg(b,-s,d-1,-10001,-a,1)
    un(b,m,p)
    if sc>v:v=sc;bb=m
    if v>a:a=v
   best=bb;prev=best;ms.remove(best);ms.insert(0,best)
 except AB:pass
 if prev is None:return legal[0]
 r="".join(NM[i] for i in prev[0])
 return r if r in legal else legal[0]
def parse(p):
 b=[0]*32;t=p.split()
 for i,ch in enumerate(t[0]):b[i]={"b":1,"B":2,"w":-1,"W":-2}.get(ch,0)
 return b,1 if t[1]=="b" else -1
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  try:
   b,s=parse(g["position"]);mv=choose(b,s,g["legal_moves"])
  except Exception:mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
 print(g['game'],g.get('outcome'),g.get('reason'),file=sys.stderr)
print("done")

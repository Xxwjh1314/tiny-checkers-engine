import os,json,urllib.request as u
def q(f,r):return -1 if f<0 or f>7 or r<1 or r>8 or (f+r)%2==0 else (r-1)*4+(f-(r-1)%2)//2
N=[];F=[];R=[]
for r in range(8):
 for f in range(4):
  x=r%2;N+=[chr(97+2*f+x)+str(r+1)];F+=[2*f+x];R+=[r+1]
D=[[(q(F[i]+a,R[i]+b),q(F[i]+2*a,R[i]+2*b)) for a,b in((-1,1),(1,1),(-1,-1),(1,-1))] for i in range(32)]
A=[i//4*6 for i in range(32)]
K=[max(0,5-abs(F[i]-3)-abs(R[i]-4)) for i in range(32)]
M={'.':0,'b':1,'B':2,'w':3,'W':4}
def J(B,s,i,p,h,o):
 d=(0,1,2,3) if p%2==0 else((0,1) if s==0 else(2,3))
 for a in d:
  x,y=D[i][a]
  if x>=0 and y>=0 and not B[y] and B[x] and (B[x]-1)//2!=s:
   C=B[:];C[x]=0;C[i]=0;C[y]=p;n=len(o)
   if p%2 and ((s==0 and R[y]==8) or(s==1 and R[y]==1)):o+=[h+[y]]
   else:
    J(C,s,y,p,h+[y],o)
    if len(o)==n:o+=[h+[y]]
def C(B,s):
 o=[]
 for i,p in enumerate(B):
  if p and(p-1)//2==s:J(B,s,i,p,[i],o)
 return o
def G(B,s):
 o=C(B,s)
 if o:return o
 w=[]
 for i,p in enumerate(B):
  if p and(p-1)//2==s:
   for a in((0,1,2,3) if p%2==0 else((0,1) if s==0 else(2,3))):
    x=D[i][a][0]
    if x>=0 and not B[x]:w+=[(i,x)]
 return w
def am(B,s):
 for i,p in enumerate(B):
  if p and(p-1)//2==s:
   for a in((0,1,2,3) if p%2==0 else((0,1) if s==0 else(2,3))):
    if D[i][a][0]>=0 and not B[D[i][a][0]]:return 1
 return 0
def P(B,m,s):
 Z=B[:];p=Z[m[0]];Z[m[0]]=0
 for k in range(len(m)-1):
  a,b=m[k],m[k+1]
  if R[b]-R[a] in(2,-2):Z[q((F[a]+F[b])//2,(R[a]+R[b])//2)]=0
 l=m[-1]
 if p%2 and((s==0 and R[l]==8)or(s==1 and R[l]==1)):p+=1
 Z[l]=p;return Z
def E(B,s):
 v=0
 for i,p in enumerate(B):
  if p==1:v+=100+A[i]
  elif p==2:v+=170+K[i]*2
  elif p==3:v-=100+A[31-i]
  elif p==4:v-=170+K[31-i]*2
 return v if s==0 else -v
class T(Exception):pass
O=0;W=20000;H={};L={}
def S(B,s,d,a,b,y,q,p):
 global O
 O+=1
 if O>W:raise T
 if q>39:return 0
 e=H.get((bytes(B),s,q));t=None
 if e and e[0]>=d:
  _,v,f,t=e
  if f==0:return v
  if f==1 and v>=b:return v
  if f==2 and v<=a:return v
 m=G(B,s)
 if not m:return -100000+y
 if p>399:return 0
 if d<=0:return Q(B,s,a,b,y)
 z=abs(R[m[0][1]]-R[m[0][0]])==2
 if z:m.sort(key=len,reverse=True)
 else:
  k=L.get(y,());m.sort(key=lambda x:(x!=t,x not in k))
 a0=a;v=-1000000;g=m[0];f=2
 for x in m:
  w=-S(P(B,x,s),1-s,d-1,-b,-a,y+1,0 if z else q+1,p+1)
  if w>v:v=w;g=x
  if w>a:a=w
  if a>=b:
   f=1
   if not z:L[y]=(x,)+L.get(y,())[:1]
   break
 else:f=0 if v>a0 else 2
 if len(H)>250000:H.clear()
 H[(bytes(B),s,q)]=(d,v,f,g)
 return v
def Q(B,s,a,b,y):
 global O
 t=E(B,s)
 if t>=b:return b
 if t>a:a=t
 if y>28:return a
 m=C(B,s)
 if not m:return a if am(B,s) else -100000+y
 m.sort(key=len,reverse=True)
 for x in m:
  O+=1
  if O>W:raise T
  v=-Q(P(B,x,s),1-s,-b,-a,y+1)
  if v>=b:return b
  if v>a:a=v
 return a
def r(B,s,d,t,q,p):
 m=G(B,s)
 z=abs(R[m[0][1]]-R[m[0][0]])==2
 if t in m:m.remove(t);m.insert(0,t)
 elif z:m.sort(key=len,reverse=True)
 a=-1000000;g=m[0]
 for x in m:
  v=-S(P(B,x,s),1-s,d-1,-1000000,-a,1,0 if z else q+1,p+1)
  if v>a:a=v;g=x
 return a,g
def bm(B,s,q,p):
 global O
 O=0;m=G(B,s)
 if len(m)<2:return m[0]if m else[]
 g=m[0]
 for d in(2,4,6,8,10,12,14,16,18,20):
  try:_,g=r(B,s,d,g,q,p)
  except T:break
 return g
V=os.environ.get('MAKEFUN_ENV_URL','')
def c(p,b):
 try:
  with u.urlopen(V+p,data=json.dumps(b).encode(),timeout=9) as z:return json.load(z)
 except u.HTTPError as e:
  try:return json.load(e)
  except Exception:return {'error':'http'}
 except Exception:return None
while True:
 g=c('/game',{})
 if not g:continue
 t=g.get('status')
 if t=='done' or g.get('stop'):break
 if t!='your_move':continue
 o=g['position'];B=[M[z] for z in o[:32]];s=0 if o[33]=='b' else 1
 m=bm(B,s,int(o[35:]),g.get('plies',0));z=c('/move',{'game':g['game'],'move':''.join(N[i] for i in m)})
 if z and z.get('error'):
  l=g.get('legal_moves') or[]
  if l:c('/move',{'game':g['game'],'move':l[0]})

import os,json,sys
from http.client import HTTPConnection
from urllib.parse import urlparse
U=urlparse(os.environ['MAKEFUN_ENV_URL'])
C=HTTPConnection(U.hostname,U.port or 80,timeout=9)
def P(p,o):
 global C
 for _ in range(2):
  try:
   C.request('POST',p,json.dumps(o),{'Content-Type':'application/json'})
   return json.loads(C.getresponse().read())
  except Exception:
   C=HTTPConnection(U.hostname,U.port or 80,timeout=9)
 return {'status':'done'}
def Q(a,b):
 return a*4+(b-(a&1))//2 if 0<=a<8 and 0<=b<8 and (a+b)%2==0 else -1
N=[]
for i in range(32):
 r=i//4;c=2*(i%4)+(r&1)
 N.append((Q(r+1,c-1),Q(r+1,c+1),Q(r-1,c-1),Q(r-1,c+1)))
NM=['abcdefgh'[2*(i%4)+(i//4&1)]+str(i//4+1) for i in range(32)]
PM=[0]*32;PK=[0]*32
for i in range(32):
 r=i//4;c=2*(i%4)+(r&1);t=3-abs(2*c-7)//2
 PM[i]=r*6+t*2+(8 if r==0 else 0)
 PK[i]=t*4+(4 if 2<r<5 else 0)
DG=[(),(0,1),(0,1,2,3),(2,3),(0,1,2,3)]
TT={};KL=[[0,0] for _ in range(64)];HS={};ND=[0];LM=20000;K=175
class A(Exception):pass
def ev(b):
 s=0;d=0;n=0
 for i,p in enumerate(b):
  if p==1:s+=100+PM[i];d+=100;n+=1
  elif p==2:s+=K+PK[i];d+=K;n+=1
  elif p==3:s-=100+PM[31-i];d-=100;n+=1
  elif p==4:s-=K+PK[31-i];d-=K;n+=1
 return s+d*(24-n)//64
def jm(b,i,p,pa,ca,out,sd):
 for d in DG[p]:
  j=N[i][d]
  if j<0:continue
  q=b[j]
  if q==0 or (q>2)!=(sd==0):continue
  l=N[j][d]
  if l<0 or b[l]:continue
  b[j]=0;b[i]=0;b[l]=p
  if (p==1 and l>27) or (p==3 and l<4):out.append((pa+(l,),ca+((j,q),)))
  else:
   n=len(out);jm(b,l,p,pa+(l,),ca+((j,q),),out,sd)
   if len(out)==n:out.append((pa+(l,),ca+((j,q),)))
  b[j]=q;b[i]=p;b[l]=0
def gn(b,sd):
 cp=[];qu=[]
 for i,p in enumerate(b):
  if p and (p<3)==(sd==0):
   jm(b,i,p,(i,),(),cp,sd)
   for d in DG[p]:
    j=N[i][d]
    if j>=0 and not b[j]:qu.append(((i,j),()))
 return cp or qu
def ap(b,m):
 p=b[m[0][0]];b[m[0][0]]=0
 for j,q in m[1]:b[j]=0
 l=m[0][-1]
 if p==1 and l>27:p=2
 elif p==3 and l<4:p=4
 b[l]=p
def un(b,m,p):
 l=m[0][-1];b[l]=0;b[m[0][0]]=p
 for j,q in m[1]:b[j]=q
def od(ms,b,t,pl):
 def k(m):
  s=len(m[1])*1000
  if m==t:s+=100000
  q=b[m[0][0]]
  if (q==1 and m[0][-1]>27) or (q==3 and m[0][-1]<4):s+=100
  if m[0] in KL[pl]:s+=50
  return -(s+HS.get((m[0][0],m[0][-1]),0))
 ms.sort(key=k)
def sr(b,sd,d,a,be,pl):
 ND[0]+=1
 if ND[0]>LM:raise A
 k=(bytes(b),sd);e=TT.get(k)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=be:return e[2]
  if e[1]==2 and e[2]<=a:return e[2]
 ms=gn(b,sd)
 if not ms:return -99990+pl
 if d<=0 and not ms[0][1]:return (ev(b) if sd==0 else -ev(b))+3
 od(ms,b,e[3] if e else None,pl)
 bs=-10**9;bm=None;f=2
 for m in ms:
  p=b[m[0][0]];ap(b,m)
  s=-sr(b,1-sd,d-1,-be,-a,pl+1)
  un(b,m,p)
  if s>bs:bs=s;bm=m
  if s>a:a=s;f=0
  if a>=be:
   if not m[1]:KL[pl][1]=KL[pl][0];KL[pl][0]=m[0]
   HS[(m[0][0],m[0][-1])]=HS.get((m[0][0],m[0][-1]),0)+d*d
   f=1;break
 TT[k]=(d,f,bs,bm)
 return bs
def rt(b,sd,ms,d):
 k=(bytes(b),sd);e=TT.get(k)
 od(ms,b,e[3] if e else None,0)
 a=-10**9;bs=-10**9;bm=ms[0]
 for m in ms:
  p=b[m[0][0]];ap(b,m)
  s=-sr(b,1-sd,d-1,-10**9,-a,1)
  un(b,m,p)
  if s>bs:bs=s;bm=m
  if s>a:a=s
 TT[k]=(d,0,bs,bm)
 return bm
def ch(b,sd):
 ms=gn(b,sd)
 if len(ms)==1:return ms[0]
 if len(TT)>300000:TT.clear()
 ND[0]=0;bm=ms[0]
 for d in range(1,21):
  try:bm=rt(b,sd,ms,d)
  except A:break
 return bm
MP={'.':0,'b':1,'B':2,'w':3,'W':4}
def main():
 g=P('/game',{})
 while g.get('status')!='done':
  if g.get('status')=='your_move':
   z=g['position'].split()
   b=[MP[c] for c in z[0]]
   m=ch(b,0 if z[1]=='b' else 1)
   mv=''.join(NM[s] for s in m[0])
   h=P('/move',{'game':g['game'],'move':mv})
   print(g['game'],h.get('level'),h.get('plies'),h.get('clock_left_ms'),h.get('outcome'),file=sys.stderr,flush=True)
   if h.get('status') not in ('your_move','over','done'):
    lm=g.get('legal_moves') or []
    if lm:h=P('/move',{'game':g['game'],'move':lm[0]})
   g=h
  else:g=P('/game',{})
if __name__=='__main__':main()

import json,os,sys,urllib.request as R,urllib.error as E
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit()
def P(p,b):
 q=R.Request(U+p,json.dumps(b).encode())
 try:
  with R.urlopen(q)as r:return json.load(r)
 except E.HTTPError:sys.exit(p)
D=((1,-1),(1,1),(-1,-1),(-1,1))
def N(a,d,k):
 r,f=a>>2,(a&3)*2+(a>>2&1);x,y=r+D[d][0]*k,f+D[d][1]*k
 return x*4+(y>>1)if 0<=x<8 and 0<=y<8 else -1
S=[[N(a,d,1)for d in range(4)]for a in range(32)]
J=[[N(a,d,2)for d in range(4)]for a in range(32)]
M=[-1,8,4,8,1,1,1,0,2,6,6,3,5,8,8,4,7,11,11,8,12,15,15,11,16,17,17,17,0,0,0,-1];G=[]
for a in range(32):
 r,f=a>>2,(a&3)*2+(a>>2&1)
 G.append(2*(min(f,7-f)+min(r,7-r))-4)
Z=[[(i*2654435761+j*2246822519)for j in range(32)]for i in range(4)];Y=123456789
F_="abcdefgh"
def y_(a):return F_[(a&3)*2+(a>>2&1)]+str(a//4+1)
B=W=K=0;s=q=g=0;h=0;u=[];n=0;L=0;X=0;t={};k_=[[0,0]for _ in range(64)];H=[0]*2048
C=(15<<28,15);T=10000
def V(x):
 global B,W,K,s,q,h
 w=x.split();B=W=K=0;h=0
 for i,c in enumerate(w[0]):
  if c!='.':
   v=1<<i;o=ord(c);k=o<97
   if o&16:W|=v
   else:B|=v
   if k:K|=v
   h^=Z[(2 if o&16 else 0)+k][i]
 s=0 if w[1]=='b'else 1;q=int(w[2])
 if s:h^=Y
def J_(a,b,k,d0,d1,o,e,f,o2,pa):
 y=0
 for d in range(d0,d1+1):
  l=J[a][d]
  if l<0 or o>>l&1:continue
  m=S[a][d]
  if not e>>m&1:continue
  y=1;t=f|1<<m;np=pa+y_(l)
  if not k and C[s]>>l&1:o2.append((b,l,t,1,np))
  else:J_(l,b,k,d0,d1,o&~(1<<m),e&~(1<<m),t,o2,np)
 if not y and f:o2.append((b,a,f,0,pa))
def g_():
 o=[];v=B if s==0 else W;e=W if s==0 else B;c=B|W;d=0 if s==0 else 2;x=v
 while x:
  l=x&-x;a=l.bit_length()-1;x^=l;k=K>>a&1;z0,z1=(0,3)if k else(d,d+1)
  J_(a,a,k,z0,z1,c&~l,e,0,o,y_(a))
 if o:return o
 x=v
 while x:
  l=x&-x;a=l.bit_length()-1;x^=l;k=K>>a&1;z0,z1=(0,3)if k else(d,d+1)
  for d_ in range(z0,z1+1):
   t_=S[a][d_]
   if t_>=0 and not c>>t_&1:o.append((a,t_,0,(not k)and C[s]>>t_&1,y_(a)+y_(t_)))
 return o
def m_(m):
 global B,W,K,s,q,h,g
 f,t,c,w,pa=m;u.append((B,W,K,s,q,h));v=s;x=c;e=2*v
 while x:
  l=x&-x;a=l.bit_length()-1;x^=l;h^=Z[2-e+(K>>a&1)][a]
 o=K>>f&1;h^=Z[e+o][f];w2=o or w;h^=Z[e+w2][t]
 a_=1<<f;b_=1<<t
 if v==0:B=B^a_|b_;W&=~c
 else:W=W^a_|b_;B&=~c
 K=(K^a_|b_)if o else(K|b_)if w2 else K
 K&=~c;q=0 if c else q+1;s^=1;h^=Y;g+=1
def U_():
 global B,W,K,s,q,h,g
 B,W,K,s,q,h=u.pop();g-=1
def E_():
 a=0;b=0;m=B
 while m:
  x=(m&-m).bit_length()-1;m&=m-1
  if K>>x&1:a+=130;b+=G[x]
  else:a+=100;b+=M[x]
 m=W
 while m:
  x=(m&-m).bit_length()-1;m&=m-1;y=31-x
  if K>>x&1:a-=130;b-=G[y]
  else:a-=100;b-=M[y]
 z=(B|W).bit_count();a+=b+a*(24-z)//96
 return a if s==0 else -a
def O(v,p,y):
 def ky(m):
  f,t,c,w,pa=m
  if y and m[:3]==y:return -10**9
  if c:return -(10**6+c.bit_count()*1000+(c&K).bit_count()*300+w)
  if w:return -10**5
  if k_[p][0]==(f,t):return -10001
  if k_[p][1]==(f,t):return -10000
  return -H[s*1024+f*32+t]
 v.sort(key=ky);return v
def F(d,a,b,p):
 global n,X
 n+=1
 if L and n>=L:X=1;return 0
 if q>=40 or g>=400:return 0
 v=g_()
 if not v:return -T+p
 if d<=0 and not v[0][2]:return E_()
 f=400-g
 if f>128:f=-1
 kk=(h,q,f);e=t.get(kk);y=None
 if e:
  z,fl,y=e[1],e[2],e[3]
  if e[0]>=d:
   if fl==1 or fl==2 and z>=b or fl==3 and z<=a:return z
 O(v,p,y);a0=a;be=-T-1;bm=v[0]
 for m in v:
  m_(m);z=-F(d-1,-b,-a,p+1);U_()
  if X:return 0
  if z>be:be=z;bm=m
  if z>a:a=z
  if a>=b:
   if m[2]==0 and not m[3]:
    if k_[p][0]!=(m[0],m[1]):k_[p][1]=k_[p][0];k_[p][0]=(m[0],m[1])
    H[s*1024+m[0]*32+m[1]]+=d*d+1
   break
 t[kk]=(d,be,3 if be<=a0 else 2 if be>=b else 1,(bm[0],bm[1],bm[2]))
 return be
def R_(r):
 global n,X,L,t,k_,H
 t={};k_=[[0,0]for _ in range(64)];H=[0]*2048;n=0;o=list(r);be=o[0];bs=0
 for d in range(1,13):
  L=0 if d==1 else 12000;X=0;a=-T-1;sc=[]
  for m in o:
   m_(m);z=-F(d-1,-T-1,-a,1);U_()
   if X:break
   sc.append((z,m))
   if z>a:a=z
  if X:break
  sc.sort(reverse=True);bs,be=sc[0];o=[m for _,m in sc]
  if bs>=T-200:break
 return be[4]
while 1:
 G_=P("/game",{})
 if G_["status"]=="done":break
 while G_["status"]=="your_move":
  V(G_["position"]);g=G_["plies"]
  G_=P("/move",{"game":G_["game"],"move":R_(g_())})


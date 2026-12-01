import os,json,http.client as H
M=4294967295;V=252645135;O=4042322160;E=16843009;Q=2155905152
C=(3,4,-4,-5)
def F(x,d):
 a=x&~(E if d%3==0 else Q)
 return(((a&V)<<C[d]|(a&O)<<C[d]+1)&M)if d<2 else((a&V)>>-C[d]|(a&O)>>-C[d]-1)
I={chr(97+2*c+(r&1))+str(r+1):4*r+c for r in range(8)for c in range(4)}
K=[15<<4*r for r in range(8)]
W=(2,4,7,11,16,24)
S={};n=0
def J(a,b,c,d,t,q,k,p,y,o):
 e=c|d if t==0 else a|b;z=a|b|c|d;g=(0,1,2,3)if k else((0,1)if t==0 else(2,3));f=0
 for h in g:
  m=F(q,h)
  if m&e:
   l=F(m,h)
   if l&~z:
    j=l.bit_length()-1
    if not k and j>>2==7-7*t:o.append((p+(j,),y|m));f=1;continue
    if t==0:J((a^q)|l if not k else a,(b^q)|l if k else b,c&~m,d&~m,t,l,k,p+(j,),y|m,o)
    else:J(a&~m,b&~m,(c^q)|l if not k else c,(d^q)|l if k else d,t,l,k,p+(j,),y|m,o)
    f=1
 if not f and len(p)>1:o.append((p,y))
def G(a,b,c,d,t):
 o=[];x=(a|b)if t==0 else(c|d);k=b if t==0 else d
 while x:
  q=x&-x;x^=q;J(a,b,c,d,t,q,bool(q&k),(q.bit_length()-1,),0,o)
 if o:return o
 z=a|b|c|d;w=a if t==0 else c;v=b if t==0 else d
 for k2,s in enumerate((w,v)):
  g=(0,1,2,3)if k2 else((0,1)if t==0 else(2,3))
  while s:
   q=s&-s;s^=q
   for h in g:
    l=F(q,h)&~z
    if l:o.append(((q.bit_length()-1,l.bit_length()-1),0))
 return o
def A(a,b,c,d,t,p,y):
 s,e=p[0],p[-1];q=1<<s;l=1<<e
 if t==0:
  if q&b:b=(b^q)|l
  elif e>>2==7:a^=q;b|=l
  else:a=(a^q)|l
  return a,b,c&~y,d&~y
 if q&d:d=(d^q)|l
 elif e>>2==0:c^=q;d|=l
 else:c=(c^q)|l
 return a&~y,b&~y,c,d
def Y(a,b,c,d,t):
 s=(a.bit_count()-c.bit_count())*100+(b.bit_count()-d.bit_count())*275
 s+=sum(W[r]*((a&K[r+1]).bit_count()-(c&K[6-r]).bit_count())for r in range(6))
 s+=8*(((a|b)&0x66000).bit_count()-((c|d)&0x66000).bit_count())
 u=a.bit_count()+b.bit_count()+c.bit_count()+d.bit_count()
 s=s*(72-u)//48
 return s if t==0 else-s
def Z(a,b,c,d,t,e,x,y,p):
 global n
 n+=1
 if n>B:raise ValueError
 if e<=0:
  s=Y(a,b,c,d,t)
  if s>=y:return y
  if s>x:x=s
  m=G(a,b,c,d,t);v=[z for z in m if z[1]]
  if not v:return-100000+p if not m else x
  m=v
  m.sort(key=lambda z:z[1].bit_count(),reverse=True)
  for q,z in m:
   A1=A(a,b,c,d,t,q,z);u=-Z(A1[0],A1[1],A1[2],A1[3],1-t,0,-y,-x,p+1)
   if u>=y:return y
   if u>x:x=u
  return x
 k=(a,b,c,d,t,e);g=S.get(k)
 if g:
  s,f,v=g
  if f==0:return s
  if f==1 and s>=y:return s
  if f==2 and s<=x:return s
 m=G(a,b,c,d,t)
 if not m:return-100000+p
 m.sort(key=lambda z:(100000 if g and z==g[2] else 0)+1000*z[1].bit_count(),reverse=True)
 u=-100000;w=m[0];o=x
 for q,z in m:
  A1=A(a,b,c,d,t,q,z);v=-Z(A1[0],A1[1],A1[2],A1[3],1-t,e-1,-y,-x,p+1)
  if v>u:u=v;w=(q,z)
  if v>x:x=v
  if x>=y:break
 f=2 if u<=o else(1 if u>=y else 0)
 if len(S)>300000:S.clear()
 S[k]=(u,f,w)
 return u
def P(a,b,c,d,t,L):
 global n,B
 r=[]
 for v in L:
  q=[I[v[i:i+2]]for i in range(0,len(v),2)];y=0
  for s,e in zip(q,q[1:]):
   if abs(s-e)in(7,9):y|=1<<(s+e)//2
  r.append((tuple(q),y,v))
 n=0;u=a.bit_count()+b.bit_count()+c.bit_count()+d.bit_count();B=6000+700*(24-u)
 w=r[0][2];s={v:0 for _,_,v in r}
 try:
  for e in range(1,13):
   z=None;h=-100000
   for q,y,v in sorted(r,key=lambda m:s[m[2]],reverse=True):
    A1=A(a,b,c,d,t,q,y);j=-Z(A1[0],A1[1],A1[2],A1[3],1-t,e-1,-100000,100000,1);s[v]=j
    if j>h:h=j;z=v
   w=z
   if h>99900:break
 except ValueError:pass
 return w
def main():
 h,p=os.environ['MAKEFUN_ENV_URL'][7:].rstrip('/').split(':')
 k=H.HTTPConnection(h,int(p))
 def O(p,o):
  k.request('POST',p,json.dumps(o),{'Content-Type':'application/json'});r=k.getresponse();return json.loads(r.read())
 while 1:
  g=O('/game',{})
  if'game'not in g:break
  while g.get('status')=='your_move':
   L=g['legal_moves']
   if len(L)==1:v=L[0]
   else:
    p=g['position'].split();B=[0,0,0,0]
    for i,h in enumerate(p[0]):
     j='bBwW'.find(h)
     if j>=0:B[j]|=1<<i
    v=P(*B,0 if p[1]=='b' else 1,L)
   g=O('/move',{'game':g['game'],'move':v})
   if g.get('status')not in('your_move','over'):
    for z in L:
     g=O('/move',{'game':g['game'],'move':z})
     if g.get('status')in('your_move','over'):break
    else:break
main()

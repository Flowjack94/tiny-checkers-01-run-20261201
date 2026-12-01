import os,json as j,http.client as H
M=4294967295;V=252645135;O=4042322160;E=16843009;Q=2155905152
U=lambda x:(((x&~E&V)<<3)|((x&~E&O)<<4))&M
R=lambda x:(((x&~Q&V)<<4)|((x&~Q&O)<<5))&M
L=lambda x:((x&~Q&V)>>4)|((x&~Q&O)>>3)
D=lambda x:((x&~E&V)>>5)|((x&~E&O)>>4)
F=(U,R,L,D)
W=(2,4,7,11,16,24)
def C(a,b,c,d,t):
 e=c|d if t==0 else a|b;z=a|b|c|d;m,k=(a,b)if t==0 else(c,d);s=0
 for h in((U,R)if t==0 else(L,D)):s|=h(h(m)&e)
 for h in F:s|=h(h(k)&e)
 return s&~z
S={};n=0;KL=[0]*16;HI=[0]*1024
def J(a,b,c,d,t,q,k,p,y,o):
 e=c|d if t==0 else a|b;z=a|b|c|d;g=F if k else(F[:2]if t==0 else F[2:]);f=0
 for h in g:
  m=h(q)
  if m&e:
   l=h(m)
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
  g=F if k2 else(F[:2]if t==0 else F[2:])
  while s:
   q=s&-s;s^=q
   for h in g:
    l=h(q)&~z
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
 s+=sum(W[r]*((a&(15<<4*r+4)).bit_count()-(c&(15<<24-4*r)).bit_count())for r in range(6))
 u=a.bit_count()+b.bit_count()+c.bit_count()+d.bit_count()
 s=s*(72-u)//48
 return s if t==0 else-s
def Z(a,b,c,d,t,e,x,y,p):
 global n
 n+=1
 if n>B:raise ValueError
 if e<=0:
  if not C(a,b,c,d,t):
   if not G(a,b,c,d,t):return-100000+p
   s=Y(a,b,c,d,t)
   return y if s>=y else(s if s>x else x)
  m=[z for z in G(a,b,c,d,t)if z[1]]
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
 m.sort(key=lambda z:(100000 if g and z==g[2] else 0)+1000*z[1].bit_count()+(10000 if z==KL[p] else 0)+HI[z[0][0]*32+z[0][1]],reverse=True)
 u=-100000;w=m[0];o=x
 for q,z in m:
  A1=A(a,b,c,d,t,q,z);v=-Z(A1[0],A1[1],A1[2],A1[3],1-t,e-1,-y,-x,p+1)
  if v>u:u=v;w=(q,z)
  if v>x:x=v
  if x>=y:
   if not z:KL[p]=(q,z);HI[q[0]*32+q[1]]+=e*e
   break
 f=2 if u<=o else(1 if u>=y else 0)
 if len(S)>300000:S.clear()
 S[k]=(u,f,w)
 return u
def P(a,b,c,d,t,L):
 global n,B
 r=[]
 for q,y in G(a,b,c,d,t):
  v=''.join(chr(97+2*(s&3)+((s>>2)&1))+str((s>>2)+1)for s in q)
  r.append((q,y,v))
 if not r:return L[0]
 n=0;u=a.bit_count()+b.bit_count()+c.bit_count()+d.bit_count();B=7000+700*(24-u)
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
 return w if w in L else L[0]
def main():
 h,p=os.environ['MAKEFUN_ENV_URL'][7:].split(':')
 k=H.HTTPConnection(h,int(p))
 def O(p,o):
  k.request('POST',p,j.dumps(o),{'Content-Type':'application/json'});r=k.getresponse();return j.loads(r.read())
 while 1:
  g=O('/game',{})
  if'game'not in g:break
  while g.get('status')=='your_move':
   L=g['legal_moves']
   if len(L)==1:v=L[0]
   else:
    p=g['position'].split();B=[0,0,0,0]
    for i,h in enumerate(p[0]):
     q='bBwW'.find(h)
     if q>=0:B[q]|=1<<i
    v=P(*B,0 if p[1]=='b' else 1,L)
   g=O('/move',{'game':g['game'],'move':v})
main()

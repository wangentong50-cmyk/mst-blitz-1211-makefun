import os,_json
from operator import itemgetter
class C:
 object_hook=None;parse_int=int;parse_float=float;parse_constant=float
 strict=True;object_pairs_hook=None;memo={}
a=os.listdir('/input')[0]
data=open('/input/'+a,'rb').read()
d=_json.make_scanner(C())('['+data[:-1].replace(b' ',b',').replace(b'\n',b',').decode()+']',0)[0]
n=d[0];ws=d[4::3]
p=list(range(n));s=[1]*n;t=0;c=0
if ws and max(ws)<1000:
 e=list(zip(ws,d[2::3],d[3::3]));e.sort(key=itemgetter(0))
 for w,u,v in e:
  while p[u]!=u:p[u]=p[p[u]];u=p[u]
  while p[v]!=v:p[v]=p[p[v]];v=p[v]
  if u!=v:
   if s[u]<s[v]:u,v=v,u
   p[v]=u;s[u]+=s[v];t+=w;c+=1
   if c==n-1:break
else:
 e=sorted(w<<32|u<<16|v for w,u,v in zip(ws,d[2::3],d[3::3]))
 for x in e:
  u=x>>16&65535;v=x&65535
  while p[u]!=u:p[u]=p[p[u]];u=p[u]
  while p[v]!=v:p[v]=p[p[v]];v=p[v]
  if u!=v:
   if s[u]<s[v]:u,v=v,u
   p[v]=u;s[u]+=s[v];t+=x>>32;c+=1
   if c==n-1:break
open('/output/'+a[:-2]+'out','w').write(str(t if c==n-1 else -1)+'\n')

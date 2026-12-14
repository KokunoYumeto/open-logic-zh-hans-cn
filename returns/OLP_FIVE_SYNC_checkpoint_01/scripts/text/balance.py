# SPDX-License-Identifier: MIT
import sys
sys.path.insert(0,'run/scripts/prop')
from inspect_loci import *
def balanced(s,root,f):
 a,b=bounds(s)
 old=a,b
 ls=lines(root/f)
 def within(j):
  t='\n'.join(ls[:j])
  t=re.sub(r'\\\\\[[^]\n]{1,16}\]','',t)
  return t.count('$')%2 or t.count('\\[')!=t.count('\\]')
 while a>1 and within(a-1):a-=1
 while b<len(ls)and within(b):b+=1
 new=span(a,b)
 if old!=(a,b):
  if max(old[0]-a,b-old[1])>4:print('review',f,s,new);return s
  print(f.split('/')[-1],s,'=>',new)
 return new
for j in sys.argv[1:]:
 p=Home/('Review_'+j+'.txt')
 out=[]
 for r in p.read_text().splitlines():
  if not r:continue
  k,e,z,reason=r.split(' ',3)
  if e!='-':
   f=P[j+'-'+k]['file']
   e=balanced(e,En,f);z=balanced(z,Work,f)
  out.append(' '.join((k,e,z,reason)))
 p.write_text('\n'.join(out)+'\n')

# SPDX-License-Identifier: MIT
"""Resolve old errata coordinates in the accepted source. Mark nonlocal clues for separate reading."""
from sync_index import *
@functools.cache
def raw_position(f):
 ls=lines(En/f); ns=[norm(s)for s in ls]
 return ''.join(ns),list(itertools.accumulate(map(len,ns)))
def target(d):
 f=d['file']; s=norm(d['old'])
 a,offset=raw_position(f)
 def exact(needle):
  if not needle or a.count(needle)!=1:return ''
  i=a.find(needle)
  return span(bisect.bisect_right(offset,i)+1,bisect.bisect_left(offset,i+len(needle))+1)
 full=exact(s)
 if full:return full,'full'
 x,y=exact(s[:65]),exact(s[-65:])
 if x or y:
  i,j=bounds(x or y)[0],bounds(y or x)[1]
  if i<=j:return span(i,j),'edge'
 return d['en'],'coordinate'
def checks():
 for k,d in E.items():
  t,method=target(d)
  f=d['file']
  loc=project(f,t)
  ps=sorted([(dist(t,e),l,e,z)for l in C[f]for e,z,_ in L[l]if not l==k])
  near=sorted(set(x[1]for x in ps if x[0]<=1))
  direct=bool(L[k]);code='direct'if direct else 'PR'if any(l in P for l in near)and d['pr'].startswith('yes')else 'review'
  yield k,f,t,loc,method,near,code
if __name__=='__main__':
 count=collections.Counter();out=[]
 for k,f,t,loc,method,near,code in checks():
  count[code]+=1
  if code!='review':continue
  j=E[k];out.append(' '.join((k,Path(f).stem,t,loc,','.join(near),clip(j['new'],128)))) 
  out.append(clip(grab(Work/f,context(f,loc,1)),225))
 (Tmp/'additional.txt').write_text('\n'.join(out)+'\n')
 print(count)


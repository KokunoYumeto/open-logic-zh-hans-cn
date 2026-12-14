# SPDX-License-Identifier: MIT
"""Resolve exact arrangement changes and collate place-level differences for reading."""
from in031 import *
sys.path.insert(0,'run/scripts/prop')
import loci as g
from collections import Counter,defaultdict
from functools import cache
@cache
def key_match(ed):
 d=defaultdict(list)
 for key,v in g.P.items():
  for kind,rx,norm in [('formula',audit.MATH_SEG,audit.norm),('label',LABEL,labelnorm),('ref',REF,labelnorm)]:
   before,after=[Counter(norm(m[0])for m in rx.finditer(body(v[k])))for k in ('old','new')]
   if before!=after:d[(v['file'],kind)].append((key,g.bounds(v['en']),before-after,after-before))
 return d
def coords(f,x,y,ed='zh-Hans',phase='base'):
 base=Path('trees' if phase=='base'else'work/locale')/ed
 en=Path('trees/en')
 anchor=lambda z:(min(k[1]for k in z),max(k[2]for k in z))
 e=anchor(x) if x else g.bounds(g.project(f,g.span(*anchor(y)),base,en))
 z=anchor(y) if y else g.bounds(g.project(f,g.span(*e),en,base))
 return e,z
def norm(x):
 x=re.sub(r'^\$\$?|\$\$?$|^\\[\[\(]|\\[\]\)]$','',x)
 x=re.sub(r'\\(?:,|[;!:]|q?quad|allowbreak|displaystyle|textstyle|bigg?[lr]?|Bigg?[lr]?|left(?!arrow)|right(?!arrow)|!| )','',x)
 x=re.sub(r'\\(le|ge|ne)q',r'\\\1',x)
 x=re.sub(r'\\(?:l)(forall|exists)',r'\\\1',x)
 x=re.sub(r'\\(?:dots|cdots|ldots)','',x)
 x=re.sub(r'(?<!\\)[{}]|[,\s~]|\\\\|&','',x)
 return x.strip('.,:;，。；、')
def classify(r,ed,phase):
 f=r['file'];kind=r['kind']
 x,y=r['en'],r['ed']
 a,b=coords(f,x,y,ed,phase)
 en=g.span(*a);zh=g.span(*b)
 if kind=='formula' and x and y:
  m,n=[''.join(norm(xx[0])for xx in z)for z in(x,y)]
  if m==n:return (en,zh,'layout','')
 key=lambda z:Counter(v[0]for v in z)
 l=key(x);r=key(y)
 keys=[]
 for k,(i,j),p,q in key_match(ed).get((f,kind),[]):
  if (x and (i>a[1]+2 or j<a[0]-2))or (not x and(i>a[1]+8 or j<a[0]-8)):continue
  if l<=p and r<=q:keys.append(k)
 if len(keys)==1:return en,zh,'signed',keys[0]
 priors=[k for k,v in g.P.items()if v['file']==f and g.bounds(v['en'])[1]>=a[0]-3 and g.bounds(v['en'])[0]<=a[1]+3]
 priors+=[k for k,v in g.E.items()if v['file']==f and g.bounds(v['en'])[1]>=a[0]-6 and g.bounds(v['en'])[0]<=a[1]+3]
 return en,zh,'read',','.join(priors)
def queue(ed='zh-Hans',phase='base'):
 q=Path('temp')/(ed+'-in031');vv=obj(q/(phase+'.json'))
 data=[];group=[];last=''
 for r in vv:
  n=r['i'];f=r['file'];kind=r['kind'];x,y=r['en'],r['ed']
  i,j,k,l=classify(r,ed,phase)
  data.append([n,f,kind,i,j,k,l])
  if k!='read':continue
  if last!=f:group.append(f'{n} {f[8:-4]}');last=f
  line=lambda z:' '.join(a[0]for a in z)
  group.append(f'{n} {i}/{j} {l} {line(x)} | {line(y)}')
 print(Counter(row[5]for row in data))
 write(D/ed/'comparison'/phase/'QUEUE.tsv','id file kind english translation category related',data)
 (q/(phase+'-queue.txt')).write_text('\n'.join(group)+'\n')
def show(ed,phase,nums):
 q=Path('temp')/(ed+'-in031');vv=obj(q/(phase+'.json'))
 for n in nums:
  i=int(n);r=vv[i-1];f=r['file'];x=r['en'];y=r['ed']
  a,b=coords(f,x,y,ed,phase)
  print(i,f[8:-4])
  for s,root,sp in [('EN',Path('trees/en'),a),('ED',Path('trees' if phase=='base'else'work/locale')/ed,b)]:
   print(s,g.span(*sp),g.sm(g.grab(root/f,g.span(max(1,sp[0]-1),sp[1]+1))))
if __name__=='__main__':
 if len(sys.argv)>3:show(*sys.argv[1:3],sys.argv[3:])
 else:queue(*sys.argv[1:])

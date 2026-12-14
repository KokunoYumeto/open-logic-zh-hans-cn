# SPDX-License-Identifier: MIT
"""Narrow structural comparisons to the passages with missing tokens or sparse prose."""
from eh_link import *
sys.path.insert(0,'run/scripts')
import events as ev
from collections import Counter
place=ev.D/ed/'structure'
idx=[r for r in ev.read(place/'base/STRUCTURE.tsv')if r['flags']]
def paragraphs(ls,role):
 s='\n'.join(ls)
 result=[]
 for m in re.finditer(r'(?ms)\S.*?(?=\n\s*\n|\Z)',s):
  a=s.count('\n',0,m.start())+1;b=s.count('\n',0,m.end())+1
  t=re.sub(r'\\(?:ol(?:fileid|import|label)|begin|end|documentclass)[^\n]*','',m[0])
  t=re.sub(r'(?m)%.*','',t)
  t=re.sub(r'\\[A-Za-z@]+|!![a-z]*\{[^}]*\}|\$[^$]*\$','',t)
  n=len(re.findall(r'[^\W\d_]',t))
  if n>=(20 if role else 7):result.append((a,b,n))
 return result
def sel(i,r):
 f=r['file']
 x,y=readlines(EN/f),readlines(LC/f)
 a,b=paragraphs(x,1),paragraphs(y,0)
 def score(p):
  j,c=p
  if len(a)==len(b):d=b[j]
  else:
   g,h=locate(f,*c[:2])
   d=min(b,key=lambda d:abs(c[0]/len(x)-d[0]/len(y))+abs(c[1]/len(x)-d[1]/len(y))+.02*abs((d[0]+d[1]-g-h)/max(4,h-g)))
  return ((d[2]+15)/(c[2]+15),c[:2],d[:2])
 return sorted(map(score,enumerate(a))) if a and b else []
def excerpt(lines,span,limit):
 a,b=span
 t=' '.join((' '.join(lines[a-1:b])).split())
 return str(a)+'-'+str(b)+' '+(t if len(t)<=limit else t[:limit//2]+' … '+t[-limit//2:])
def focus(n,l=1,size=500):
 r=idx[n-1];f=r['file']
 print(n,f[8:-4],r['flags'])
 for ratio,x,y in sel(n,r)[:l]:
  print(excerpt(readlines(EN/f),x,size))
  print(excerpt(readlines(LC/f),y,size))
if __name__=='__main__':
 for i,r in enumerate(idx,1):
  if len(sys.argv)==2:print(i,Path(r['file']).stem,r['flags'],r['label_keys_absent'],r['missing_env'])
  elif sys.argv[2] in r['flags'] or str(i) in sys.argv[2].split(','):focus(i,*map(int,sys.argv[3:]))

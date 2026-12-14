# SPDX-License-Identifier: MIT
"""Inspection queue for residual groups. This script produces triage, not verdicts."""
from in031 import *
import functools,collections
def pr_matches():
 ans=collections.defaultdict(lambda:[[],[]])
 spans=collections.defaultdict(list)
 for p in sorted(Path('src/updated/open_pr_diffs').glob('PR_*.diff')):
  k='#'+p.stem[3:]
  h=0
  for l in p.read_text().splitlines():
   if l.startswith('+++ b/'):f=l[6:]
   elif l.startswith('@@ '):
    i,j=re.match(r'@@ -(\d+)(?:,(\d+))?',l).groups()
    i=int(i);h+=1
    spans[f].append((i,i+int(j or 1)-1,k+'-'+str(h)))
 return spans
def err_matches():
 res=collections.defaultdict(list)
 for i,r in enumerate(read('src/ERRATA_FOR_RICHARD.tsv'),1):
  n=re.match(r'\d+',r['line_a699128f'])
  if not n:continue
  line=int(n[0])
  res[r['file']].append((line,line+r['english_text_at_a699128f'].count('\n'),f'E{i}'))
 return res
def match(f,lines,ll,window=2):
 return [key for i,j,key in ll[f] if any(i-window<=l<=j+window for l in lines)]
@functools.lru_cache(None)
def xrefs(f,ed,stage):
 l=lambda d:[x[1]for x in tokens(body((d/f).read_text()),audit.MATH_SEG,audit.norm)]
 a=l(Path('trees/en'));b=l(Path('trees' if stage=='base'else'work/locale')/ed)
 return (max(a+[1]),max(b+[1]))
def shape(s):
 s=re.sub(r'^\$\$?|\$\$?$|^\\[\[\(]|\\[\]\)]$','',s)
 s=re.sub(r'\\(?:,|[;!:]|q?quad|allowbreak|displaystyle|textstyle|bigg?[lr]?|Bigg?[lr]?|left|right|!| )','',s)
 return s.strip('.,:;，。；、')
def sig(s):
 s=re.sub(r'\\(le|ge|ne)q',r'\\\1',s)
 s=re.sub(r'\\(?:l)(forall|exists)',r'\\\1',s)
 s=re.sub(r'\\(dots|cdots|ldots)','',s)
 s=re.sub(r'(?<!\\)[0-9]+(\.\d+)?em','',s)
 s=re.sub(r'(?<!\\)[{}]|[,\s~]|\\\\|&','',s)
 return s
def rows(ed='zh-Hans',phase='base'):
 q=Path('temp')/(ed+'-in031')
 return obj(q/(phase+'.json'))
def shortlist(ed='zh-Hans',phase='base'):
 prs=pr_matches();err=err_matches()
 prev=None;counts=collections.Counter()
 q=Path('temp')/(ed+'-in031');out=[]
 for r in rows(ed,phase):
  n=r['i'];kind=r['kind'];f=r['file'];a,b=r['en'],r['ed']
  en=[x[1]for x in a];tr=[x[1]for x in b]
  if not en:
   i,j=xrefs(f,ed,phase);en=[round(k*i/j)for k in tr];rad=10
  else:rad=2
  proposals=match(f,en,prs,rad)+match(f,en,err,rad+4)
  summary=lambda z:' '.join(shape(x[0])for x in z)
  x=summary(a);y=summary(b)
  if kind=='formula':
   if x==y:kind='layout'
   elif sig(x)==sig(y):kind='syntax'
   elif not x:kind='added'
   elif not y:kind='removed'
   else:kind='pair'
  counts[kind]+=1
  if f!=prev:
   out.append(str(n)+' '+f[8:-4]);prev=f
  out.append(str(n)+' '+kind[0]+(' '+','.join(proposals)if proposals else'')+' '+x+' | '+y)
 print(counts)
 (q/(phase+'-short.txt')).write_text('\n'.join(out)+'\n')
if __name__=='__main__':shortlist(*sys.argv[1:])

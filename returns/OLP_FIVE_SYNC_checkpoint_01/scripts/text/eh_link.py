# SPDX-License-Identifier: MIT
"""Align commit hunks with the endpoint via exact English edits and TeX anchors in order."""
from eh_parse import *
import bisect,functools,hashlib,csv
ed=sys.argv[1]
EN=Path('trees/en');LC=Path('work/locale')/ed;OUT=Path('run/records')/ed/'hunks'
OUT.mkdir(parents=True,exist_ok=True)
def mfile(f):
 if f.startswith('textbooks/'):return 'open-logic-complete.tex'
 if f.startswith('bib/'):
  for folder in ['source','upstream','english','']:
   if (LC/folder/f).exists():return (Path(folder)/f).as_posix()
  return 'open-logic-complete.tex'
 return f
@functools.lru_cache(None)
def readlines(p):return p.read_text(encoding='utf-8-sig').splitlines()
def compact(s):return re.sub(r'[ ~\t\n]+','',s)
def match(a,b):
 return list(difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks())
def after(h):
 p=readlines(EN/h.f)
 if p[h.after-1:h.after-1+len(h.post)]==h.post:return h.changed
 spans=[]
 for k in range(len(p)):
  if h.added and p[k:k+len(h.added)]==h.added:spans.append((k+1,k+len(h.added)))
 if spans:return min(spans,key=lambda z:abs(z[0]-h.changed[0]))
 byid={1:(18,21),2:(113,123),3:(64,64),80:(141,143),111:(104,104),113:(233,233),174:(186,186),548:(60,60),549:(56,56)}
 if h.id in byid:return byid[h.id]
 print('check drift',h.id,h.f,h.changed)
 return h.changed
def attach():
 mapped={};lt={}
 for c in cumulative:
  p=readlines(EN/c.f);assert p[c.after-1:c.after-1+len(c.post)]==c.post,c
  hh=[h for h in commits if h.key()==c.key()]
  if not hh:hh=[commits[{89:138,120:137,122:139,449:8,460:4,537:550,538:551}[c.id]-1]]
  primary=min(hh,key=lambda h:abs(c.changed[0]-h.changed[0]))
  assert primary.f==c.f and primary.added==c.added,(primary,c)
  assert primary.id not in mapped
  mapped[primary.id]=c;lt[c.id]=primary
 return mapped,lt
def anchors(s):
 text='\n'.join(s)
 nums=[-1]+[m.start() for m in re.finditer('\n',text)]
 key=re.compile(r'(?<!\\)\$(?:\\.|[^$\\]){1,350}?\$|\\(?:begin|end|olfileid|ollabel|label|cite\w*|olimport|olref|tagitem|iftag|oliflabeldef)(?:\[[^\]]*\])*\{[^}]+\}|!![a-z]*\{[^}]+\}|\\[a-zA-Z]+|\\\[|\\\]|[0-9०-९]{2,}|(?m:^[ \t]*$)')
 return [(compact(k[0]).translate(str.maketrans('०१२३४५६७८९','0123456789')),bisect.bisect(nums,k.start())) for k in key.finditer(text)]
@functools.lru_cache(None)
def coords(f):
 e,m=readlines(EN/f),readlines(LC/mfile(f))
 a,b=anchors(e),anchors(m)
 p=[(1,1)]
 for i,j,n in match([t[0] for t in a],[t[0] for t in b]):
  p.extend((a[i+r][1],b[j+r][1]) for r in range(n))
 p.append((len(e),len(m)))
 return p
def locate(f,lo,hi):
 m=readlines(LC/mfile(f));c=coords(f)
 i=bisect.bisect_left(c,(lo,0));j=bisect.bisect_right(c,(hi,1e9))
 a,b=c[max(0,i-1)],c[min(j,len(c)-1)]
 left=a[1];right=b[1]
 if i<j:
  left=min(left,c[i][1]);right=max(right,c[j-1][1])
 def estimate(x):
  if a[0]==b[0]:return a[1]
  return a[1]+round((b[1]-a[1])*(x-a[0])/(b[0]-a[0]))
 if right-left>=12:
  left=max(left,min(c[i][1],estimate(lo))-3)
  right=min(right,max(c[j-1][1],estimate(hi))+3)
 return max(left,1),min(right,len(m))
def span(h):
 i,j=after(h)
 m=readlines(LC/mfile(h.f))
 def key(z):return next(k for k,line in enumerate(m,1)if z in line)
 if h.id in (9,10):return ((key(r'\documentclass'),key(r'open-logic.sty'))if h.id==9 else (key(r'\tableofcontents'),key(r'\bibliography{')))
 if h.id==547:return (key('oljobname'),)*2
 if 548<=h.id<=551:return key(r'\MakeUppercase'),key(r'\today')

 if 140<=h.id<=146:return i,j
 if h.changed[0]<=3:return 1,4
 return locate(h.f,i,j)
if __name__=='__main__':
 mapped,lt=attach()
 assert len(mapped)==len(lt)==540
 for h in commits:
  if len(sys.argv)>2 and not int(sys.argv[2])<=h.id<=int(sys.argv[3]):continue
  a,b=after(h);c,d=span(h)
  assert 1<=c<=d<=len(readlines(LC/mfile(h.f))),(h.id,c,d)
  m=readlines(LC/mfile(h.f));t=' '.join(m[c-1:d])
  print(h.id,Path(h.f).stem,str(a)+'~'+str(c)+'-'+str(d),h.compact()[:128],t[:132])

# SPDX-License-Identifier: MIT
"""Compare the three in_031 streams by occurrence, retaining source lines and exact formula hashes."""
import sys,re,difflib,hashlib,collections,json
from pathlib import Path
sys.path[:0]=['run/scripts','src/tools']
from events import *
import audit_formulas_local as audit
LABEL=re.compile(r'\\(?:ol)?label(?:\[[^\]]*\])?\s*\{[^}]*\}')
REF=re.compile(r'\\(?:[cC]refrange\s*\{[^{}]*\}|oliflabeldef|[oO]lref|[cC]ref|ref|eqref|pageref|tagrefs?|hyperref|nameref)\*?(?:\[[^\]]*\])*\s*\{(?:[^{}]|\{[^{}]*\})*\}')
def h(s):return hashlib.sha256(s.encode()).hexdigest()
def labelnorm(s):return re.sub(r'\s+','',s)
def body(s):
 s=audit.COMMENT.sub('',s)
 m=re.search(r'\\begin\{document\}(.*)\\end\{document\}',s,re.S)
 return '\n'*s.count('\n',0,m.start(1))+m[1] if m else s
def tokens(s,rx,norm):
 return [(norm(r[0]),s.count('\n',0,r.start())+1,s.count('\n',0,r.end())+1,r[0])for r in rx.finditer(s)]
def compare(a,b):
 key=lambda x:[u[0]for u in x]
 ai,bi=key(a),key(b)
 if ai==bi:return [],[]
 residual=[collections.Counter(ai)-collections.Counter(bi),collections.Counter(bi)-collections.Counter(ai)]
 diffs=[]
 for op,i,j,k,l in difflib.SequenceMatcher(a=ai,b=bi,autojunk=False).get_opcodes():
  if op=='equal':continue
  group=[]
  for counts,seq in zip(residual,(a[i:j],b[k:l])):
   items=[]
   for x in seq:
    if counts[x[0]]:
     counts[x[0]]-=1
     items.append(x)
   group.append(items)
  if any(group):diffs.append(group)
 assert not any(any(c.values())for c in residual)
 return diffs,ai!=bi
def lines(a):
 return ','.join(str(x[1]) if x[1]==x[2]else f'{x[1]}-{x[2]}'for x in a)
def summary(a):
 return ' '.join(str(x[1])+'='+x[0] for x in a)
def parse(ed,phase):
 live=(Path('trees') if phase=='base'else Path('work/locale'))/ed
 home=D/ed/'comparison'/phase
 tmp=Path('temp')/(ed+'-in031')
 home.mkdir(parents=True,exist_ok=True);tmp.mkdir(parents=True,exist_ok=True)
 units=[];gaps=[];proof=[];text=[];seq=collections.Counter();tot=collections.Counter();data=[];anomaly=[]
 en=Path('trees/en')
 files=lambda p:sorted(str(x.relative_to(p))for x in(p/'content').rglob('*.tex'))
 assert files(en)==files(live)and len(files(en))==722
 for f in files(en):
  e=(en/f).read_text(encoding='utf-8-sig');t=(live/f).read_text(encoding='utf-8-sig')
  ee,tt=body(e),body(t)
  for name,rx,norm in [('formula',audit.MATH_SEG,audit.norm),('label',LABEL,labelnorm),('ref',REF,labelnorm)]:
   aa,bb=[tokens(s,rx,norm)for s in (ee,tt)]
   if name=='formula':
    for side,s,x in [('en',ee,aa),(ed,tt,bb)]:
     residue=rx.sub(lambda m:'\n'*m[0].count('\n'),s)
     for m in re.finditer(r'(?<!\\)\$|(?<!\\)\\[\[\]]|\\begin\{(?:equation|align|gather|multline|eqnarray)\*?\}',residue):
      anomaly.append([f,side,residue.count('\n',0,m.start())+1,m[0]])
   diffs,skipped=compare(aa,bb)
   ea=sum(len(a)for a,b in diffs);tb=sum(len(b)for a,b in diffs)
   fingerprint=lambda arr:h('\n'.join(sorted(h(x[0])for x in arr)))
   state='mismatch'if diffs else 'reordered'if skipped else'same'
   units.append([f,name,sha(en/f),sha(live/f),len(aa),len(bb),ea,tb,state,fingerprint(aa),fingerprint(bb)])
   seq[(name,state)]+=1;tot[(name,'en')]+=len(aa);tot[(name,ed)]+=len(bb)
   for a,b in diffs:
    i=len(gaps)+1
    gaps.append([i,f,name,lines(a),lines(b),len(a),len(b),fingerprint(a),fingerprint(b)])
    text.append(f'{i} {f[8:-4]} {name}  EN {summary(a)}  {ed} {summary(b)}')
    data.append(dict(i=i,file=f,kind=name,en=a,ed=b))
 write(home/'IN031.tsv','file kind en_sha256 edition_sha256 en edition en_only edition_only result en_bag_sha256 edition_bag_sha256',units)
 write(home/'GAPS.tsv','id file kind en_lines edition_lines en_only edition_only en_bag_sha256 edition_bag_sha256',gaps)
 write(home/'RESIDUE.tsv','file source line token',anomaly)
 (tmp/(phase+'.txt')).write_text('\n'.join(text)+'\n')
 save(tmp/(phase+'.json'),data)
 metrics={'phase':phase,'edition':ed,'files':len(units)//3,'objects':{' '.join(k):v for k,v in tot.items()},'groups':{' '.join(k):v for k,v in seq.items()},'gaps':len(gaps),'outside':len(anomaly)}
 save(home/'TOTALS.json',metrics)
 print(metrics)
if __name__=='__main__':parse(*sys.argv[1:])

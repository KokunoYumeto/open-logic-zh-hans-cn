# SPDX-License-Identifier: MIT
"""Supplement the supplied scanner where row spacing resembles a display opener."""
from queue031 import *
def probe(ed,release=False):
 d=D/ed/'comparison'; pairs=[]
 rule=re.compile(r'(?<!\\)(?:'+audit.MATH_SEG.pattern+')',re.S)
 for x in read(d/'final/IN031.tsv'):
  if x['kind']!='formula':continue
  f=x['file'];a=Path('trees/en')/f;b=Path('work/locale')/ed/f
  e,t=body(a.read_text()),body(b.read_text())
  def spacing(s):return [s.count('\n',0,m.start())+1 for m in audit.MATH_SEG.finditer(s)if m[0].startswith(r'\[')and s[m.start()-1]=='\\']
  u,v=spacing(e),spacing(t)
  if not u and not v:continue
  assert sha(a)==x['en_sha256'] and sha(b)==x['edition_sha256']
  a,b=tokens(e,rule,audit.norm),tokens(t,rule,audit.norm)
  diff,_=compare(a,b)
  print(f)
  for j,(xx,yy)in enumerate(diff):
   print(j+1,summary(xx)[:118],'|',summary(yy)[:146])
  bag=lambda s:h('\n'.join(sorted(h(x[0])for x in s)))
  pairs.append([f,','.join(map(str,u)),','.join(map(str,v)),len(a),len(b),bag(a),bag(b),len(diff)])
 if not release:return
 results=(d/'RowReadings.txt').read_text().splitlines()
 table={p.split(' ',1)[0]:p.split(' ',1)[1]for p in results}
 assert set(table)=={x[0]for x in pairs}
 write(d/'ROWSPACING.tsv','file english_starts translation_starts english_count translated_count english_bag translated_bag groups note',[x+[table[x[0]]]for x in pairs])
 for j,(f,*_)in enumerate(pairs,1):add('reader-031-spacing-'+str(j),ed,'display and table row disambiguation',f,'records/'+ed+'/comparison/ROWSPACING.tsv row '+str(j),table[f],kind=review)
if __name__=='__main__':probe(sys.argv[1],'--release'in sys.argv)

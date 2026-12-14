# SPDX-License-Identifier: MIT
"""Bind a later compile-only comment substitution without revising any initial record."""
from in031 import *
def verify(ed):
 d=D/ed/'comparison'
 rr,=[r for r in read(R/'REPAIR.tsv')if r['id']==ed+'-proof-paragraph']
 f=rr['file'];p=Path('work/locale')/ed/f
 x=p.read_text()
 assert x.count(rr['after'])==1
 y=x.replace(rr['after'],rr['before'])
 assert body(y)==body(x)
 assert [(i,a,b)for i,(a,b)in enumerate(zip(y.splitlines(),x.splitlines(),strict=True),1)if a!=b]==[(254,'','%'),(267,'','%')]
 rows=[]
 for r in read(d/'final/IN031.tsv'):
  h0=r['edition_sha256'];h1=sha(Path('work/locale')/ed/r['file'])
  if r['file']!=f:assert h0==h1;continue
  assert h(y)==h0
  k=r['kind'];rx,norm={'formula':(audit.MATH_SEG,audit.norm),'label':(LABEL,labelnorm),'ref':(REF,labelnorm)}[k]
  a=tokens(body(y),rx,norm);b=tokens(body(x),rx,norm)
  assert a==b and len(b)==int(r['edition'])
  bag=h('\n'.join(sorted(h(t[0])for t in a)))
  assert bag==r['edition_bag_sha256']
  rows.append([f,k,h0,h1,len(a),bag,rr['id']])
 target=d/'POST_COMPILE.tsv'
 assert len(rows)==3
 write(target,'file kind original_sha256 current_sha256 occurrences unchanged_bag_sha256 repair_id',rows)
 add('reader-031-compile',ed,'current content identity',f,str(target.relative_to(R))+' '+sha(target),f'Both blank lines at 254 and 267 are now comment-only lines. The comment-stripped bodies, {len(rows)} token streams and all coordinates agree exactly with the signed comparison. Every other source unit still has the signed digest.')
 print(sha(p))
if __name__=='__main__':verify(sys.argv[1])

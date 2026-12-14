# SPDX-License-Identifier: MIT
from concern import *
register='--register'in sys.argv
integrated={r['file']:r for r in ev.read(place/'current/STRUCTURE.tsv')}
notes=(place/'reading.txt').read_text().splitlines()
rows=[]
def check(v,p):
 for n in v.split(','):
  a,b=map(int,(n.split('-')[0],n.split('-')[-1]))
  assert 1<=a<=b<=len(readlines(p)),(p,n)
for i,line in enumerate(notes,1):
 n,a,b,why=line.split(' ',3);assert int(n)==i
 r=idx[i-1];f=r['file'];q=integrated[f]
 check(a,EN/f);check(b,LC/f)
 rows.append((n,f,r['flags'],q['flags'],a,b,why))
 if register:
  ev.add('structure-'+n,ed,'structure review of '+r['flags'],f,'English '+a+', edition '+b+'. '+str(place.relative_to(ev.R))+'/PASSAGES.tsv row '+n,why,kind=ev.review)
base={r['file']for r in idx}
assert len(rows)==len(idx)==len(set(r[-1]for r in rows))
assert not [k for k,r in integrated.items() if r['flags']and k not in base]
ev.write(place/'PASSAGES.tsv','id file input_flags integrated_flags english_lines edition_lines reason',rows)
s=ev.obj(place/'current/SUMMARY.json')
assert not s['missing_import_targets'] and not s['missing_unit'] and not s['unpaired']
assert s['english']==s['edition']==s['metadata']==len(integrated)==722
if register:
 ev.add('structure',ed,'coverage and incoming edges','content','Inventory of 722 pairs and '+str(sum(s['imports'].values()))+' English import occurrences. Median letter ratio '+str(s['median'])+'. '+str(place.relative_to(ev.R))+'/current/STRUCTURE.tsv '+ev.sha(place/'current/STRUCTURE.tsv'),str(len(rows))+' flagged files received passage reviews. '+str(s['files_flagged'])+' retain recorded differences in expression, registered proposals or reference keys. Every English destination is present and indexed.')
print('Covered',len(rows),'files')

# SPDX-License-Identifier: MIT
"""Use localized repair spans, navigation, final log and page gates to select diagnostic views."""
from gates import *
from collections import defaultdict

def select_debug(ed,d,book,sources,flags,records=None):
 if records is None:records=d
 manifest={r['path']:r['sha256'] for r in read(records/'BINDINGS.tsv')}
 starts=[]
 for n,xref,f,h in sources:
  if not starts or starts[-1][1]!=f:starts.append((n,f))
 reps=defaultdict(list)
 for r in read(R/'REPAIR.tsv'):
  if r['edition']==ed:reps[r['file']].append(r['id'])
 changes={x['file']:x['edition_sha256']for x in read(D/ed/'comparison/final/IN031.tsv') if x['kind']=='formula' and x['edition_sha256']!=sha(Path('trees')/ed/x['file'])}
 later=D/ed/'comparison/POST_COMPILE.tsv'
 if later.exists():
  for r in read(later):
   if r['kind']=='formula':
    assert changes[r['file']]==r['original_sha256']
    changes[r['file']]=r['current_sha256']
 trigger=defaultdict(list);paths=[]
 home=Path('work/locale')/ed
 def point(n,reason,what):
  assert 1<=n<=len(book),(n,reason,what)
  if (reason,what) not in trigger[n]:trigger[n].append((reason,what))
 def physical(value):
  hit=book.get_page_numbers(value)
  assert len(hit)==1,(value,hit)
  return hit[0]+1
 aux=obj(records/'NATIVE.json')['pdf'].removesuffix('.pdf')
 job=where(ed,'debug')[1];auxfile=job/(aux+'.aux')
 auxlines=auxfile.read_text()
 for f,h in sorted(changes.items()):
  assert reps[f] and sha(home/f)==h
  keys=','.join(reps[f])
  if f not in manifest:
   paths.append([f,h,keys,'outside reader','','']);continue
  assert manifest[f]==h
  # A table may be a subfile in a section, with no source link of its own.
  # In that case include the host pages and the actual caption destination.
  spans=[(n,starts[j+1][0] if j+1<len(starts) else len(book),'source')for j,(n,current)in enumerate(starts)if f==current]
  if not spans:
   src=(home/f).read_text()
   hostset=set()
   for sibling in (home/f).parent.glob('*.tex'):
    if re.search(r'\\(?:subfile|input)\{'+re.escape(Path(f).stem)+r'(?:\.tex)?\}',sibling.read_text()):
     hostset.add(str(sibling.relative_to(home)))
   spans+=[(n,starts[j+1][0] if j+1<len(starts) else len(book),'host '+current)for j,(n,current)in enumerate(starts)if current in hostset]
   for key in re.findall(r'\\(?:ol)?label\{([^{}]+)\}',src):
    for label in re.findall(r'(?m)^\\newlabel\{[^{}]*'+re.escape(key)+r'\}\{\{[^{}]*\}\{(\d+)\}',auxlines):
     n=physical(label);spans.append((n,n,'label '+key))
  assert spans,('need physical location',f)
  for a,b,how in spans:
   paths.append([f,h,keys,how,a,b])
   for n in range(a,b+1):point(n,'repaired unit',f)
 # Known boundary repairs with live trace messages are useful even if the
 # current text itself did not change. Check both sides of the break.
 text=(records/(aux+'.log')).read_text()
 for code,label in re.findall(r'^OLP-ZH-BOUNDARY (\S+) page=(\d+)',text,re.M):
  n=physical(label)
  for j in (n,n+1):
   if j<=len(book):point(j,'active break reserve',code)
 for n,c,k in flags:point(n,c,str(k))
 # Reader title specialization checked against this final native print.
 if ed=='zh-Hans':point(1,'driver revision','toolchain/TITLE_TESTS.tsv')
 extras=D/ed/'reader'/'EXTRA_DEBUG.tsv'
 if extras.is_file():
  for r in read(extras):point(int(r['page']),r['reason'],r['evidence'])
 prior=D/ed/'reader'/'PRIOR_DEBUG.tsv'
 if prior.is_file():
  before={int(x['page']):x['image_sha256']for x in read(prior)}
  for pg in book:
   if digest(pg.get_pixmap(dpi=72,alpha=False).tobytes('png'))!=before.get(pg.number+1):
    point(pg.number+1,'changed image',prior.relative_to(R).as_posix())
 assert 0<len(trigger)<len(book)
 write(d/'DIAGNOSTIC_UNITS.tsv','unit sha256 repairs localization first last',paths)
 write(d/'DIAGNOSTIC_TRIGGER.tsv','page reason evidence',[(k,a,b)for k in sorted(trigger)for a,b in trigger[k]])
 return sorted(trigger)

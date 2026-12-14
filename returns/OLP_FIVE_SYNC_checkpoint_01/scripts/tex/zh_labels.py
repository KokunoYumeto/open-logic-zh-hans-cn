# SPDX-License-Identifier: MIT
"""Restore math mode at two removed label positions, before either continuing print reads that section."""
from print import *
ed='zh-Hans'
src=Path('work/locale')/ed
section='content/proof-theory/normalization/reductions.tex'
records=[]
for t in ['complete','debug']:
 folder,base,cwd,main,stem=targets(ed,t)
 m=folder/'build-input.tsv'
 old=folder/'title-input.tsv'
 assert not old.exists()
 expected=read(m)
 diff={x['file'] for x in expected if '.git/'not in x['file']and sha(src/x['file'])!=x['sha256']}
 assert diff=={section,'COVERAGE.json'},diff
 before=(base/section).read_text().splitlines()
 after=(src/section).read_text().splitlines()
 for n in (254,267):
  assert not before[n-1].strip() and after[n-1].strip()=='%'
  before[n-1]=after[n-1]
 assert before==after
 text=(folder/'console').read_text(errors='replace')
 lap=text.count("Latexmk: applying rule 'xelatex'")
 assert text.count('./'+section)==lap-1
 progress=int(re.findall(r'^\[(\d+)',text,re.M)[-1])
 assert progress<620
 shutil.copy2(m,old)
 for name in sorted(diff):
  work=base/name;tmp=work.with_suffix('.pending')
  rec=next(x for x in expected if x['file']==name)
  assert sha(work)==rec['sha256']
  shutil.copy2(src/name,tmp);tmp.replace(work)
  rec.update(bytes=str(work.stat().st_size),sha256=sha(work))
 write(m,list(expected[0]),[list(x.values()) for x in expected])
 records.append([t,lap,progress,sha(old),sha(m),sha(base/section)])
write('temp/tex/zh-labels.tsv','target lap progress previous new section',records)
print(records)


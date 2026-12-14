# SPDX-License-Identifier: MIT
"""Bring the two ongoing first-pass work areas to the verified title configuration.

The current pass has consumed the previous driver through the title and into the body.
Atomic replacement keeps an already open file on its old inode. Subsequent processes
open the new bytes. A clean replay can simply launch print.py on the final sources.
"""
from print import *
from zh_sans import modify
ed='zh-Hans'
out=D/ed/'toolchain'
rows=[]
for t in ('complete','debug'):
 folder,base,cwd,main,stem=targets(ed,t)
 assert not (folder/'passes').exists()
 text=(folder/'console').read_text(errors='replace')
 assert text.count("TU/NotoSansCJKSC(0)/m/it' undefined")==1
 page=int(re.findall(r'^\[(\d+)',text,re.M)[-1])
 assert page>60
 manifest=folder/'build-input.tsv';orig=folder/'first-input.tsv'
 rows0=read(manifest)
 q=base/(main+'.tex');p=Path('work/locale')/ed/q.name
 record=next(x for x in rows0 if x['file']==q.name)
 trial=next(x for x in read(out/'TITLE_TESTS.tsv')if x['file']==q.name)
 assert sha(q)==record['sha256']==trial['before']
 assert sha(p)==trial['after'] and modify(q.read_bytes())==p.read_bytes()
 for x in rows0:
  if x['file'] in ('open-logic-debug.tex','open-logic-complete.tex') or '.git/' in x['file']:continue
  assert sha(base/x['file'])==x['sha256']==sha(p.parent/x['file'])
 dir1=out/'trial'/'sans'/t
 shutil.copy2(manifest,orig)
 shutil.copy2(orig,dir1/orig.name)
 y=q.with_suffix('.pending')
 shutil.copy2(p,y)
 y.replace(q)
 assert sha(q)==sha(p)
 record.update(bytes=str(p.stat().st_size),sha256=sha(p))
 for other in read(out/'TITLE_TESTS.tsv'):
  if other['file']==p.name:continue
  u=base/other['file']
  v=p.parent/other['file']
  assert sha(u)==other['before'] and sha(v)==other['after']
  shutil.copy2(v,y)
  y.replace(u)
  next(x for x in rows0 if x['file']==u.name).update(bytes=str(u.stat().st_size),sha256=sha(u))
 write(manifest,list(record),[list(x.values())for x in rows0])
 assert not (folder/'passes').exists()
 rows.append([t,page,sha(orig),sha(manifest),q.name,trial['before'],trial['after']])
write(out/'CHANGED_DRIVERS.tsv','job first_page_seen_at_change first_manifest later_manifest driver first_hash later_hash',rows)
for row in rows:
 t=row[0]
 add('tex-first-driver-'+t,ed,'driver update after the first title page',t,'records/zh-Hans/toolchain/CHANGED_DRIVERS.tsv '+sha(out/'CHANGED_DRIVERS.tsv'),f'The {t} driver read on pass one had the automatic upright shape. After progress through page {row[1]}, atomic replacement made the tested explicit selection available for later passes. All non-driver inputs matched both source inventories.',status='finding')


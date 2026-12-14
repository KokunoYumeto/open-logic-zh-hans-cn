# SPDX-License-Identifier: MIT
"""Create an exact overlay from the mutable edition and verify reconstruction against the entire working inventory."""
from events import *
import shutil,os,re
def tree(root):
 return {p.relative_to(root).as_posix():(p.stat().st_size,sha(p))for p in sorted(root.rglob('*'))if p.is_file()and '.git'not in p.parts and '__pycache__'not in p.parts and not p.name.endswith(('.pyc','.tmp'))}
def reasons(ed):
 a=collections.defaultdict(list)
 for r in read(R/'REPAIR.tsv'):
  if r['edition']==ed:a[r['file']].append(r['reason'])
 for t in (D/ed/'toolchain/STANDALONE_CHANGES.tsv',D/ed/'changes.tsv'):
  if t.is_file():
   for r in read(t):a[r['file']].append(r['reason'])
 if ed=='zh-Hans':
  a['open-logic-layout-preamble.tex'].append('Declare the existing Noto Serif CJK SC face for italic Chinese. Eight comparison renders preserved all page pixels while removing the fallback.')
  a['open-logic-locale.sty'].append('Separate publication provenance from the printed short license by removing the conditional revision suffix adjoining the standalone filename.')
 return a
def delta(ed,tag):
 root=Path('work/locale')/ed;base=Path('trees')/ed
 rel=R/'releases'/ed;repo=rel/'repo';repo.mkdir(parents=True,exist_ok=True)
 left=tree(base);right=tree(root);notes=reasons(ed)
 changes=[];recovered=left.copy()
 for n in sorted(left.keys()|right.keys()):
  if left.get(n)==right.get(n):continue
  action='added' if n not in left else 'deleted' if n not in right else 'modified'
  if n not in notes:raise ValueError('No reason for '+n)
  reason=' '.join(dict.fromkeys(notes[n]))
  changes.append([n,action,left.get(n,(0,''))[1],right.get(n,(0,''))[1],reason])
  if n in right:
   p=repo/n;p.parent.mkdir(parents=True,exist_ok=True)
   shutil.copy2(root/n,p)
   recovered[n]=(p.stat().st_size,sha(p))
  else:del recovered[n]
 assert recovered==right
 assert len(set(r[-1]for r in changes))==len(changes),'duplicate reasons'
 assert set(tree(repo))=={r[0] for r in changes if r[1]!='deleted'}
 filelist=rel/'FILE_LIST.tsv';overlay=rel/'REPO_DELTA.tsv'
 write(filelist,'path bytes sha256',[(n,*right[n])for n in sorted(right)])
 write(overlay,'path change sha256_before sha256_after reason',changes)
 print(ed,len(left),'base',len(right),'current',len(changes),'changes',sha(filelist))
 if tag!='test':
  add('overlay-'+tag,ed,'repository reconstruction '+tag,'releases/'+ed+'/repo',str(len(changes))+' differences. REPO_DELTA.tsv '+sha(overlay)+' and FILE_LIST.tsv '+sha(filelist),str(len(left))+' verified input files with the listed changes reconstruct exactly the '+str(len(right))+' current paths and their bytes in the '+tag+' inventory.')
if __name__=='__main__':delta(*sys.argv[1:])

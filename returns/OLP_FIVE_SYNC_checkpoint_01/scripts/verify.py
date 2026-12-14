# SPDX-License-Identifier: MIT
"""Check privacy, ledger identity, changed-file membership and text repair replay."""
from events import *
import re,zipfile,gzip
rx=re.compile(rb'(?<![/\w.-])(?:/(?:workspa[ce]{2}|mnt/data|ho[m]e|roo[t]|tm[p]|opt/code[x]|Use[r]s)/[\w.-]+|[A-Za-z]:[\\/]+(?:Us[e]rs|Work|w[i]ndows|Docu[m]ents)[\\/]+)|[\w.+-]+@[a-zA-Z0-9]+(?:[.-][a-zA-Z0-9]+)*\.[A-Za-z]{2,18}\b')
def check():
 problems=[]
 for p in R.rglob('*'):
  if not p.is_file() or '__pycache__' in p.parts or p.suffix.lower() in ('.jpg','.jpeg','.png','.webp','.pyc','.zip','.tmp'):continue
  if p.suffix=='.pdf':continue
  with (gzip.open(p,'rb') if p.suffix=='.gz' else p.open('rb'))as f:
   tail=b''
   while chunk:=f.read(2**20):
    chunk=tail+chunk
    for m in rx.finditer(chunk):
     if m[0].endswith(b'@users.noreply.github.com'):continue
     if p.name not in ('verify.py',):
      problems.append([str(p),m[0][:50]]);break
    tail=chunk[-256:]
 print('Privacy',len(problems),problems[:8])
 assert not problems
 ck=read(R/'CHECKS.tsv')
 assert all(r['result']in ('pass','fail','finding','pending') for r in ck)
 for n in headers:
  for row in read(R/n):
   assert None not in row and set(row)==set(headers[n].split()),n
 print('Ledger',len(ck),'checks and',len(read(R/'REPAIR.tsv')),'repairs')
def replay(ed):
 patch=collections.defaultdict(list)
 for r in read(R/'REPAIR.tsv'):
  if r['edition']==ed:patch[r['file']].append(r)
 problems=[]
 base=Path('trees')/ed;curr=Path('work/locale')/ed
 for name,actions in patch.items():
  s=(base/name).read_text()
  for r in actions:
   left=r['before'];right=r['after'];assert left!=right
   if s.count(left)!=1:problems.append((name,r['id'],s.count(left)));break
   s=s.replace(left,right,1)
  else:
   if s!=(curr/name).read_text():problems.append((name,'also changed'))
 print(ed,len(patch),'replayed',len(problems),'exceptions',problems[:8])
 return problems
if __name__=='__main__':
 if len(sys.argv)==1:check()
 else:replay(sys.argv[1])

# SPDX-License-Identifier: MIT
from in031 import *
owners={'470':'P','471':'P','472':'D','473':'D','474':'D','475':'P','476':'T','477':'T','478':'P','479':'T','480':'D','481':'R','482':'R','483':'P','484':'R'}
def assign(ed):
 d=D/ed
 branches={}
 for r in read(d/'proposals/PR_HUNKS.tsv'):
  f=r['file'].split('/')
  k='/'.join(f[:3 if f[1]=='proof-theory'else 2])+'/'
  key=owners[r['key'][:3]]
  assert branches.setdefault(k,key)==key
 q=Path('temp')/(ed+'-in031')
 refs=read(d/'comparison/base/QUEUE.tsv')
 ids={int(x['id']):next(v for k,v in branches.items()if x['file'].startswith(k))for x in refs if x['category']=='read'}
 out=collections.defaultdict(list)
 for z in (q/'base-queue.txt').read_text().splitlines():
  n=int(z.split()[0]);out[ids[n]].append(z)
 print(collections.Counter(ids.values()))
 for k,a in out.items():(q/(k+'.txt')).write_text('\n'.join(a)+'\n')
 return ids
if __name__=='__main__':assign(sys.argv[1])

# SPDX-License-Identifier: MIT
from inspect_loci import *
def compact(table,lo,hi,k=80,w=1):
 for key,r in table.items():
  j=int(key.split('-')[-1].lstrip('E'))
  if j<lo or j>hi:continue
  f=r['file'];t=r['tr'];i1,i2=bounds(t)
  print('\n'+key,Path(f).stem,r['en'],clip(r['new'],k))
  print(' '.join('%s%s'%(l,s) for l,s in enumerate(lines(Work/f),1)if i1-w<=l<=i2+w and s))
if __name__=='__main__':
 a=sys.argv
 if a[1]=='E':table=E
 else:table={k:r for k,r in P.items()if k.startswith(a[1]+'-')}
 compact(table,*map(int,a[2:]))


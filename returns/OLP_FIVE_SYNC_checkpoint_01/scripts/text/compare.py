# SPDX-License-Identifier: MIT
import sys
sys.path.insert(0,'run/scripts/prop')
from inspect_loci import *
def diff(x,y):
 def toks(s):return re.findall(r'\\[A-Za-z]+|[A-Za-z]+|\d+|[^\s]',s)
 a,b=toks(x),toks(y); out=[]
 for op,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
  if op!='equal':out.append(''.join(a[i:j])[:40]+'>'+''.join(b[k:l])[:66])
 return '|'.join(out)
pr,start,end=map(int,sys.argv[1:4])
last=None
for i in range(start,end+1):
 k=str(pr)+'-'+str(i).zfill(2)
 d=P[k]
 f=d['file'];en=d['en'];tr=d['tr'];a,b=bounds(tr)
 if last!=f:print(f[8:-4]);last=f
 print(str(i),en,tr,diff(d['old'],d['new'])[:172])
 for j in range(a-1,b):
  if b-a>10 and 2<=j-a<b-a-2:continue
  print(str(j+1),lines(Work/f)[j].strip()[:135])

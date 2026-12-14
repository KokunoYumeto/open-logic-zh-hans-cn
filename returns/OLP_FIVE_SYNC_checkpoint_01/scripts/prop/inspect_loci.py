# SPDX-License-Identifier: MIT
"""Read selected changes in parallel with the local translation. The general lookup never compares entire manuscripts."""
from loci import *
def show(k,d,left=4,right=3):
 f=d['file'];en=d['en'];tr=d['tr'];e0,e1=bounds(en);t0,t1=bounds(tr)
 print(k,Path(f).stem,en,'~',tr)
 if k.startswith('E'):print(d['pr'],d['ids'][:44])
 if d.get('match')in ('context','offset')or k.startswith('E'):
  print('EN',clip(grab(En/f,en),135))
 print('-',clip(d['old'],180))
 print('+',clip(d['new'],280))
 for j in range(max(1,t0-left),min(len(lines(Work/f)),t1+right)+1):
  print(str(j),lines(Work/f)[j-1])
def entries():
 for file in sorted(Home.glob('Review_*.txt')):
  tag=file.stem[7:]
  for ln,row in enumerate(lines(file),1):
   if not row.strip() or row.startswith('#'):continue
   key,u,v,reason=row.split(' ',3)
   if not tag.startswith('E'):key=tag+'-'+key
   assert key in P or key in E,(file,ln,row)
   d=P.get(key)or E[key];f=d['file'];use=u!='-'
   assert use==(v!='-'),(file,ln,row)
   if not use:u,v=d['en'],d['tr']
   yield [key,f,u,v,reason,use,file.name,ln]
def inspect(emit=False):
 count=collections.Counter();keys=set();seen={};matches=[]
 for key,f,en,tr,why,used,src,n in entries():
  where=src+' '+str(n)+' '+key
  if key in keys and (not used or key not in count):print('conflict',where)
  keys.add(key)
  if not used:continue
  count[key]+=1
  if (f,en,tr)in seen:print('duplicate',where,seen[(f,en,tr)])
  seen[(f,en,tr)]=where
  for loc,root,ref in [(en,En,(P.get(key)or E[key])['en']),(tr,Work,(P.get(key)or E[key])['tr'])]:
   a,b=bounds(loc);x,y=bounds(ref)
   if not re.fullmatch(r'\d+(-\d+)?',loc)or a<1 or b<a or b>len(lines(root/f)):print('invalid',where,loc)
   s=grab(root/f,loc)
   if s.count('$')%2 or s.count('\\[')!=s.count('\\]'):print('math',where,loc,clip(s,95))
   if max(a-y,x-b)>7:print('check',where,loc,'vs',ref)
  matches.append([f,en,tr,key])
 print('adjudications',len(keys),'carries',sum(count.values()),'by source',dict(collections.Counter(k.partition('-')[0]for k in keys if not k.startswith('E'))))
 if emit:write(Home/'LOCI.tsv','file en_lines zh_lines key',matches)
if __name__=='__main__':
 if '--inspect'in sys.argv:inspect('--emit'in sys.argv)
 else:
  pr=sys.argv[1];table=E if pr=='E'else P
  lo,hi=map(int,sys.argv[2:4])
  for k,v in table.items():
   if pr=='E'and lo<=int(k[1:])<=hi or k.startswith(pr+'-')and lo<=int(k[4:])<=hi:show(k,v,*map(int,sys.argv[4:]))


# SPDX-License-Identifier: MIT
"""Index anchors for the final-tree decisions. Review uncertain cases against the three named source sets."""
from inspect_loci import *
C=collections.defaultdict(list); L=collections.defaultdict(list)
for tag,table in [('A',A),('P',P),('E',E)]:
 for k,d in table.items():C[d['file']].append(k)
for key,f,en,z,r,used,src,ln in entries():
 if used:L[key].append((en,z,r))
def owner(f):
 block=f.split('/')[1]if f.startswith('content/')else''
 if block in ('model-theory','incompleteness','set-theory'):return'T'
 if block in ('first-order-logic','sets-functions-relations','propositional-logic','normal-modal-logic'):return'D'
 return'P'
def mark_text(f,s,base=Work):
 if not s.strip() or not(base/f).is_file():return[]
 def pick(piece):
  txt=raw(base/f);needle=piece.strip()
  if needle and txt.count(needle)==1:
   a=txt.index(needle);lo=1+txt[:a].count('\n')
   return span(lo,lo+needle.count('\n'))
  candidates=[x.strip()for x in needle.splitlines()if len(x.strip())>5 and txt.count(x.strip())==1]
  if not candidates:return''
  return span(*[1+txt[:txt.index(x)].count('\n')for x in(candidates[0],candidates[-1])])
 return [x for x in map(pick,s.split('[... edit ...]'))if x]
skip=set('a an the either of in for to case at and all not if that ifs we it be there two one by had is in this file its with on it notes proof premise theorem english turkish french chinese already each no or each original for the change as and no from in line local in text if row labels proof have all theorem it explicitly includes is that his once same there now applies reasoning argument fixed existing source language'.split())
def words(s):
 vals=[v.rstrip('s')for v in re.findall(r'[a-z_]{3,}',s.lower())if v not in skip]
 return set(vals)
def dist(a,b):
 x,y=bounds(a);u,v=bounds(b);return max(0,u-y,x-v)
@functools.cache
def allwords(key):
 x=(P|E|A)[key]
 return words(x['new']+' '+x['old']+' '+' '.join(r for e,z,r in L[key]))
def locate(i,row):
 f,old,new,reason,status=[row[k]for k in ('path','old','new','evidence','status')]
 direct=mark_text(f,new)
 alt=mark_text(f,new,Base)if not direct else[]
 loc=direct or [project(f,x,Base,Work)for x in alt]
 up=row['change_id'].startswith('U:')
 lex=words(reason)
 def cand(k):
  d=(P|E|A)[k]
  ranges=[z for e,z,r in L[k]]or[d['tr']]
  dd=min([dist(ro,zz)for ro in loc for zz in ranges]+[5000])
  count=len(allwords(k)&lex)
  return (dd,count)
 sels=sorted([(k,*cand(k))for k in C[f]if k in A or L[k]],key=lambda x:(x[1]>1,min(x[1],3),-x[2],x[1],x[0]in A))
 key='';judged=''
 if sels:
  k,d,c=sels[0]
  if d<=1 or c>0:key=k
  if d==0:judged='span'
  if d<=2 and c>=1:judged='span-word'
  if len(sels)==1 and (d<=4 or c>=1):judged='single'
  if c>=2 and (len(sels)<2 or sels[1][2]<c):judged='word'
 if up and i!=1 and not judged:judged='earlier'
 if status=='English wording only' and not judged:judged='language'
 if not any(L[k]or k in P for k in C[f])and not judged:judged='only-A'
 if judged in ('earlier','language','only-A') and key not in A:key=''
 return loc,key,judged,sels
def override():
 out={}
 for name in sorted(Home.glob('Outcome*.txt')):
  for n,row in enumerate(lines(name),1):
   if not row or row.startswith('#'):continue
   start,k,*why=row.split(' ',2)
   for val in start.split(','):
    assert val.isdigit()and int(val)not in out,(row,name,n)
    out[int(val)]=(k,''.join(why))
 return out
def emit_index():
 out=[];counts=collections.Counter(); docs=collections.defaultdict(list);answer=override()
 for i,row in enumerate(syn,1):
  f=row['path'];w=owner(f);loc,key,judged,sels=locate(i,row)
  counts[(w,judged)]+=1
  ok=bool(judged)
  choices=' '.join(s[0]for s in sels[:6])
  opts=[k for k in C[f] if k in E and not L[k] and all(dist((P|E|A)[k]['tr'],z)<10 for z in loc[:1])]
  l=sels[:6]
  if not ok or (judged in ('word','span','single')and row['status']=='already so'): 
   docs[w].append(str(i)+' '+Path(f).stem+' '+','.join(loc)+' '+key+' '+clip(row['evidence'],150)+'\n '+' '.join(f"{s[0]}:{(E|P|A)[s[0]]['tr']}" for s in l)+' '+','.join(opts[:7]))
  out.append([i,w,f,row['status'],','.join(loc),judged,key,choices])
 write(Tmp/'sync.tsv','n reviewer file status targets method candidate possible',out)
 for w,records in docs.items():
  (Tmp/('sync'+w+'.txt')).write_text('\n'.join(records)+'\n')
  print(w,len(records))
 print(counts)
if __name__=='__main__':emit_index()

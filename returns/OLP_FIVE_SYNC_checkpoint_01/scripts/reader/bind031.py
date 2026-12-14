# SPDX-License-Identifier: MIT
"""Resolve all nonidentical comparison groups at their current file and occurrence."""
from queue031 import *
def notes(d,q,phase):
 v={};groups=[]
 files=sorted(d.glob('?.txt'))+[d/'Focused.txt'] if phase=='base'else[d/'Revised.txt']
 for f in files:
  if not f.exists():continue
  for line,row in enumerate(f.read_text().splitlines(),1):
   if not row.strip()or row.startswith('#'):continue
   key,msg=row.split(' ',1)
   fixed=msg.startswith('fixed ')
   if fixed:msg=msg[6:]
   ids=[int(n)for n in key.split(',')]
   if not msg.strip():raise ValueError(row)
   for n in ids:
    z=q[n-1];assert n not in v and (phase!='base'or f.stem=='Focused'or z['category']=='read'),(line,f,row)
    v[n]=('repair'if fixed else 'reading',f.name+' '+str(line),msg)
   files=sorted(set(q[n-1]['file']for n in ids))
   for prop in re.findall(r'\b(?:4[78]\d-\d{2,3}|E\d+)\b',msg):
    assert (g.P|g.E)[prop]['file']in files,(prop,files,row)
   groups.append((f.stem,line,key,msg,files))
 return v,groups
def columns(d,ed,phase):
 q=read(d/phase/'QUEUE.tsv')
 z=read(d/phase/'GAPS.tsv');src=obj(Path('temp')/(ed+'-in031')/(phase+'.json'))
 assert len(q)==len(z)==len(src)
 assert not read(d/phase/'RESIDUE.tsv')
 for i,(a,b,x)in enumerate(zip(q,z,src),1):assert a['file']==b['file']==x['file'] and a['id']==b['id']==str(i)==str(x['i'])
 return q,z,src
def maps(ed,release=False):
 d=D/ed/'comparison'
 base,z,s=columns(d,ed,'base');final,u,t=columns(d,ed,'final')
 v,groups=notes(d,base,'base')
 nz,extra=notes(d,final,'final')
 repairs=defaultdict(list)
 for r in read(R/'REPAIR.tsv'):
  if r['edition']==ed:repairs[r['file']].append(r['id'])
 def key(x):return tuple(x[c]for c in ('file','kind','en_bag_sha256','edition_bag_sha256'))
 a=defaultdict(list);b=defaultdict(list)
 for j,y in enumerate(z,1):a[key(y)].append(j)
 for j,y in enumerate(u,1):b[key(y)].append(j)
 linked={};rev={}
 for k,oldset in a.items():
  newset=b.get(k,[])
  def dist(i,j):
   aa,bb=base[i-1],final[j-1]
   return abs(g.bounds(aa['english'])[0]-g.bounds(bb['english'])[0])*4 + abs(g.bounds(aa['translation'])[0]-g.bounds(bb['translation'])[0])
  for _,i,j in sorted((dist(i,j),i,j)for i in oldset for j in newset):
   if i not in linked and j not in rev:linked[i]=j;rev[j]=i
 vout=[];cur=[];pool={};changes=[]
 for i,r in enumerate(base,1):
  f=r['file'];j=linked.get(i);record=repairs[f]
  if i in v:
   result=v[i]
   if result[0]=='repair':assert record,(r,v[i])
  elif r['category']=='layout':
   xx,yy=[''.join(norm(x[0])for x in s[i-1][k])for k in ('en','ed')]
   assert xx==yy
   result=('arrangement','ordered token signature',h(xx))
  elif r['category']=='signed':
   k=r['related'];loc=(f,r['kind'],k)
   if loc not in pool:
    (pool[loc],)=[(left.copy(),right.copy())for prop,span,left,right in key_match(ed)[f,r['kind']] if prop==k]
   for field,counts in zip(('en','ed'),pool[loc]):
    use=Counter(x[0] for x in s[i-1][field])
    assert use<=counts,(i,r,use-counts)
    counts.subtract(use)
   result=('proposal','PR_HUNKS.tsv',k)
  else:raise ValueError(r)
  if not j:
   assert record,(i,r)
   changes.append(i)
  vout.append([i,f,r['kind'],r['english'],r['translation'],*result,j or '',','.join(record)])
 for j,r in enumerate(final,1):
  i=rev.get(j);f=r['file']
  if i:
   assert j not in nz
   result=vout[i-1][5:8]
  else:
   assert repairs[f],r
   if j in nz:result=nz[j]
   else:
    x=t[j-1]
    print(j,Path(f).stem,r['english'],r['translation'],r['category'],r['related'],summary(x['en'])[:80],'|',summary(x['ed'])[:115])
    continue
  cur.append([j,f,r['kind'],r['english'],r['translation'],*result,i or '',','.join(repairs[f])])
 print('readings',len(groups),'base',Counter(x[5]for x in vout),'translated signatures matched',len(rev),'new',len(final)-len(rev),'transformed',len(changes),'open',len(final)-len(cur))
 def output():
  write(d/'INITIAL.tsv','id file kind english localized basis evidence assessment final_id file_repairs',vout)
  write(d/'RESOLUTION.tsv','id file kind english localized basis evidence assessment initial_id file_repairs',cur)
 if not release:return
 assert len(cur)==len(final)
 for r in read(d/'final/IN031.tsv'):
  assert r['edition_sha256']==sha(Path('work/locale')/ed/r['file'])
  assert r['en_sha256']==sha(Path('trees/en')/r['file'])
 output()
 path=d.relative_to(R).as_posix()
 for phase,work in [('base',groups),('final',extra)]:
  for name,line,ids,msg,files in work:
   add('reader-031-'+phase+'-'+name+'-'+str(line),ed,'in_031 local reading',', '.join(files),f'{path}/{phase}/GAPS.tsv groups {ids}, {name}.txt line {line}',msg,kind=review)
 for phase,rs in [('base',vout),('final',cur)]:
  x=obj(d/phase/'TOTALS.json')
  for name,word in [('formula','mathematical expressions'),('label','definitions of cross-reference anchors'),('ref','cross-reference instructions')]:
   en,lo=[x['objects'][name+' '+z]for z in ('en',ed)];files=x['groups'][name+' mismatch'];reordered=x['groups'].get(name+' reordered',0)
   case_count=sum(r[2]==name for r in rs)
   result='INITIAL.tsv'if phase=='base'else 'RESOLUTION.tsv'
   add(f'reader-031-{phase}-{name}',ed,'in_031 '+name+' comparison',phase+' content tree',path+'/'+phase+'/IN031.tsv '+sha(d/phase/'IN031.tsv')+', '+result+' '+sha(d/result),f'Across {x["files"]} files, {en} English and {lo} local {word} produced {case_count} unmatched groups in {files} units, all traced. A further {reordered} units changed order alone.')
 add('reader-031-final-crosswalk',ed,'in_031 occurrence reconciliation',ed+' edition',path+'/RESOLUTION.tsv '+sha(d/'RESOLUTION.tsv'),f'The {len(cur)} remaining groups consist of {len(rev)} one-to-one matches by file, class and both occurrence bags and {len(cur)-len(rev)} fresh readings. The {len(changes)} initial groups without such a match all occur in recorded repairs.')
 print('passed',ed,len(cur),sha(d/'RESOLUTION.tsv'))
if __name__=='__main__':maps(sys.argv[1],'--release'in sys.argv)

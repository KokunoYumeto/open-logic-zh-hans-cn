# SPDX-License-Identifier: MIT
"""Verify the serial and net edition change maps. Refresh coordinates on the integrated working copy."""
import csv,sys,hashlib,collections
from pathlib import Path
import eh_link as L
ed=L.ed
dest=Path('run/ENGLISH_HUNKS_'+ed+'.tsv')
net=L.OUT/'CUMULATIVE.tsv'
def read_reasons(source):
 with source.open() as fh:
  rows=list(csv.DictReader(fh,delimiter='\t'))
 for r,h in zip(rows,L.commits,strict=True):
  assert int(r['id'])==h.id and (r['commit'],r['file'],r['hunk'])==(h.commit,h.f,h.header)
 return {int(r['id']):(r['result'],r['reason']) for r in rows}
def save(path,header,rows):
 with path.open('w',encoding='utf-8',newline='') as fh:
  w=csv.writer(fh,delimiter='\t',lineterminator='\n')
  w.writerow(header.split());w.writerows(rows)
def location(h):
 a,b=L.span(h);p=L.LC/L.mfile(h.f);m=L.readlines(p)
 if not (140<=h.id<=146 or h.id>=547 or a==1 and b<=4):
  a,b=max(1,a-2),min(len(m),b+2)
 assert 1<=a<=b<=len(m),(h.id,a,b)
 return a,b
def interval(lo,hi):return f'{lo}-{hi}' if lo!=hi else str(lo)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(reasons):
 mapped,LUT=L.attach()
 assert len(reasons)==len(L.commits)==551 and len(LUT)==len(L.cumulative)==540
 assert len(set(s for r,s in reasons.values()))==551
 assert len({h.commit for h in L.commits})==35
 assert set(i for i in reasons if i not in mapped)=={1,2,3,5,80,111,113,174,260,548,549}
 rows=[];crows=[];info={};points={}
 for h in L.commits:
  e=L.EN/h.f;m=L.LC/L.mfile(h.f)
  x,y=L.after(h);a,b=location(h)
  assert 1<=x<=y<=len(L.readlines(e))
  if h.id in mapped:
   c=mapped[h.id]
   assert c.f==h.f and c.added==h.added
  r,s=reasons[h.id]
  assert r in ('renders','does not reach translation','repaired') and s
  if r=='repaired':
   orig=(Path('trees')/ed)/L.mfile(h.f)
   if orig.exists():assert sha(orig)!=sha(m),h.id
  if h.f.startswith('bib/'):assert e.read_text()==m.read_text()
  points[h.id]=[h.f,interval(x,y),L.mfile(h.f),interval(a,b),r,s]
  rows.append([h.id,h.commit,h.f,h.header,interval(x,y),L.mfile(h.f),interval(a,b),r,s,mapped[h.id].id if h.id in mapped else ''])
  if h.f not in info:info[h.f]=[h.f,sha(e),L.mfile(h.f),sha(m)]
 for c in L.cumulative:
  h=LUT[c.id]
  f,xy,m,ab,r,s=points[h.id]
  crows.append([c.id,c.commit,c.f,c.header,interval(*c.changed),h.id,h.commit,m,ab,r,s])
 save(dest,'id commit file hunk English_lines edition_file edition_lines result reason cumulative_id',rows)
 save(net,'id span file hunk English_lines serial_id commit edition_file edition_lines result reason',crows)
 save(L.OUT/'PASSAGE_FILES.tsv','file English_SHA256 edition_file edition_SHA256',sorted(info.values()))
 print('Serial',len(rows),collections.Counter(x[7] for x in rows))
 print('Net',len(crows),collections.Counter(x[9] for x in crows))
 print('Source pairs',len(info))
if __name__=='__main__':
 z={}
 for p in sorted(L.OUT.glob('notes*.txt')):
  for line in p.read_text().splitlines():
   if not line.strip():continue
   k,v=line.split(' ',1);k=int(k)
   assert k not in z,k
   t='renders'
   if v.startswith('+ '):t='repaired';v=v[2:]
   elif v.startswith('- '):t='does not reach translation';v=v[2:]
   z[k]=(t,v)
 print(len(z),'reviewed. First remaining',sorted(set(range(1,552))-set(z))[:12])
 if len(z)==551:write(z)

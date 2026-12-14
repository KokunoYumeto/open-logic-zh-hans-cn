# SPDX-License-Identifier: MIT
"""Build the four-column register and independently reproducible line-based sidecar."""
from residual import *
from io import StringIO
REG='PROPOSED_CORRECTIONS_CARRIED.tsv'
OUT=Work/REG
headers4=['file and line','the English at a699128f',"the edition's rendering",'the proposal']
SOURCES=collections.Counter(s for d in E.values() for s in d['ids'].split(', '))
def public(k):
 if k in P:return '#'+k[:3]
 u=[x for x in E[k]['ids'].split(', ') if SOURCES[x]==1]
 assert u,k
 return next((x for x in u if not x.startswith(('unmarked-','TR-CARRIED-'))),u[0])
def flatten(s):
 return ' '.join(s.strip().splitlines()).replace('\t',' ')
def cite(f,en,zh):return f+':'+zh+' (a699128f '+en+')'
def quote(path,loc):
 a,b=bounds(loc)
 assert 1<=a<=b<=len(lines(path)),(path,loc)
 text=grab(path,loc)
 assert text.strip() and text.count('$')%2==0 and text.count('\\[')==text.count('\\]'),(path,loc)
 return flatten(text)
def sha256(path):return sha(path)
def materialize():
 cases=list(entries())
 assert set(P)=={k for k,*_ in cases if k in P}
 assert len({k for k,*_ in cases if k in P})==sum(1 for unused in P)
 use=sorted([row for row in cases if row[5]],key=lambda row:(row[1],bounds(row[3]),bounds(row[2]),row[0]))
 reg=[];trace=[];links={};mapped=collections.defaultdict(list);dig={}
 for j,(k,f,en,tr,why,used,src,n)in enumerate(use,2):
  q=quote(En/f,en);t=quote(Work/f,tr)
  if f not in dig:dig[f]=sha256(En/f),sha256(Work/f)
  assert (f,en,tr) not in links,(f,en,tr)
  links[f,en,tr]=j;mapped[k].append(j)
  reg.append([cite(f,en,tr),q,t,public(k)])
  trace.append([j,f,en,tr,k,public(k),src,n,*dig[f],digest(q),digest(t),why])
 assert len(set(map(tuple,reg)))==len(reg)
 prs=[]
 for k,f,en,tr,why,used,src,n in cases:
  if k not in P:continue
  j=links.get((f,en,tr),'')if used else''
  prs.append([k,public(k),heads[int(k[:3])-470]['head'],f,en,tr,j,src,n,why])
 return reg,trace,mapped,prs
def as_bytes(header,rows):
 stream=StringIO(newline='')
 writer=csv.writer(stream,delimiter='\t',lineterminator='\n')
 writer.writerow(header if isinstance(header,list)else header.split());writer.writerows(rows)
 return stream.getvalue().encode()
def publish(path,header,rows,check):
 if check:
  assert path.read_bytes()==as_bytes(header,rows),path
 else:write(path,header,rows)
def build(check=False):
 reg,trace,mapped,prs=materialize()
 publish(OUT,headers4,reg,check)
 publish(Home/'CARRIED_EDITS.tsv','register_line file en_lines zh_lines key proposal reading input_line en_file_sha256 zh_file_sha256 english_sha256 rendering_sha256 reason',trace,check)
 publish(Home/'PR_DISPOSITIONS.tsv','key proposal head file en_lines zh_lines register_line reading input_line reason',prs,check)
 publish(Home/'LOCI.tsv','file en_lines zh_lines key',[t[1:5]for t in trace],check)
 head=[[x['pr'],x['head'],x['state'],sha(PR/('PR_'+x['pr'][1:]+'.diff')),sum(k.startswith(x['pr'][1:]+'-')for k in P),sum(1 for r in reg if r[-1]==x['pr'])]for x in heads]
 publish(Home/'SOURCES.tsv','proposal head state diff_sha256 hunks edits',head,check)
 assert len(read(OUT))==len(reg)
 print(ed,len(reg),'edits',len(set(t[1]for t in trace)),'files',len(P),'PR hunks',len(E),'errata',sum(k in E for k in mapped),'direct errata',sha(OUT))
 return trace,mapped,prs
if __name__=='__main__':build('--verify'in sys.argv)


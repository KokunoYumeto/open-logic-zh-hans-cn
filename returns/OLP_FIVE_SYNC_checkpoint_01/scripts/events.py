# SPDX-License-Identifier: MIT
"""All paths below are relative to the common production directory."""
from pathlib import Path
import csv,json,sys,hashlib,collections,fcntl,datetime,os
csv.field_size_limit(16*1024**2)
R=Path('run')
D=R/'records'
def sha(p):
 with Path(p).open('rb')as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):
 with Path(p).open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f,delimiter='\t'))
def obj(p):return json.loads(Path(p).read_text(encoding='utf8'))
def write(p,keys,rows):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
 t=p.with_name(p.name+str(os.getpid())+'.tmp')
 with t.open('w',encoding='utf8',newline='')as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(keys.split() if isinstance(keys,str)else keys);w.writerows(rows)
 t.replace(p)
def save(p,x):
 Path(p).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
auto='computation or formal certificate';review='targeted proof check';carry='used and rechecked in this run'
who='GPT-6 Astra, ChatGPT Pro mode, OLP_FIVE_SYNC'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
headers={'CHECKS.tsv':'id edition check target result evidence reason','CHECK_EVENTS.tsv':'statement_id date who type outcome','REPAIR.tsv':'id edition file english_location edition_location case english before after reason','ENGLISH_FINDINGS.tsv':'id edition file line english defect correction proposal reason','MODEL_MENTIONS.tsv':'edition file text'}
for n,header in headers.items():
 if not(R/n).exists():write(R/n,header,[])
def append(p,row):
 with Path(p).open('a',encoding='utf8',newline='')as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerow(row)
def decision(topic,detail):
 with (R/'OPEN_DECISIONS.md').open('a')as f:f.write('\n## '+topic+'\n\n'+detail.strip()+'\n')
def idx():return {r['id']:tuple(r.values()) for r in read(R/'CHECKS.tsv')}
old=idx()
def add(i,ed,check,target,evidence,why,status='pass',kind=auto):
 key='five-'+ed+'-'+str(i)
 row=(key,ed,check,str(target),status,str(evidence),why)
 assert all(str(x).strip()for x in row) and status in ('pass','fail','pending','finding')
 assert kind in (auto,review,carry,'independent re-proof','carried as background without fault found') or kind.startswith('refuted')
 if key in old:
  assert old[key]==row,(old[key],row)
  return key
 with (R/'CHECKS.tsv').open('a')as f:
  fcntl.flock(f,fcntl.LOCK_EX)
  csv.writer(f,delimiter='\t',lineterminator='\n').writerow(row)
  f.flush()
  append(R/'CHECK_EVENTS.tsv',(key,now(),who,kind,status))
 old[key]=row
 return key
if __name__=='__main__':
 ck=read(R/'CHECKS.tsv');ev=read(R/'CHECK_EVENTS.tsv')
 for a,b in zip(ck,ev,strict=True):assert a['id']==b['statement_id']and a['result']==b['outcome'] and b['who']==who
 assert len(old)==len(ck)
 print(len(ck),collections.Counter(x['result'] for x in ck))


# SPDX-License-Identifier: MIT
from pathlib import Path
import csv,re,hashlib,datetime
p=Path('upload')
s=next(p.glob('22_*.md')).read_text()
rows=[]
for name,b,h in re.findall(r'\| `([^`]+\.zip)` \| ([0-9,]+) \| `([a-f0-9]{64})`',s.split('## The attachments')[1].split('## The inputs')[0]):
 files=sorted(p.glob(name[:-4]+'*.zip'))
 f=files[-1] if name.startswith('OLP_GEMINI_CONT') and '('not in files[-1].name and len(files)==1 else max(files,key=lambda a:a.stat().st_mtime_ns)
 with f.open('rb')as r:g=hashlib.file_digest(r,'sha256').hexdigest()
 assert f.stat().st_size==int(b.replace(',','')) and h==g,f
 rows.append([name,f.name,f.stat().st_size,h,'pass'])
assert len(rows)==10
with open('run/records/INPUTS.tsv','w') as f:
 w=csv.writer(f,delimiter='\t');w.writerow('archive attached_name bytes sha256 result'.split());w.writerows(rows)
print(len(rows),'verified input archives, no repository opened')

# SPDX-License-Identifier: MIT
"""Bind the two histories separately and check their joint coordinates."""
from pathlib import Path
import sys,shutil
sys.path.insert(0,'run/scripts')
from events import *
ed=sys.argv[1]
serial=R/f'ENGLISH_HUNKS_{ed}.tsv'
dest=R/'releases'/ed
pairs=read(D/ed/'hunks/PASSAGE_FILES.tsv')
for r in pairs:
 assert sha(Path('trees/en')/r['file'])==r['English_SHA256']
 assert sha(Path('work/locale')/ed/r['edition_file'])==r['edition_SHA256']
data={x['id']:x for x in read(serial)}
net=read(D/ed/'hunks/CUMULATIVE.tsv')
assert len(data)==551 and len(net)==540
def refresh(key,ed,check,target,evidence,why,kind):
 prior=old.get('five-'+ed+'-'+key)
 if prior and prior[5]!=evidence:
  check='Updated coordinates for '+key
  why='The new CJK font hook shifts the driver range. '+why
  key+='-coordinates-'+hashlib.sha256(evidence.encode()).hexdigest()[:10]
 add(key,ed,check,target,evidence,why,kind=kind)
for k,r in data.items():
 refresh('serial-'+k,ed,'English change '+k+' '+r['result'],r['file'],r['commit']+' '+r['hunk']+' maps to accepted lines '+r['English_lines']+' and '+r['edition_file']+' lines '+r['edition_lines'],r['reason'],kind=review)
for r in net:
 k=r['id'];j=r['serial_id'];s=data[j]
 assert s['cumulative_id']==k and all(s[f]==r[f]for f in ('file','edition_file','reason','result','commit','edition_lines'))
 refresh('net-'+k,ed,'Cumulative English hunk '+k,r['file'],r['span']+' '+r['hunk']+' lines '+r['English_lines']+' with serial hunk '+j+' at '+r['commit']+', '+r['edition_file']+' lines '+r['edition_lines'],'Net change '+k+' retains the reading of change '+j+'. '+r['reason'],kind=carry)
shutil.copyfile(serial,dest/serial.name)
print(len(pairs),'file pairs,',len(data),'serial and',len(net),'cumulative')

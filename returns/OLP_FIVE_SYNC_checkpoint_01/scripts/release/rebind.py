# SPDX-License-Identifier: MIT
from zh import *
register='supplement80-source/UNITS.jsonl'
records=[json.loads(l)for l in (w/register).read_text().splitlines()]
updates=[]
for x in records:
 h=sha(w/x['path']).upper()
 if h!=x['target_sha256']:updates.append(x['path'])
 x['target_sha256']=h
(w/register).write_text(''.join(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n' for x in records))
inv=w/'supplement80-source/SOURCE_INVENTORY.json'
tab=obj(inv)
for r in tab:
 f=inv.parent/r['path']
 r.update(bytes=f.stat().st_size,sha256=sha(f).upper())
save(inv,tab)
rows=read(d/'UNIT_PINS.tsv')
for x in rows:x['current_file']=sha(w/x['path']).upper()
write(d/'UNIT_PINS.tsv',list(rows[0]),[x.values() for x in rows])
add('rebind-'+sys.argv[1],ed,'Index after display repair',register,'UNIT_PINS.tsv '+sha(d/'UNIT_PINS.tsv')+', SOURCE_INVENTORY.json '+sha(inv),'The two aligned comment lines in the normalization display affect the target digest. The working and supplemental indexes track that file without changing any locator.')
decision('Proof label line endings','The first complete pass stopped at reductions.tex line 254. Removing two unmatched labels left empty paragraphs inside a display. Keep both lines as comments at 254 and 267 and rebind coverage, the historical hash index and the passage metadata before validating new builds.')
print('Updated',updates)

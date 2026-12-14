# SPDX-License-Identifier: MIT
"""Reconcile the current source index separately from retained masters and overlay files."""
from zh import *
def digest(p):return sha(p).upper()
def index_unit(x,e,t):
 s=e.read_text(encoding='utf-8-sig')
 ident=re.search(r'(?m)^\s*(\\olfileid(?:\[[^]]*\])?(?:\{[^}]*\}){3})',s)
 x.update(source_sha256=digest(e),target_sha256=digest(t),bytes=e.stat().st_size,lines=len(s.splitlines()),word_like_runs=len(re.findall(r'\w+',s)),olfileid=ident[1] if ident else '')
sub='supplement80-source/'
def out(f,doc,why):
 put(sub+f,doc if isinstance(doc,str) else json.dumps(doc,ensure_ascii=False,indent=2)+'\n',why)
a=b/sub;z=w/sub
pins=[json.loads(l)for l in (a/'UNITS.jsonl').read_text().splitlines()]
status={x['path']:x for x in read(w/'STATUS.tsv')}
assert len(pins)==len(set(r['path'] for r in pins))==len(status)==722
rows=[]
for x in pins:
 f=x['path'];r=status[f]
 old=x['target_sha256']
 index_unit(x,en/f,w/f)
 assert x['source_sha256'].lower()==r['english_sha256'] and x['target_sha256'].lower()==r['translation_sha256']
 rows.append([x['unit'],f,old,digest(b/f),x['target_sha256'],x['source_sha256']])
write(d/'UNIT_PINS.tsv','unit path inherited_target base_file current_file accepted_source',rows)
out('UNITS.jsonl',''.join(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n' for x in pins),'Pair every active Chinese source hash with the same file in the accepted English. Keep the original unit keys and former split indicator for the legacy import map.')
hist=obj(a/'supplement/units.json');u={}
for x in hist:
 f=x['path'];t=z/x['target_path']
 index_unit(x,z/'work'/f,t)
 x.update(target_bytes=t.stat().st_size,source_sha256_actual=x['source_sha256'])
 u[f]=x
assert len(u)==80
out('supplement/units.json',hist,'Bind the independent supplement index to its own eighty archived English and Chinese masters in the retained work tree.')
patch=obj(a/'supplement/repairs.json')
for x in patch['replacements']:
 for key in ['source_sha256','target_sha256']:x[key]=u[x['path']][key]
out('supplement/repairs.json',patch,'Bind the active historical replacement preconditions to the retained masters used by prepare.py. Leave withdrawn decisions in the dated record.')
overlay=obj(a/'supplement/overlay.json')
for x in overlay['units']:
 x.update(source_sha256=digest(z/x['source_path']),overlay_sha256=digest(z/'supplement'/x['overlay_path']))
 assert x['source_sha256']==u[x['overlay_path']]['target_sha256']
out('supplement/overlay.json',overlay,'Distinguish each historical Chinese source from its typeset overlay and verify both against files in this subdirectory.')
out('README.md',"""# 早期补充读本资料 / Former supplement

现行版使用仓库根目录的主文件与全部 722 个单元。下文说明早期分卷版，旧版的 supplement/reader.tex 未随此资料保留。请按根目录的 BUILD.md 编译现行版。

UNITS.jsonl 的 path 以本仓库根目录为基准，源文件与译文的散列值分别对应现行英文与中文。原来的编号、顺序和 rendered_in_complete 字段说明当年 642 与 80 个单元的分卷方式。两卷的内容现已合并。supplement/units.json 则独立记录本目录 work 中保存的旧文件。

Use BUILD.md at the repository root for the current book. The earlier split edition described below survives here in part. Its historical driver supplement/reader.tex was absent from the retained sources. SOURCE_INVENTORY.json covers every regular file here except itself.

For UNITS.jsonl resolve path in the current English and Chinese repositories. The source and target hashes correspond to the current files, as in STATUS.tsv. Unit IDs, order and rendered_in_complete describe the former division of 642 and 80 units for prepare.py. The separate supplement/units.json indexes the archived work tree here. Its overlay records distinguish the archived Chinese masters from the copies in supplement/content. Both unit lists count source bytes on disk, logical source lines and runs of Unicode word characters.

---

"""+(a/'README.md').read_text(),'Explain both hash namespaces, the original volume split and the missing historical driver. Refer current builders to the single-volume instructions.')
def inventory(z):
 return [dict(path=p.relative_to(z).as_posix(),bytes=p.stat().st_size,sha256=digest(p))for p in sorted(z.rglob('*'))if p.is_file()and p!=z/'SOURCE_INVENTORY.json']
old={x['path']:x for x in obj(a/'SOURCE_INVENTORY.json')};new=inventory(z)
paths=set(x['path']for x in new)
assert set(old)-paths=={'supplement/reader.tex'}
out('SOURCE_INVENTORY.json',new,'Count and hash the files actually retained. Remove the dangling inventory entry for the historical reader driver.')
assert obj(z/'SOURCE_INVENTORY.json')==inventory(z)
current=[json.loads(l) for l in (z/'UNITS.jsonl').read_text().splitlines()]
assert all(r['target_sha256']==digest(w/r['path'])and r['source_sha256']==digest(en/r['path']) for r in current)
count=sum(r[2]!=r[3] for r in rows)
n=sum(x['sha256']!=digest(a/f) for f,x in old.items() if (a/f).is_file())
print('Prior index vs base',count,'prior inventory vs archived bytes',n,'final entries',len(new))
add('unit-hashes',ed,'active and historical source indexes',sub+'UNITS.jsonl',f"{count} inherited targets differ from the present base if resolved from its root. UNIT_PINS.tsv "+sha(d/'UNIT_PINS.tsv'),'All 722 current file pairs match the regenerated status table. The earlier split and Chinese unit names are still usable by the supplemental mapper.')
add('archive-pins',ed,'historical archive inventory',sub+'SOURCE_INVENTORY.json',f'{n} divergent hashes at existing paths and one missing path before repair. {len(new)} entries after repair, index '+sha(z/'SOURCE_INVENTORY.json'),'The recorded reader driver is absent in the base. Every file actually held in the retained collection except the self-referential index has a verified path, size and digest.')
note('PROPOSED_CORRECTIONS_CARRIED.tsv','Identify the exact English and Chinese passages for each carried edit and its PR or errata identifier.')

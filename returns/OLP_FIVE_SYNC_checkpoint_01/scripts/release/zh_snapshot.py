# SPDX-License-Identifier: MIT
from zh import *
import asset_gate as a
archived='edition/previous-drivers/supplement80-source/supplement/reader.tex'
h='6958858148e808955b0dab3fbc3b1fec94c2beff1642913ebfdb589e382c19ba'
assert sha(w/archived)==h and h in (w/'README_MIGRATION.json').read_text()
q='supplement80-source/README.md'
s=(w/q).read_text().replace('旧版的 supplement/reader.tex 未随此资料保留','旧版的 supplement/reader.tex 已移至仓库的 '+archived).replace('Its historical driver supplement/reader.tex was absent from the retained sources.','The archived driver formerly at supplement/reader.tex is now at '+archived+' relative to the repository root.')
put(q,s,'Explain the two checksum namespaces and original volume split. Locate the driver in the previous-drivers archive and point to the current build instructions.')
inv='supplement80-source/SOURCE_INVENTORY.json'
table=obj(w/inv)
for r in table:
 f=w/'supplement80-source'/r['path']
 r.update(bytes=f.stat().st_size,sha256=sha(f).upper())
save(w/inv,table)
note(inv,'Index every retained supplement file. Account for the contact field removal and point readers to the former driver now preserved outside the supplement.')
add('driver-recovered',ed,'supplement history refinement',archived,'README_MIGRATION.json archive digest '+h+'. Supplement manifest '+sha(w/inv),'The old path was missing inside the supplement. The driver survives intact under edition/previous-drivers. The supplement readme now locates it and the inventory names only the 265 files in scope.')
for f,reason in [('open-logic-complete.tex','Choose the actual CJK sans face explicitly for italic context in the full reader. The paired title test preserves the output bytes.'),('open-logic-debug.tex','Apply the verified xeCJK hook to the diagnostic reader so its font selection agrees with the shipped reader.')]:
 assert r'\defaultCJKfontfeatures' in (w/f).read_text()
 note(f,reason)
assert obj(d/'asset_clean/SUMMARY.json')['result']=='pass'
add('asset-clean',ed,'repeat repository privacy test','all 1,934 current paths','records/zh-Hans/asset_clean/MEMBERS.tsv '+sha(d/'asset_clean/MEMBERS.tsv'),'The four paths flagged before staging now contain relative identifiers or contact-free copyright notices. All archived files are readable and the reader-facing, code, path and contact counts vanish.')
f='supplement80-source/README.md'
for v in (b,w):
 assert 'zenodo' not in (v/f).read_text().lower()
add('042-2',ed,'in_042 item 2',f,'Base '+sha(b/f)+' and integrated '+sha(w/f),'The supplied base already omits the retired record hyperlinks. The added build-history guidance introduces no such link.')
history=R/'OPEN_DECISIONS.md'
def once(t,s):
 if '\n## '+t+'\n' not in history.read_text():decision(t,s)
once('Chinese historical inventory','The older card describes the former split package. Resolving that index directly against the supplied December base gives 550 different target digests. The former supplement inventory also has 247 different digests on extant files, plus a driver now filed elsewhere. Its archived copy matches the migration digest. Current UNITS.jsonl uses root-relative content names checked against STATUS.tsv. The eighty retained inputs, their overlays and the earlier 642/80 membership flags stay distinct from current coverage. A first inventory note referred to the missing driver path. The later migration check identifies its preserved location.')
once('Chinese named targets','The two Chinese readmes name complete, debug, sets and basics. The Makefile’s everything recipe discovers arbitrary subfiles with document classes, as distinct from a list of named reader targets. The model and the build documentation use the two explicit standalone examples. Gate these four named readers. Do not count generic make pattern matches as reviewed output.')
once('Chinese driver reasons','The overlay refused a newly introduced complete-reader font hook until both long drivers had individual reasons. The paired probes and updated descriptions allow reconstruction from the verified base.')
once('Chinese asset preflight','The initial repository scan caught thirty historical machine paths and two absolute reviewer references, plus contact fields in the two archived style copies. Preserve the relative tool references and named author. Strip the machine-specific prefix and contact field, refresh the archived inventory, and rerun all paths.')

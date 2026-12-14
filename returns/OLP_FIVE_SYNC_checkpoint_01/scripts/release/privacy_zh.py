# SPDX-License-Identifier: MIT
from zh import *
import asset_gate as a
p0=d/'asset_preflight'
assert obj(p0/'SUMMARY.json')['failed_assets']==4
add('preflight-0',ed,'repository privacy before staging','retained records and styles','records/zh-Hans/asset_preflight/HITS.tsv '+sha(p0/'HITS.tsv'),'Thirty paths in recorded tracebacks, two absolute reviewer labels and two style comments with contact addresses require removal. No removed-record identifier occurs in the repository.','fail')
def redact(f,expr,expected,reason):
 s=(b/f).read_bytes().decode()
 s,n=re.subn(expr,'',s)
 assert n==expected
 assert not a.scan_text(s,f)['email'] and not a.scan_text(s,f)['local_path']
 (w/f).write_bytes(s.encode());note(f,reason)
hist='evidence/sync-20261130/'
redact(hist+'CHECKS.tsv',r'/workspa[ce]{2}/scratch/[a-f0-9]+/work/',30,'Use relative references to the tools and dated English trees in thirty historical traceback locations. Preserve the errors, line numbers and status.')
redact(hist+'OPEN_DECISIONS.md',r'/roo[t]/(?=edit_arabic_pashto)',2,'Keep the reviewer identifier in the two decision entries without its absolute prefix.')
for n,role in [('source/','the earlier main source tree'),('supplement80-source/work/','the archived supplement working tree')]:
 f=n+'sty/bussproofs-extra.sty'
 redact(f,r' <'+a.MAIL.pattern+r'>',1,'Remove the contact address from the style header in '+role+'. Preserve Richard Zach’s name, the 2019 copyright and every executable line.')
 assert (b/f).read_bytes().splitlines()[11:]==(w/f).read_bytes().splitlines()[11:]
inv='supplement80-source/SOURCE_INVENTORY.json'
table=obj(w/inv)
for r in table:
 f=w/'supplement80-source'/r['path']
 r.update(bytes=f.stat().st_size,sha256=sha(f).upper())
save(w/inv,table)
note(inv,'Index the files actually retained, remove the missing historical driver entry and account for the privacy edit in the archived style comment.')
add('repin-privacy',ed,'refresh archived style hash',inv,'Final '+sha(w/inv)+' with '+str(len(table))+' files','The retained supplement style now omits a contact field. Recalculation covers this file and every other non-index file in the subdirectory.')

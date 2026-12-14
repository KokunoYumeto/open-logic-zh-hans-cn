# SPDX-License-Identifier: MIT
from events import *
a=next(Path('upload').glob('22*.md')).read_text()
rows=[]
for name,n,h,num in [('OLP_GEMINI_CONT_english_a699128f_repo.zip',269979976,'738b2318aa922c663981122881e569e00a8a766ebf6108f1dfa4870d90765453',16750),('OLP_FIVE_SYNC_hub_a5d32002_repo.zip',130506216,'e59298bd973dcdbb8dd8b43dfa4335af62d4b372f752b7afbc7a6d41cba88b03',6565)]:
 assert name in a and h in a
 k='en' if num==16750 else 'hub'
 assert 'five-'+k+'-manifest' in old
 add('restored-'+k,'shared','preverified Drive input',name,f'{n} bytes. SHA-256 {h}.','In this session the verified compressed '+k+' input was expanded before this assignment began. Recomputed all '+str(num)+' file sizes and digests using the original manifest. The inventory and revision remain identical.',kind=carry)
 rows.append([name,n,h,num,sha('depot/'+k+'/FILE_LIST.tsv')])
write(D/'REUSED_SOURCES.tsv','archive bytes sha256 verified_members inventory_sha256',rows)
add('telegram-001','shared','13 December proposal update','OLP_FIVE_SYNC_in_001.md','Replaced the December 12 diffs. OPEN_PR_DIFFS_20261213.zip, 210615 bytes. SHA-256 b1ddea113ce20ab5d2435899e963d2943641a541323eea7915cd24ef86741e6f','Include both PR 475 locations plus PR 482 and PR 483 in the comparison for each edition. A matching proposal survives independently of the errata list.',kind=review)

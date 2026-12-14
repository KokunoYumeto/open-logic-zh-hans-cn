# SPDX-License-Identifier: MIT
"""Declare the existing upright face for italic Chinese text and compare the rendered pages."""
import sys,fitz,shutil
sys.path.insert(0,'run/scripts')
from events import *
from print import targets
ed='zh-Hans';out=D/ed/'toolchain'
f='open-logic-layout-preamble.tex'
def declare():
 src=Path('trees')/ed/f;dst=Path('work/locale')/ed/f
 old=src.read_bytes();mark=br'\setCJKmainfont{Noto Serif CJK SC}[AutoFakeBold=2]'
 assert old.count(mark)==1
 new=old.replace(mark,mark[:-1]+br',ItalicFont={Noto Serif CJK SC}]')
 assert dst.read_bytes()in (old,new)
 dst.write_bytes(new)
def verify():
 rows=[]
 for t in ('sets','basics'):
  observations=[]
  for trial in ('check-zh-Hans','faces-zh-Hans'):
   folder,base,cwd,main,stem=targets(ed,t,'temp/tex/'+trial)
   p=cwd/(stem+'.pdf');log=p.with_suffix('.log').read_text(errors='replace')
   dest=out/'trial'/trial/t
   dest.mkdir(parents=True,exist_ok=True)
   for q in (p,folder/'build-input.tsv'):
    shutil.copy2(q,dest/q.name)
    assert sha(dest/q.name)==sha(q)
   warning="TU/NotoSerifCJKSC(0)/m/it' undefined" in log
   assert warning==(trial=='check-zh-Hans')
   with fitz.open(p)as doc:
    observations.append((sha(p),sha(base/f),warning,[hashlib.sha256(pg.get_pixmap(dpi=108).samples).hexdigest() for pg in doc]))
  a,b=observations;assert a[3]==b[3]
  for n,h in enumerate(a[3],1):rows.append([t,n,a[0],a[1],a[2],b[0],b[1],b[2],h])
 write(out/'EMPHASIS.tsv','target page initial_pdf initial_preamble initial_warning revised_pdf revised_preamble revised_warning common_rgb108_sha256',rows)
 note='Chinese emphasis faces'
 if note not in (R/'OPEN_DECISIONS.md').read_text():
  decision(note,'The named Noto Serif CJK SC family supplies no independent italic face. XeLaTeX substituted its regular face for Chinese italics. Explicitly selecting this same face preserves existing Chinese typography without adding slant or changing the Latin italics. The sets and basics comparisons in records/zh-Hans/toolchain/EMPHASIS.tsv give identical page pixels at 108 dpi and the font warning is gone.')
 add('tex-emphasis',ed,'CJK emphasis selection',f,'records/zh-Hans/toolchain/EMPHASIS.tsv '+sha(out/'EMPHASIS.tsv'),f'After selection of the upright SC face, all {len(rows)} standalone page images matched and neither log needed an italic substitution.')
if __name__=='__main__':(verify if '--verify'in sys.argv else declare)()


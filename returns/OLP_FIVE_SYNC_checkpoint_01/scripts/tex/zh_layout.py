# SPDX-License-Identifier: MIT
"""Standalone source navigation and scope of the two end lists."""
import sys,shutil,fitz
from pathlib import Path
sys.path.insert(0,'run/scripts')
from events import *
from print import targets
ed='zh-Hans'
out=D/ed/'toolchain';out.mkdir(exist_ok=True)
def probe(target):
 folder,base,cwd,main,stem=targets(ed,target,'temp/tex/trial-zh-Hans')
 t=out/'trial'/target;t.mkdir(parents=True,exist_ok=True)
 pdf=cwd/(stem+'.pdf')
 for p in [pdf,folder/'build-input.tsv']:
  shutil.copy2(p,t/p.name)
 save(t/'SOURCE.json',dict(edition=ed,target=target,printed=sha(pdf),manifest=sha(folder/'build-input.tsv'),engine_log=sha(cwd/(stem+'.log')),xdv=sha(cwd/(stem+'.xdv')),recorder=sha(cwd/(stem+'.fls')),passes=len(list((folder/'passes').iterdir()))))
 with fitz.open(pdf)as doc:
  marks=[]
  for i,p in enumerate(doc,1):
   for q in p.get_links():
    uri=q.get('uri','')
    if 'blob/master/' in uri:marks.append((i,'incorrect source',uri))
   for l in p.get_text().splitlines():
    if l in ('图片来源','参考文献') or 'udf' in l or 'zhrev:' in l:marks.append((i,'visible text',l))
  write(t/'OBSERVED.tsv','page kind value',marks)
 assert sum(x[1]=='incorrect source'for x in marks)==(6 if target=='sets'else 1)
 assert sum(x[2] in ('图片来源','参考文献')for x in marks)==2
 if target=='sets':assert any('udf' in x[2]for x in marks)
 defect=('The opening chapter shows udf, the running file name touches the revision label, six chapter links lack their path and empty headings occupy the last two pages.' if target=='sets' else 'The only source link refers to basics-zh.tex. Both trailing list headings have no entries.')
 add('tex-trial-'+target,ed,'standalone source and headings',target,str(t.relative_to(R))+'/OBSERVED.tsv, '+sha(pdf),defect,'finding')
def fixes():
 rows=[]
 for what,target in [('chapter','sets'),('section','basics')]:
  probe(target)
  f='include/open-logic-'+what+'.tex'
  block=r"""% SPDX-License-Identifier: MIT (standalone setup)
% Write the actual source name in the standalone section link.
\edef\olfilename{\oljobname.tex}
\ifdefstring{\oljobname}{TARGET}{\def\olfilebase{content/sets-functions-relations/sets/}}{}
\newif\ifLocalPhotoUsed
\NewCommandCopy\LocalPhotoList\photocredits
\AddToHook{begindocument/end}{%
  \NewCommandCopy\LocalActualPhoto\olphoto
  \renewcommand*\olphoto{\global\LocalPhotoUsedtrue\LocalActualPhoto}}
\renewcommand*\photocredits{\ifLocalPhotoUsed\LocalPhotoList\fi}
\NewCommandCopy\LocalActualBiblio\thebibliography
\renewcommand*\thebibliography[1]{%
  \ifstrequal{#1}{0}{\let\bibsection\relax}{}%
  \LocalActualBiblio{#1}}
""".replace('TARGET',target)
  if what=='chapter':
   block+=r"""\NewCommandCopy\LocalStandaloneChapter\olchapter
\RenewDocumentCommand\olchapter{o m m m}{%
  \olchapterid[zh]{#2}{#3}%
  \IfNoValueTF{#1}{\LocalStandaloneChapter{#2}{#3}{#4}}%
                  {\LocalStandaloneChapter[#1]{#2}{#3}{#4}}}
"""
   why='Initialize the chapter key before printing its heading. Include the upstream content directory in the six links and gate vacant photo and bibliography lists.'
  else:why='Use the unsuffixed section source in its actual subdirectory and skip the two headings whose lists are empty.'
  p=Path('work/locale')/ed/f
  orig=Path('trees')/ed/f
  data=orig.read_bytes()
  mark=br'\begin{document}';assert data.count(mark)==1
  updated=data.replace(mark,block.encode()+b'\n'+mark)
  assert p.read_bytes()in (data,updated)
  p.write_bytes(updated)
  rows.append([f,sha(orig),sha(p),why])
 write(out/'STANDALONE_CHANGES.tsv','file before after reason',rows)
if __name__=='__main__':fixes()


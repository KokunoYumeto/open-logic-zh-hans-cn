# SPDX-License-Identifier: MIT
"""Compare title-page CJK selection under both master files before authorizing full printing."""
from print import *
import fitz
ed='zh-Hans'
master=Path('work/locale')/ed
top=D/ed/'toolchain'
out=top/'trial'/'sans'
mark=br'\input{\olpath/locale/\ollangid/open-logic-layout-preamble.tex}'
hook=br'\AddToHook{package/xeCJK/after}{\defaultCJKfontfeatures{Script=CJK,ItalicFont={*}}}'
def modify(v):
 assert v.count(mark)==1 and hook not in v
 return v.replace(mark,hook+b'\n'+mark)
def test(t,case):
    root='temp/tex/sans-'+case
    if not (Path(root)/t/'converter').exists():deploy(ed,t,root)
    folder,base,cwd,main,stem=targets(ed,t,root)
    f=base/(main+'.tex')
    src=(master/f.name).read_bytes()
    end=br'\end{titlingpage}'
    ctrl=src if case=='control' else modify(src)
    expected=ctrl.split(end)[0]+end+br'\end{document}'+b'\n'
    if not (folder/'converter').exists():f.write_bytes(expected)
    assert expected==f.read_bytes()
    cmd=['xelatex','-interaction=nonstopmode','-no-pdf','-halt-on-error','-recorder','-jobname='+stem,f.name]
    env=os.environ.copy();env.update(obj('runtime/tex-env.json'));env.update(max_print_line='12000')
    q=base/(stem+'.pdf')
    if not (folder/'converter').exists():
        with (folder/'console').open('wb') as file:
            sp.run(cmd,cwd=cwd,stdout=file,stderr=file,env=env,check=True)
        with (folder/'converter').open('wb') as file:sp.run(['xdvipdfmx','--kpathsea-debug','4','-vv','-o',q.name,stem+'.xdv'],cwd=base,stdout=file,stderr=file,env=env,check=True)
    warning="TU/NotoSansCJKSC(0)/m/it' undefined" in q.with_suffix('.log').read_text(errors='replace')
    with fitz.open(q) as doc:
        assert len(doc)==(1 if t=='complete' else 2)
        pages=[hashlib.sha256(pg.get_pixmap(dpi=108).samples).hexdigest() for pg in doc]
        h=pages[0]
    dest=out/t/case;dest.mkdir(parents=True,exist_ok=True)
    shutil.copy2(q,dest/q.name)
    save(dest/'SOURCE.json',dict(edition=ed,driver=f.name,master_sha256=hashlib.sha256(ctrl).hexdigest(),tested_sha256=sha(f),sha256=sha(q),warning=warning,page1_rgb108=h,all_rgb108=pages,fls=sha(q.with_suffix('.fls')),converter=sha(folder/'converter')))
    print(t,case,warning,h)
if __name__=='__main__':
 if len(sys.argv)==3:test(*sys.argv[1:])
 else:
  rows=[]
  for t in ('complete','debug'):
   a,b=[obj(out/t/case/'SOURCE.json') for case in ('control','adjusted')]
   assert a['warning'] and not b['warning'] and a['all_rgb108']==b['all_rgb108']
   p=master/a['driver']
   if sha(p)==a['master_sha256']:p.write_bytes(modify(p.read_bytes()))
   assert sha(p)==b['master_sha256']
   rows.append([p.name,a['master_sha256'],b['master_sha256'],a['sha256'],b['sha256'],a['page1_rgb108']])
  write(top/'TITLE_TESTS.tsv','file before after control_pdf adjusted_pdf page1_rgb108',rows)
  add('tex-titles',ed,'sans emphasis on both title pages','complete and diagnostic','records/zh-Hans/toolchain/TITLE_TESTS.tsv '+sha(top/'TITLE_TESTS.tsv'),'Both title pages use the regular Noto Sans CJK SC for italic context explicitly. At 108 dpi the license and the rest of each page have the same pixels as the automatic selection.')


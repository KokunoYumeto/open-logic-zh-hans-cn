# SPDX-License-Identifier: MIT
"""Isolated XeLaTeX print, with subprocess traces and preserved pass records."""
from pathlib import Path
import sys,subprocess as sp,shutil,os,re
sys.path.insert(0,'run/scripts')
from events import *
cfg={'zh-Hans':('zh','xelatex')}
def measure(step):sp.run(['bash','run/scripts/resources.sh',step],check=True)
def targets(edition,target,root=None):
 code,engine=cfg[edition]
 assert target in ('complete','debug','sets','basics')
 folder=Path(root or 'temp/tex/'+edition)/target
 base=folder/'locale'/code
 cwd=(base if target in ('complete','debug') else base/'content/sets-functions-relations/sets')
 main=('open-logic-' if cwd==base else '')+target
 stem=main+'-'+code
 return folder,base,cwd,main,stem
def deploy(edition,target,root=None):
 folder,base,cwd,main,stem=targets(edition,target,root)
 measure(f'{edition} {target} independent source copy and coverage preflight')
 source=Path('work/locale')/edition
 base.mkdir(parents=True)
 for p in Path('trees/en').iterdir():
  if p.name=='locale' or p.name.startswith('.'):continue
  (folder/p.name).symlink_to(p.resolve())
 for p in source.iterdir():
  if p.name in ('content','tools','photocredits','include','fonts'):
   shutil.copytree(p,base/p.name,ignore=shutil.ignore_patterns('__pycache__'))
  if p.is_file() and (p.name in ('latexmkrc','COVERAGE.json') or (p.name.startswith('open-logic-') and p.suffix in ('.tex','.sty','.lua','.cfg'))):
   shutil.copy2(p,base/p.name)
 repo=obj('depot/en/REPO.json');head=repo['head_commit']
 assert head=='a699128f273f258ed289b7219c29db3a037c4877'
 info=cwd/'.git';info.mkdir()
 (info/'gitHeadInfo.gin').write_text(''.join('\\def\\git'+n+'{'+v+'}\n' for n,v in [('AbbrevHash',head[:8]),('Hash',head),('AuthorDate',repo['head_author_date'][:10]),('Describe',head[:8])]))
 with (folder/'coverage').open('w') as f:sp.run([sys.executable,'-B','tools/update_coverage.py','--upstream','../..'],cwd=base,stdout=f,check=True)
 rows=[]
 for p in sorted(base.rglob('*')):
  if not p.is_file():continue
  rel=p.relative_to(base)
  if '.git' not in rel.parts and not root and (target in ('complete','debug') or rel.name not in ('COVERAGE.json','open-logic-coverage.sty','open-logic-coverage-map.tex')):assert sha(source/rel)==sha(p),rel
  rows.append([rel,p.stat().st_size,sha(p)])
 write(folder/'build-input.tsv','file bytes sha256',rows)
def printbook(edition,target,root=None):
 folder,base,cwd,main,stem=targets(edition,target,root)
 engine=cfg[edition][1]
 measure(f'{edition} {target} {engine} convergence in {folder}')
 env=os.environ.copy();env.update(obj('runtime/tex-env.json'));env.update(max_print_line='12000',PYTHON=sys.executable,PYTHONDONTWRITEBYTECODE='1')
 cmd=['latexmk','-g','-e','$max_repeat = 10;','-pdf-','-xdv','-recorder','-interaction=nonstopmode','-halt-on-error',main]
 passes=0
 with (folder/'console').open('wb') as out:
  p=sp.Popen(cmd,cwd=cwd,env=env,stdout=sp.PIPE,stderr=sp.STDOUT)
  for line in p.stdout:
   out.write(line)
   if b'Latexmk: Getting log file' in line and (cwd/(stem+'.log')).is_file():
    passes+=1; dest=folder/'passes'/str(passes);dest.mkdir(parents=True)
    for ext in ('.log','.fls','.aux','.xdv'):
     path=cwd/(stem+ext)
     if path.exists():shutil.copy2(path,dest/path.name)
    out.flush()
  assert p.wait()==0,'TeX convergence failure, see console'
 assert passes and (cwd/(stem+'.xdv')).exists()
 measure(f'{edition} {target} convert XDV and trace opened files')
 cmd=['xdvipdfmx','--kpathsea-debug','4','-vv','-o',stem+'.pdf',stem+'.xdv']
 with (folder/'converter').open('wb') as f:sp.run(cmd,cwd=cwd,env=env,stdout=f,stderr=f,check=True)
 print(folder,stem,passes,'passes')
if __name__=='__main__':
 assert __debug__
 deploy(*sys.argv[1:])
 printbook(*sys.argv[1:])


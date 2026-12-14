# SPDX-License-Identifier: MIT
"""Replay the recorded path changes only on a fresh copy of the input."""
from delta import *
def rebuild(ed,root):
 rel=R/'releases'/ed
 base=Path('trees')/ed
 assert root.resolve()!=base.resolve() and root.is_dir()
 old=tree(base)
 assert tree(root)==old,'Expected a fresh copy of the verified input'
 for x in read(rel/'REPO_DELTA.tsv'):
  f=x['path']
  assert not f.startswith('/') and '..' not in Path(f).parts
  p=root/f
  assert (sha(p) if p.is_file()else '')==x['sha256_before']
  if x['change']=='deleted':p.unlink()
  else:
   q=rel/'repo'/f
   assert sha(q)==x['sha256_after']
   p.parent.mkdir(parents=True,exist_ok=True)
   shutil.copyfile(q,p)
 end=tree(root)
 assert end=={r['path']:(int(r['bytes']),r['sha256']) for r in read(rel/'FILE_LIST.tsv')}
 print(ed,'verified working inventory',len(end))
if __name__=='__main__':
 import tempfile
 ed=sys.argv[1]
 if '--test'in sys.argv:
  with tempfile.TemporaryDirectory(dir='temp')as v:
   path=Path(v)/ed
   shutil.copytree(Path('trees')/ed,path)
   rebuild(ed,path)
 else:rebuild(ed,Path('work/locale')/ed)

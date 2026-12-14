# SPDX-License-Identifier: MIT
"""Validate the supplied archives and restore only the current edition."""
from events import *
import zipfile,shutil,re
def extract(p,root,allowed=None):
 with zipfile.ZipFile(p)as z:
  for info in z.infolist():
   if info.is_dir():continue
   n=info.filename
   if allowed and not allowed(n):continue
   assert not n.startswith('/') and '..'not in Path(n).parts
   q=Path(root)/n
   with z.open(info)as f:
    if q.exists():
     assert sha(q)==hashlib.file_digest(f,'sha256').hexdigest(),n
    else:
     q.parent.mkdir(parents=True,exist_ok=True)
     with q.open('xb')as out:shutil.copyfileobj(f,out,1048576)
def sources():
 x=next(Path('upload').glob('22_*.md')).read_text()
 req={Path(k).name:(int(a.replace(',','')),h) for k,a,h in re.findall(r'^\| \x60([^\x60]+\.zip)\x60 \| ([0-9,]+) \| \x60([a-f0-9]{64})\x60 \|',x,re.M)}
 req['OPEN_PR_DIFFS_20261213.zip']=(210615,'b1ddea113ce20ab5d2435899e963d2943641a541323eea7915cd24ef86741e6f')
 att=read(D/'INPUTS.tsv')
 assert len(att)==10
 data=[(a['archive'],Path('upload')/a['attached_name']) for a in att]
 data.extend((p.name,p)for p in sorted(Path('depot').glob('*.zip')))
 for name,p in data:
  assert (p.stat().st_size,sha(p))==req[name],p
  add('archive-'+name,'shared','archive identity',name,str(p.stat().st_size)+' bytes, SHA-256 '+req[name][1],('The supplied file '+p.name+' matches the intake table at '+name+'.'if p.parent.name=='upload' else 'Verified the Drive source '+name+' against the digest in '+ ('message 001.' if name.startswith('OPEN_PR_') else 'the restoration list.')))
 return req
def manifest(ed):
 meta=obj('depot/'+ed+'/REPO.json');root=Path('trees')/ed
 rows=read(Path('depot')/ed/'FILE_LIST.tsv')
 wanted={r['path'].removeprefix('repo/'):(int(r['bytes']),r['sha256']) for r in rows}
 assert len(wanted)==len(rows)
 actual={p.relative_to(root).as_posix():(p.stat().st_size,sha(p))for p in root.rglob('*') if p.is_file()}
 if ed=='en':
  side=Path('depot/en/REPO.json')
  assert wanted.pop('REPO.json')==(side.stat().st_size,sha(side))
 rev=meta.get('head_commit') or meta['commit']
 assert wanted==actual,(ed,len(wanted),len(actual),sorted(set(wanted.items())^set(actual.items()))[:4])
 add('manifest',ed,'reconstructed input files',rev,str(len(wanted))+' files verified by size and SHA-256 against FILE_LIST.tsv '+sha(Path('depot')/ed/'FILE_LIST.tsv'),'The '+ed+' base contains every expected path with the exact input bytes, with no files outside the supplied manifest.')
 print(ed,len(actual),rev)
def repo(ed):
 h=Path('depot')/ed;root=Path('trees')/ed
 p=('depot' if ed=='gu' else 'upload')+'/OLP_FIVE_SYNC_'+ed+'_repo.zip'
 extract(p,h)
 if (h/'repo').exists(): (h/'repo').rename(root)
 manifest(ed)
 stage=Path('work/locale')/ed
 assert not stage.exists()
 shutil.copytree(root,stage)
if __name__=='__main__':
 for arg in sys.argv[1:]:
  if arg=='inputs':sources()
  elif arg in ('hub','en'):manifest(arg)
  else:repo(arg)


# SPDX-License-Identifier: MIT
"""Restore or revalidate TeX from three supplied archive inputs."""
import sys,os,subprocess as sp,zipfile,re,shutil,urllib.request
from pathlib import Path
sys.path.insert(0,'run/scripts')
from events import *
T=D/'toolchain'
T.mkdir(parents=True,exist_ok=True)
BASE=Path('temp/tex/installation')
SRC=BASE/'inputs'
READY=SRC/'records/finish8/toolchain'
A='OLP_WHOLE_FINISH_4_ATTACHMENTS.zip'
B='OLP_WHOLE_FINISH_4_checkpoint_13.zip'
C='OLP_WHOLE_FINISH_8_checkpoint_26_part1.zip'
LIST={A:['records/APT_ARCHIVES.tsv','records/configure_local_tex.py','records/finish3/runtime_zref/restore_fixtounicode.py'],
 B:['records/finish4/toolchain/restore_runtime.py','records/finish4/toolchain/restore_fixtounicode.py'],
 C:['records/finish8/toolchain/'+n+'.json'for n in ['RUNTIME_READY','RESTORED_PACKAGES','FIXTOUNICODE_RESTORATION']]}
def resources(step):
 sp.run(['bash','run/scripts/resources.sh',step],check=True)
def sources():
 resources('Three TeX archive inputs, hashes and extraction of eight dependencies')
 spec={Path(n).name:(int(b.replace(',','')),h)for n,b,h in re.findall(r'\| \x60([^\x60]+\.zip)\x60 \| ([\d,]+) \| \x60([a-f0-9]{64})',next(Path('upload').glob('22_*.md')).read_text())}
 out=[]
 for z,names in LIST.items():
  p=Path('depot')/z
  assert (p.stat().st_size,sha(p))==spec[z]
  with zipfile.ZipFile(p)as archive:
   for name in names:
    member=('OLP_WHOLE_FINISH_3_checkpoint_41/' if z==A else '')+name
    dest=SRC/name;dest.parent.mkdir(parents=True,exist_ok=True)
    with archive.open(member)as r,dest.open('wb')as w:shutil.copyfileobj(r,w,2**20)
    out.append([z,spec[z][1],member,dest.stat().st_size,sha(dest)])
 write(T/'TEX_SOURCES.tsv','archive archive_sha256 member bytes sha256',out)
 print(len(out),'installation inputs extracted')
def cold():
 assert not Path('runtime').exists() and not Path('runtime').is_symlink()
 resources('Acquire the pinned Debian archives and restore their TeX payloads')
 config=SRC/'records/finish4/toolchain'
 sp.run([sys.executable,'-u',config/'restore_runtime.py','--root',BASE,'--jobs','4','--skip-configure'],check=True)
 binding=(BASE/'work').resolve()
 def launch(script,was,now):
  old=script.read_text();assert old.count(was)==1
  code=old.replace(was,now)
  exec(compile(code,str(script),'exec'),dict(__file__=str(script),__name__='__main__',PRIVATE=binding))
 resources('Generate local formats and maps in the new runtime')
 launch(SRC/'records/configure_local_tex.py',"W=Path(__file__).resolve().parents[3]/'work'",'W=PRIVATE')
 ft=obj(READY/'FIXTOUNICODE_RESTORATION.json')
 file=binding/'fixtounicode.zip'
 if not file.exists():
  with urllib.request.urlopen(ft['source_url'],timeout=90)as r,file.open('wb')as out:shutil.copyfileobj(r,out,2**20)
 assert sha(file)==ft['archive_sha256']
 launch(config/'restore_fixtounicode.py','ROOT=Path(__file__).resolve().parents[5]','ROOT=PRIVATE.parent')
 Path('runtime').symlink_to(binding,target_is_directory=True)
def location(path):
 p=Path(path).resolve()
 if p.is_relative_to(Path('runtime').resolve()):return 'runtime/'+str(p.relative_to(Path('runtime').resolve()))
 for folder in ('usr','opt'):
  if p.parts[1]==folder:return 'host/'+str(p.relative_to('/'+folder))
 raise AssertionError(p.name)
def verify():
 live=Path('runtime')
 assert live.is_dir()
 manifest=SRC/'records/finish4/toolchain/RESTORED_PACKAGES.json'
 if not manifest.exists():manifest=Path('depot/records/finish4/toolchain/RESTORED_PACKAGES.json')
 current=obj(manifest)
 old={r['package']:r for r in obj(READY/'RESTORED_PACKAGES.json')['packages']}
 apt={r['filename']:r for r in read(SRC/'records/APT_ARCHIVES.tsv')}
 assert current['complete'] and current['required_packages']==len(current['packages'])==len(old)==25
 rows=[]
 for r in current['packages']:
  ref=old.pop(r['package'])
  for k in 'archive archive_bytes archive_sha256 runtime_files runtime_bytes omitted_files omitted_bytes'.split():assert r[k]==ref[k],r['package']
  assert r['verified_before_extraction'] and r['status']=='PASS'
  pin=apt[r['archive']]
  assert int(pin['bytes'])==r['archive_bytes'] and pin['sha256']==r['archive_sha256']
  rows.append([r[k]for k in 'archive archive_bytes archive_sha256 source_url runtime_files runtime_bytes omitted_files omitted_bytes'.split()])
 assert not old
 write(T/'TEX_PACKAGES.tsv','archive bytes sha256 origin kept_files kept_bytes omitted_files omitted_bytes',sorted(rows))
 env=obj(live/'tex-env.json')
 os.environ.update(env)
 actual=sp.check_output(['bash','-c','source runtime/tex-env.sh && env -0'])
 resolved=dict(x.split('=',1)for x in actual.decode().split('\x00')if '='in x)
 assert env.items()<=resolved.items()
 pins=obj(READY/'RUNTIME_READY.json')
 items=[]
 def resolve(k,n,p,h):
  path=Path(p);seen=sha(path)
  if k=='regenerated_format':
   assert seen and path.resolve().is_relative_to((live/'texmf-var').resolve())
   assert (live/('format-'+n[:-4]+'.log')).exists()
   status='generated'
  else:
   assert h==seen,(k,n,seen,h)
   status='exact'
  items.append([k,n,location(path),seen,h,status])
 for item in pins['engine_binaries']:resolve('engine',item['engine'],shutil.which(item['engine']),item['sha256'])
 for item in pins['lookups']:
  p=sp.check_output(item['command'],text=True).strip()
  resolve(item['kind'],item['name'],p,item['sha256'])
 for item in pins['fonts']:
  name=item['requested_family']
  path=sp.check_output(['fc-match','-f','%{file}',name],text=True).strip()
  resolve('family',name,path,item['sha256'])
 ft=obj(READY/'FIXTOUNICODE_RESTORATION.json')
 resolve('archive','fixtounicode.zip',live/'fixtounicode.zip',ft['archive_sha256'])
 for n,h in ft['files'].items():resolve('docstrip',n,live/'texmf-config/tex/latex/fixtounicode'/n,h)
 assert len(items)==39
 write(T/'TEX_VERIFICATION.tsv','kind name location observed_sha256 reference_sha256 comparison',items)
 archive=sha(T/'TEX_PACKAGES.tsv')
 checked=sha(T/'TEX_VERIFICATION.tsv')
 add('tex-packages','shared','restored package inventories','25 Debian archives','records/toolchain/TEX_PACKAGES.tsv '+archive+' and TEX_SOURCES.tsv',f"The retained extraction receipts match the pinned Debian archives and all checkpoint 26 payload counts. The installers kept {sum(x[4]for x in rows):,} files and {sum(x[5]for x in rows):,} bytes.")
 for k,n,p,h,ref,state in items:
  if k=='engine':
   add('tex-engine-'+n,'shared','engine binary',n,'records/toolchain/TEX_VERIFICATION.tsv '+checked+', '+p,'The executable selected for '+n+' has checkpoint 26 SHA-256 '+h+'.')
  if k=='family':
   add('tex-family-'+n.replace(' ','-'),'shared','fontconfig resolution',n,'records/toolchain/TEX_VERIFICATION.tsv, '+p,'The regular face chosen for '+n+' matches the family reference digest '+ref+'.')
 add('tex-search','shared','TeX search order','formats and package lookups','records/toolchain/TEX_VERIFICATION.tsv '+checked,'The 19 package locations resolve to their pinned bytes. The three locally generated formats resolve under the configured variable tree. The two Docstrip product hashes and the fixtounicode ZIP also match.')
 write(T/'TEX_AUXILIARY.tsv','archive bytes sha256 origin',[[live.joinpath('fixtounicode.zip').name,(live/'fixtounicode.zip').stat().st_size,ft['archive_sha256'],ft['source_url']]])
 print(len(rows),'receipts and',len(items),'live comparisons passed')
if __name__=='__main__':
 assert __debug__
 sources()
 if '--install'in sys.argv:cold()
 verify()

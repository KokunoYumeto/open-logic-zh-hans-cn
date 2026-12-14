# SPDX-License-Identifier: MIT
"""Retain the inventories of all first-candidate work and a status sample for a checkpoint."""
from gates import *
ed='zh-Hans'; out=D/ed/'toolchain'
def keep(t,stage=None):
 folder,base,cwd,main,stem=targets(ed,t,'temp/tex/'+stage if stage else None)
 archive=(out/'trial'/stage/t if stage else out/'native'/t)
 p=cwd/(stem+('-linked'if stage else '')+'.pdf')
 if stage:
  proof=next(r for r in read(out/'fonts'/(stage+'_'+t+'.proof.tsv'))if r['channel']=='reader')
  assert sha(p)==proof['pdf_sha256']
 else:assert sha(p)==obj(R/'releases'/ed/'builds'/t/'NATIVE.json')['sha256']
 archive.mkdir(parents=True,exist_ok=True);shutil.copy2(p,archive/p.name)
 assert sha(archive/p.name)==sha(p)
def record(name):
 for t in ['debug','complete']:
  folder,base,cwd,main,stem=targets(ed,t)
  target=out/'progress'/name/t
  target.mkdir(parents=True,exist_ok=True)
  old=read(folder/'first-input.tsv')
  cur=read(folder/'build-input.tsv')
  for f in ['first-input.tsv','build-input.tsv']:
   shutil.copy2(folder/f,target/f)
  runs=[]
  for dr in sorted((folder/'passes').glob('*')):
   a,b,c=[dr/(stem+ext)for ext in ('.log','.fls','.xdv')]
   text=a.read_text(errors='replace')
   saved=target/('pass'+dr.name+'.log')
   saved.write_text(sanitize(text,folder))
   runs.append(dict(pass_number=int(dr.name),log=sha(a),fls=sha(b),xdv=sha(c),stored_log=sha(saved),**stats(text)))
  v=(folder/'console').read_bytes()
  data=v.decode(errors='replace')
  cut=target/'partial.log';cut.write_text(sanitize(data,folder))
  pages=re.findall(r'^\[(\d+)',data,re.M)
  s=dict(time=now(),target=t,raw_bytes=len(v),raw_sum=hashlib.sha256(v).hexdigest(),partial_console=sha(cut),complete_passes=runs,first_inventory=sha(target/'first-input.tsv'),later_inventory=sha(target/'build-input.tsv'),page=int(pages[-1]),lap=data.count("Latexmk: applying rule 'xelatex'"))
  receipt=target/'SAMPLE.json';save(receipt,s)
  add('tex-progress-'+name+'-'+t,ed,'reader printing in progress',t,str(receipt.relative_to(R))+' '+sha(receipt),f'{s["target"]} completed {len(runs)} passes and reached the printed page label {s["page"]} on lap {s["lap"]}. The console is an interim sample, before the final log and page checks.',status='pending')
if __name__=='__main__':
 if sys.argv[1]=='samples':
  for t in ('sets','basics'):keep(t)
  keep('sets','check-zh-Hans')
  if '## Chinese reader title fonts' not in (R/'OPEN_DECISIONS.md').read_text():
   decision('Chinese reader title fonts','The two reader licences use Noto Sans CJK SC in italic context. Both drivers now explicitly reuse the named family there. TITLE_TESTS.tsv records the two pairs of identical renderings. The drivers were replaced after their initial titles had printed. CHANGED_DRIVERS.tsv records the two input states. For a fresh print only the revised drivers are needed. Noto CJK collections have one shared CFF outline name ending in jp. The XeTeX font map selects collection index 2, whose name table and Fontconfig family both identify SC. FAMILIES.tsv records each selected name, shared CFF identifier, index and digest.')
 else:record(sys.argv[1])


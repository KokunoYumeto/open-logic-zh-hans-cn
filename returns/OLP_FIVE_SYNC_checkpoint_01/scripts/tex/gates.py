# SPDX-License-Identifier: MIT
"""Bind each TeX output to the recorder paths and the effective log of the final pass."""
from print import *
import fitz,collections
def sanitize(text,folder):
 for p,name in [(Path('runtime'),'tex-runtime'),(folder,'build'),(Path('trees/en'),'accepted'),(Path.cwd(),'working-root')]:
  text=text.replace(str(p.resolve()),name)
 text=re.sub(r'/workspace/[^\s()]+/?(?:runtime/work|tex/installation/work)/','tex-runtime/',text)
 text=re.sub(r'/(?:home|workspace|mnt|root|tmp|opt/codex)/[^\s\(\)\[\]<>]+',lambda m:'local/'+m[0].split('/')[-1],text)
 text=re.sub(r'[\w.+-]+@[\w.-]+\.\w{2,}','[contact]',text)
 assert '/workspace/' not in text
 return text
def stats(text):
 n=lambda reg:len(re.findall(reg,text,re.I|re.M))
 boxes=re.findall(r'Overfull \\[hv]box \(([0-9.]+)pt',text)
 assert len(boxes)==n(r'^Overfull \\[hv]box'),(boxes,n('Overfull'))
 mx=max(map(float,boxes),default=0)
 r=dict(tex_errors=n(r'^! |^Emergency stop|^Fatal error|^.*?:\d+: (?:.* Error:|Undefined control sequence)'),missing_character=n(r'^Missing character:'),missing_glyphs=n('missing glyph|glyph not found'),undefined_ref=n(r'Warning: (?:Reference .* undefined|There were undefined references)'),undefined_citation=n(r'Warning: (?:Citation .* undefined|There were undefined citations)'),duplicate_label=n(r'Warning: (?:Label .* multiply defined|There were multiply.defined labels)'),need_rerun=n(r'Rerun to get|Please \(re\)run|Label\(s\) may have changed|Package rerunfilecheck Warning'),overfull=len(boxes),max_pt=mx,over_2pt=sum(float(p)>2 for p in boxes),shape_fallback=n('Font shape .* undefined|Some font shapes were not available'))
 r.update(undefined_references=r['undefined_ref'],undefined_citations=r['undefined_citation'],multiply_defined_labels=r['duplicate_label'],overfull_gt_2pt=r['over_2pt'],overfull_max_pt=mx)
 return r
def native(ed,t):
 folder,base,cwd,main,stem=targets(ed,t)
 measure(f'{ed} {t} recorder, font, coverage and final log gates')
 src=Path('work/locale')/ed;out=R/'releases'/ed/'builds'/t;out.mkdir(parents=True,exist_ok=True)
 ctrl=D/ed/'toolchain';ctrl.mkdir(parents=True,exist_ok=True)
 p=lambda suf:cwd/(stem+suf)
 evidence='releases/'+ed+'/builds/'+t
 keyed=lambda s:'tex-'+t+'-'+s
 pdf=p('.pdf')
 with fitz.open(pdf)as doc:pages=len(doc)
 console=folder/'console';content=console.read_text(errors='replace')
 assert 'Latexmk: All targets' in content and 'are up-to-date' in content
 raw=p('.log').read_text(errors='replace')
 last=re.search('Output written on .*? \\((\\d+) pages?[,)]',raw);assert last and int(last[1])==pages
 runs=sorted((folder/'passes').iterdir(),key=lambda p:int(p.name));assert runs
 assert sha(p('.log'))==sha(runs[-1]/p('.log').name)
 assert sha(p('.xdv'))==sha(runs[-1]/p('.xdv').name)
 names=collections.defaultdict(set);rows=[]
 manifest={r['file']:r['sha256']for r in read(folder/'build-input.tsv')}
 change=None
 if (folder/'first-input.tsv').exists():
  change=next(r for r in read(ctrl/'CHANGED_DRIVERS.tsv')if r['job']==t)
  assert change['first_manifest']==sha(folder/'first-input.tsv') and change['later_manifest']==sha(folder/'build-input.tsv')
  first={r['file']:r['sha256']for r in read(folder/'first-input.tsv')}
  assert {k for k in manifest.keys()|first.keys()if first.get(k)!=manifest.get(k)}=={'open-logic-debug.tex','open-logic-complete.tex'}
  assert first[change['driver']]==change['first_hash']
  assert manifest[change['driver']]==change['later_hash'] and len(runs)>1
 def record(file,n):
  for z in file.read_text(errors='replace').splitlines():
   if not z.startswith('INPUT '):continue
   q=(cwd/z[6:]).resolve()
   if q.is_relative_to(base.resolve()):
    rel=str(q.relative_to(base.resolve()))
    if rel not in manifest:
     assert q.suffix not in ('.sty','.lua','.ttf','.otf','.tex','.cfg','.cls'),rel
     continue
    names[rel].add(n)
 for j,x in enumerate(runs,1):
  a,b,c=[x/(stem+u)for u in ('.log','.fls','.xdv')]
  record(b,j);z=a.read_text(errors='replace');s=stats(z)
  if change:
   assert ("TU/NotoSansCJKSC(0)/m/it' undefined" in z)==(j==1)
   assert change['driver'] in names and j in names[change['driver']]
  rows.append([j,sha(a),sha(b),sha(c),s['undefined_ref'],s['undefined_citation'],s['need_rerun'],s['overfull'],s['max_pt']])
 write(out/'PRINT_RUN.tsv','pass engine_log recorder xdv undefined_ref undefined_citation rerun overfull max_pt',rows)
 record(p('.fls'),len(runs))
 if change:
  names[change['driver']].remove(1)
  write(out/'FIRST_DRIVER.tsv','path sha256 passes',[[change['driver'],change['first_hash'],1]])
  add(keyed('first-driver'),ed,'dual driver recorder reconciliation',t,evidence+'/FIRST_DRIVER.tsv '+sha(out/'FIRST_DRIVER.tsv')+' plus records/'+ed+'/toolchain/CHANGED_DRIVERS.tsv',f'Only the initial {t} renderer reported automatic shape selection. All {len(runs)-1} further passes opened the driver with the tested face declaration. The retained first and current inventories differ only for the two master files.')
 actual=[];units=set()
 for name,number in sorted(names.items()):
  h=manifest[name]
  assert sha(base/name)==h
  if '.git/' not in name:assert sha(src/name)==h,name
  if name.startswith('content/')and name.endswith('.tex'):units.add(name)
  actual.append([name,h,','.join(map(str,sorted(number)))])
 write(out/'BINDINGS.tsv','path sha256 passes',actual)
 shutil.copy2(folder/'build-input.tsv',out/'build-input.tsv')
 save(out/'RECORDER.json',dict(target=t,sha256=sha(p('.fls')),edition_inputs=len(actual),content_files=len(units),checked_all_passes=True,bindings=sha(out/'BINDINGS.tsv')))
 logs=[(p(a),p(a).name)for a in ['.log','.blg','.fls'] if p(a).is_file()]+[(console,'console.log'),(folder/'converter','converter.log')]
 for q,name in logs:
  (out/name).write_text(sanitize(q.read_text(errors='replace'),folder))
 flags=stats(raw);print(ed,t,len(runs),pages,len(units),flags)
 conv=(folder/'converter').read_text(errors='replace')
 assert not re.search(r'(?i)missing character|glyph (?:not found|missing)|no glyph|could not locate|:fatal:',conv)
 assert not any(flags[k] for k in 'tex_errors missing_character missing_glyphs undefined_ref undefined_citation duplicate_label need_rerun over_2pt'.split()),t
 tag='OLP-COMPLETE-TAG-defIff=TRUE' in raw
 if t=='complete':
  assert tag
  audit=out/'COVERAGE_AUDIT.json'
  sp.run([sys.executable,'-B','tools/update_coverage.py','--audit',stem,'--out',audit.resolve()],cwd=base,check=True)
  x=obj(audit)
  assert x['status']=='PASS' and len(units)==x['expected_units']==x['completed_units']==722
  shutil.copy2(p('.coverage.csv'),out/p('.coverage.csv').name)
  drivers(ed,base,units,ctrl,sha(audit))
 if t in ('sets','basics'):
  with fitz.open(pdf)as doc:
   uris=[l['uri'].split('/blob/master/')[1]for page in doc for l in page.get_links()if '/blob/master/'in l.get('uri','')]
   assert set(uris)=={v for v in units if not v.endswith('/sets.tex')}
   assert all((Path('trees/en')/u).is_file()for u in uris)
   assert not any(re.search('udf|图片来源|参考文献|zhrev:',page.get_text())for page in doc)
   if t=='sets':assert '第set 章' in doc[0].get_text()
   save(out/'STANDALONE.json',dict(uris=uris,pages=pages,missing_keys=0,empty_lists=0))
   add(keyed('lists'),ed,'corrected source links and heading scope',t,evidence+'/STANDALONE.json '+sha(out/'STANDALONE.json'),f'{len(uris)} linked source names correspond to the English files read in translation. '+('The initial heading now uses its chapter key and no empty list remains.' if t=='sets' else 'The section output omits both vacant lists and the linked name has no job suffix.'))
 z=dict(target=t,pdf=pdf.name,sha256=sha(pdf),bytes=pdf.stat().st_size,pages=pages,log_pages=int(last[1]),original_log_sha256=sha(p('.log')),engine_log=sha(p('.log')),saved_log_sha256=sha(out/p('.log').name),recorder_sha256=sha(p('.fls')),passes=len(runs),build_manifest_sha256=sha(out/'build-input.tsv'),saved_console_sha256=sha(out/'console.log'),console_sha256=sha(console),coverage=len(units),unique_coverage_units=len(units),defIff=tag,defIff_tag_set=tag,xdv_sha256=sha(p('.xdv')),converter_sha256=sha(folder/'converter'),**flags)
 save(out/'NATIVE.json',z)
 add(keyed('log'),ed,'TeX convergence and final pass',t,evidence+'/NATIVE.json '+sha(out/'NATIVE.json'),f'{stem} converged after {len(runs)} TeX passes. Final log {z["engine_log"]} reports {pages} pages, no errors, missing characters, unresolved references or citations, duplicate labels or outstanding reruns. Largest excess {flags["max_pt"]} pt.')
 add(keyed('inputs'),ed,'TeX edition input identity',t,evidence+'/BINDINGS.tsv '+sha(out/'BINDINGS.tsv'),f'{len(actual)} paths in {stem} were checked against the isolated copy and the working edition or generated revision record. {len(units)} translated units were opened across {len(runs)} passes.')
 (folder/'CONVERGED').write_text(sha(out/'NATIVE.json')+'\n')
def drivers(ed,base,units,ctrl,audit):
 data=obj(base/'COVERAGE.json');rows=[]
 groups=collections.Counter()
 for u in data['units']:
  name=u['path'];assert name in units
  yes=bool(re.search(r'^\\documentclass',(base/name).read_text(),re.M))
  if yes:groups[u['heading']]+=1
  rows.append((u['id'],name,u['heading'],u['sha256'],yes,True))
 write(ctrl/'DRIVERS.tsv','id file heading sha256 make_everything recorder_and_completion',rows)
 assert sum(groups.values())==720
 add('tex-drivers',ed,'recursive Makefile inventory','complete','records/'+ed+'/toolchain/DRIVERS.tsv '+sha(ctrl/'DRIVERS.tsv')+', coverage audit '+audit,'Every one of the 722 expected units completed with matching hashes. The recursive recipe discovers 720 document classes, distributed as '+', '.join(k+' '+str(v)for k,v in groups.items())+'. The README names two reader jobs and the sets and basics examples.')
if __name__=='__main__':native(*sys.argv[1:])


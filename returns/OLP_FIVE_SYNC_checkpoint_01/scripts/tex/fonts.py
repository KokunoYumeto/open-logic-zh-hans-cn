# SPDX-License-Identifier: MIT
"""Reconcile recorder, XDV font maps, opened files, names and PDF resources."""
from print import *
from installation import location
from fontTools.ttLib import TTFont
import collections,fitz,functools
@functools.lru_cache(None)
def digest(p):return sha(p)
@functools.lru_cache(None)
def metadata(p,i):
 if p.suffix.lower()=='.pfb':
  name=re.search(rb'/FontName\s*/([A-Za-z0-9._-]+)',p.read_bytes())
  assert name,p.name
  return '',name[1].decode(),''
 if p.suffix.lower()not in ('.ttc','.otc','.otf','.ttf'):return '','',''
 with TTFont(p,fontNumber=i,lazy=True) as source:
  family=source['name'].getDebugName(16) or source['name'].getDebugName(1)
  ps=source['name'].getDebugName(6)
  cff=source['CFF '].cff.fontNames[0] if 'CFF 'in source else ''
  return family,ps,cff
def lookup(p,ed,base):
 if p.is_relative_to(base.resolve()):
  rel=p.relative_to(base.resolve())
  assert digest(Path('work/locale')/ed/rel)==digest(p)
  return 'edition/'+str(rel)
 return location(p)
def named(ed):
 return {'zh-Hans':['Noto Serif CJK SC','Noto Sans CJK SC','TeX Gyre Heros','TeX Gyre Cursor','TeX Gyre Pagella']}[ed]
head='edition job stage source sha256 bytes suffix index family postscript cff passes native_open reader_open native_resources linked_resources'
def selected(ed):
 os.environ.update(obj('runtime/tex-env.json'));out=[]
 for family in named(ed)+[k+':style=Bold'for k in named(ed)if 'CJK'in k]:
  path,idx=sp.check_output(['fc-match','-f','%{file}\t%{index}',family],text=True).split('\t')
  p=Path(path);i=int(idx);f,n,c=metadata(p,i)
  assert f==family.split(':',1)[0],(family,f)
  out.append([family,location(p),digest(p),i,n,c])
 return out
def inventory(ed,t,stage=None):
 folder,base,cwd,main,stem=targets(ed,t,'temp/tex/'+stage if stage else None)
 files=collections.defaultdict(set)
 supported={'.otf','.ttf','.ttc','.otc','.pfb','.pfa','.afm','.ofm','.vf','.tfm','.enc','.map','.pfm','.pk','.gf'}
 def include(path,s):
  p=Path(path)
  if p.suffix.lower() not in supported:return
  q=(cwd/p).resolve()
  assert q.is_file(),p.name
  files[q].add(s)
 for q in sorted((folder/'passes').glob('*/*.fls'))+[cwd/(stem+'.fls')]:
  for line in q.read_text(errors='replace').splitlines():
   if line.startswith('INPUT '):include(line[6:],q.parent.name if q.parent!=cwd else 'last')
 idx=collections.defaultdict(set)
 linked=(folder/'reader-console').is_file()
 if stage is None:assert linked
 pdfs={};traces=[]
 for channel,tr,suffix in [('native','converter','.pdf'),('reader','reader-console','-linked.pdf')]:
  if channel=='reader'and not linked:continue
  txt=(folder/tr).read_text(errors='replace')
  for n in set(re.findall(r'kdebug:fopen\((.*?), [rwb+]+\) => 0x',txt)):include(n,channel)
  for n,i in re.findall(r'<NATIVE-FONTMAP:([^>\n]+?\.(?:ttc|ttf|otc|otf))/(\d+)/',txt):
   path=(cwd/n).resolve()
   assert channel in files[path]
   idx[path].add(int(i))
  p=cwd/(stem+suffix)
  with fitz.open(p)as doc:
   resources=set((f[0],f[3])for pg in doc for f in pg.get_fonts(full=True))
   names={x:re.sub(r'-Identity-[HV]$','',re.sub(r'^[A-Z]{6}\+','',s))for x,s in resources}
   assert all(doc.extract_font(x)[3]for x in names),t
  pdfs[channel]=names
  traces.append([ed,t,stage or 'production',channel,sha(p),sha(folder/tr),len(names)])
 if linked:assert collections.Counter(pdfs['native'].values())==collections.Counter(pdfs['reader'].values())
 matched=collections.defaultdict(dict);rows=[]
 families={name:(h,j)for name,p,h,j,n,c in selected(ed)}
 for p in sorted(files,key=lambda p:lookup(p,ed,base)):
  for i in sorted(idx[p]or{0}):
   f,n,c=metadata(p,i)
   if 'CJK'in f or 'CJK' in n:
    key=f+(':style=Bold' if '-Bold'in n else '')
    assert key in families and families[key]==(digest(p),i),(t,p.name,i,f)
   if f and p in idx:assert f in families,(f,p.name)
   bound=[]
   for mode in ('native','reader'):
    xrefs=[]
    for x,name in pdfs.get(mode,{}).items():
     if name in {n,c} and name:
      assert mode in files[p],(t,p.name,mode)
      assert x not in matched[mode] or matched[mode][x]==(digest(p),i),(t,name)
      matched[mode][x]=(digest(p),i);xrefs.append(x)
    bound.append(','.join(map(str,sorted(xrefs))))
   rows.append([ed,t,stage or 'production',lookup(p,ed,base),digest(p),p.stat().st_size,p.suffix,i if n else '',f,n,c,','.join(sorted(files[p]-{'native','reader'})),'native'in files[p],'reader'in files[p],*bound])
 for mode in pdfs:
  missing=set(pdfs[mode])-set(matched[mode])
  assert not missing,(t,mode,[(x,pdfs[mode][x])for x in missing])
 path=D/ed/'toolchain'/'fonts'/((stage or 'production')+'_'+t)
 f=path.with_suffix('.tsv');tr=path.with_suffix('.proof.tsv')
 write(f,head,rows)
 write(tr,'edition job stage channel pdf_sha256 converter_sha256 embedded_subsets',traces)
 if stage is None:
  dest=R/'releases'/ed/'builds'/t/'FONTS.tsv';shutil.copy2(f,dest)
 add('tex-fonts-'+(stage or 'production')+'-'+t,ed,'font files and embedded outlines',t,str(f.relative_to(R))+' '+sha(f)+' plus '+tr.name+' '+sha(tr),f'{stage or "Final"} {t} opened {len(files)} font resources. All {len(matched["native"])} embedded native font resources resolve to traced outline files.'+(' The linked resource names and multiplicities agree.' if linked else ' This control used the ordinary converter.'))
 print(stage,t,len(rows),len(matched['native']))
def combine(ed):
 folder=D/ed/'toolchain'/'fonts'
 write(D/ed/'toolchain'/'FAMILIES.tsv','family source sha256 index postscript cff',selected(ed))
 parts=[p for p in folder.glob('*.tsv') if not p.name.endswith('.proof.tsv')]
 out=D/'toolchain'/('FONTS_'+ed+'.tsv')
 write(out,head,[list(r.values())for part in sorted(parts)for r in read(part)])
 write(D/'toolchain'/'FONTS.tsv',head,[list(r.values())for p in sorted(out.parent.glob('FONTS_*.tsv'))for r in read(p)])
if __name__=='__main__':
 ed,*args=sys.argv[1:]
 measure(ed+' font files and PDF subset tracing '+','.join(args))
 for key in args:
  if key=='trial':
   for stage in ('trial-zh-Hans','check-zh-Hans','faces-zh-Hans','sans-control','sans-adjusted'):
    for t in (('sets','basics')if stage.endswith(ed)else('complete','debug')):inventory(ed,t,stage)
  else:inventory(ed,key)
 combine(ed)


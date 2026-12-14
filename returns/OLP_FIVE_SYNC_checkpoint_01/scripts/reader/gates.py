# SPDX-License-Identifier: MIT
"""Validate every final page against the converter and the independent native print."""
from xdv import *
from pathlib import PurePosixPath
import gzip,fitz,shutil,re,outline
from PIL import Image,ImageDraw
from urllib.parse import unquote
prefix='https://github.com/OpenLogicProject/OpenLogic/blob/'
def digest(v):return hashlib.sha256(v).hexdigest()
def where(ed,t,root=None):
 folder,_,cwd,_,stem=tex.targets(ed,t,root)
 d=R/'releases'/ed/'builds'/t
 return folder,cwd,stem,d
marker=re.compile(r'(?<![a-zA-Z0-9_])udf(?![a-zA-Z0-9_])|-NoValue-|!!(?:[a-zA-Z]*\{|\w+\})|(?<!\w)![A-Z](?:\b|_\d)|\\(?:olimport|printtoken|ollabel|olref|begin\{|end\{)|\ufffd')
def hold(d):
 d.mkdir(exist_ok=True,parents=True);return d
def image(pg,path):
 px=pg.get_pixmap(dpi=72,alpha=False)
 px.save(str(path));return sha(path)
def sheets(book,pages,views,out):
 # Compose only requested pages in physical order. All labels outside the white page.
 rows=[]
 for i in range(0,len(pages),12):
  batch=pages[i:i+12]
  imgs=[]
  for n in batch:
   source=views/f'{n:04d}.png'
   if not source.is_file():image(book[n-1],source)
   with Image.open(source)as im:
    w=393;h=round(im.height*w/im.width)
    imgs.append(im.resize((w,h),Image.Resampling.LANCZOS))
  ns=min(4,len(batch))
  h=max(pic.height for pic in imgs)+20
  panel=Image.new('RGB',((w+4)*ns,h*((len(batch)+ns-1)//ns)),'#b8bdc2')
  drawing=ImageDraw.Draw(panel)
  for idx,(n,im) in enumerate(zip(batch,imgs)):
   x,y=idx%ns*(w+4)+2,idx//ns*h
   drawing.text((x+1,y+1),str(n),fill='black',font_size=14)
   panel.paste(im,(x,y+18))
  dest=out/f'{batch[0]:03d}-{batch[-1]:03d}.png'
  panel.save(dest)
  rows.append([dest.name,','.join(map(str,batch)),sha(dest),panel.width,panel.height])
 return rows
def prove_chain(ed,t,base,d,stem):
 native=base/(stem+'.pdf');pdf=base/(stem+'-linked.pdf');xdv=native.with_suffix('.xdv')
 cert=pdf.with_suffix('.olp-links.json.gz')
 x=obj(d/'NATIVE.json')
 assert x['sha256']==sha(native) and x['pdf']==native.name and x['xdv_sha256']==sha(xdv)
 with gzip.open(cert)as f:
  packed=f.read()
  assert not re.search(rb'/(tmp|usr|etc|workspace|home|mnt|opt|var)/|[a-zA-Z0-9._-]+@[a-zA-Z0-9.-]+\.[A-Za-z]{2,}',packed)
  proof=json.loads(packed)
 del packed
 assert proof['source_xdv_sha256']==x['xdv_sha256'] and proof['final_pdf_sha256']==sha(pdf)
 assert proof['helper_files']=={Path(y['source']).name:y['installed_sha256'] for y in read(D/ed/'reader'/('LINK_TOOLS_LONG.tsv' if t in ('complete','debug') else 'LINK_TOOLS.tsv'))}
 assert proof['status']=='pass' and proof['both_complete_byte_inverses_verified']
 a=proof['plan'];b=proof['incremental_rectangle_relation']
 assert b['all_original_stream_bytes_equal'] and b['all_unselected_original_object_fields_equal']
 with pdf.open('rb') as f:assert digest(f.read(b['exact_original_file_prefix_bytes']))==proof['marked_pdf_sha256']
 assert not a['unresolved'] and a['all_glyphs_covered_and_foreign_ink_disjoint']
 graph=a['graphic_paint_relation']
 assert graph['all_linked_XObject_enclosures_covered']
 assert all(x['inside_page'] and x['every_owned_glyph_enclosure_contained']for x in a['proposed_rectangles'] if 'owned_glyph_ordinals'in x)
 meta=proof['glyph_worker_execution_relation'];walk=[];last=0
 for row in meta['chunks']:
  low,high=row['range'];assert low==last+1 and high==min(x['pages'],low+31)
  assert not row['exit_code'] and row['complete_original_typed_chunk_inverse_equal'] and row['typed_integer_width_key_transport_inverse_equal']
  wr=base/meta['worker_directory_name']
  for key in ('report','metadata'):assert row[key+'_sha256']==sha(wr/row[key+'_name'])
  walk.append([low,high,row['exit_code'],row['report_sha256'],row['metadata_sha256'],row['retained_merged_page_rows'],row['retained_merged_pending_rows']])
  last=high
 assert meta['glyph_merge_complete'] and last==x['pages']
 write(d/'LINK_WORKERS.tsv','first last exit report_sha256 metadata_sha256 merged_pages pending_at_merge',walk)
 if (d/native.name).exists() and sha(d/native.name)!=sha(pdf):
  assert obj(d/'TITLE_INVERSE.json')['final_pdf_sha256']==sha(d/native.name)
 shutil.copyfile(pdf,d/native.name);shutil.copyfile(cert,d/native.with_suffix('.olp-links.json.gz').name)
 g={k:v for k,v in x.items()if k not in ('sha256','bytes')}
 g.update(pdf_sha256=sha(d/native.name),bytes=pdf.stat().st_size,native_sha256=sha(native),native_receipt_sha256=sha(d/'NATIVE.json'),audit_sha256=sha(cert),olp_links=True,rectangles=len(a['proposed_rectangles']),graphic_resolutions=len(graph['resolved_pending_rows']))
 outline.install(ed,t,d,pdf,cert,native,g,proof)
 return g,proof
def source(k):
 path=k.get('uri','')
 if not path.startswith(prefix):return ''
 bits=unquote(path[len(prefix):]).split('#')[0].split('/',1)
 assert len(bits)==2 and bits[0] in ('a699128f','master','a699128f273f258ed289b7219c29db3a037c4877') and '..' not in PurePosixPath(bits[1]).parts and (Path('trees/en')/bits[1]).is_file(),path
 return bits[1]
def ship(ed,t,root=None):
 job,base,stem,d=where(ed,t,root);tex.measure(f'{ed} {t} link inverses, all-page render comparisons and health checks')
 g,proof=prove_chain(ed,t,base,d,stem)
 flags=[];stats=[];mapping=[];sources=[];pages=[];bookmarks=[]
 review=hold(d/'view');pic=hold(d/'sheets')
 codes=collections.Counter()
 with fitz.open(d/g['pdf'])as book,fitz.open(base/g['pdf'])as native:
  assert len(book)==len(native)==g['pages']
  outline.validate(ed,t,g,book,native)
  for i,(depth,title,num)in enumerate(book.get_toc(),1):
   bookmarks.append([i,depth,num,digest(title.encode()),len(title)])
   if marker.search(title) or not title.strip() or num<1 or num>len(book):flags.append([num,'outline',str(i)])
  fields=proof['incremental_rectangle_relation']['all_page_fields']
  for i,(pg,before,a,b)in enumerate(zip(book,native,proof['all_marked_page_relations'],fields,strict=True),1):
   assert i==a['physical_page']==b['physical_page']
   assert a['every_RGB_byte_equal'] and a['every_text_and_texttrace_field_equal'] and a['all_original_link_records_equal']
   assert b['every_RGB_byte_equal'] and b['every_text_texttrace_and_paint_bbox_field_equal']
   assert all(q['every_other_link_field_equal']for q in b['original_link_Rect_field_inverses'])
   links=pg.get_links()
   assert a['original_links']==b['original_links']==len(b['original_link_Rect_field_inverses'])==len(before.get_links())
   assert len(links)==b['original_links']+b['added_links']
   bitmap=pg.get_pixmap(dpi=108,alpha=False)
   rgb=digest(bitmap.samples)
   assert rgb==a['RGB_sha256']==b['RGB_sha256']==digest(before.get_pixmap(dpi=108,alpha=False).samples),(i,'native mismatch')
   assert before.get_text()==pg.get_text() and before.get_texttrace()==pg.get_texttrace(),i
   ink=bitmap.width*bitmap.height-bitmap.samples.count(b'\xff\xff\xff')
   chars=[c for item in pg.get_texttrace()for c in item['chars']]
   nd=sum(c[1]==0 for c in chars)
   raw=marker.findall(pg.get_text())
   for w in pg.get_text('words'):
    for name in marker.findall(w[4]):
     if name not in raw:raw.append(name)
   outside=sum(not pg.rect.contains(fitz.Point(*c[2]))for c in chars)
   if outside:flags.append([i,'outside',outside])
   empty=not ink or (not pg.get_text().strip()and not pg.get_drawings() and not pg.get_images())
   if nd or raw or empty:flags.append([i,'ink or token',str((nd,raw,empty))])
   codes.update(notdef=nd,raw_markers=len(raw),empty_pages=int(empty),original_links=b['original_links'],extra_links=b['added_links'],links=len(links),outside=outside)
   for k in links:
    if k['kind']==fitz.LINK_GOTO and not 0<=k['page']<len(book)or not pg.rect.intersects(k['from']):flags.append([i,'destination',k['xref']])
    if k['kind']==fitz.LINK_URI:
     f=source(k)
     if f.startswith('content/'):sources.append([i,k['xref'],f,sha(Path('trees/en')/f)])
   ih=image(pg,review/f'{i:04d}.png')
   stats.append([i,len(chars),nd,len(raw),len(links),ink,72,ih,rgb])
   mapping.append([i,b['original_links'],b['added_links'],rgb,ih])
   if i%100==0:print(t,i,flush=True)
  write(d/'SOURCE_LINKS.tsv','page xref source english_sha256',sources)
  write(d/'BOOKMARKS.tsv','id level destination title_sha256 length',bookmarks)
  write(d/'PAGE_HEALTH.tsv','page glyphs notdef raw_markers links ink_pixels render_dpi image_sha256 plain_rgb108_sha256',stats)
  write(d/'LINK_PAGES.tsv','page original_links extra_links identical_rgb_108dpi_sha256 final_png_72dpi_sha256',mapping)
  write(d/'POSITION_FLAGS.tsv','page reason value',flags)
  g.update(codes)
  g.update(flagged=len(flags),bookmark_count=len(bookmarks),source_files=len({s[2]for s in sources}),equal_rgb_and_text=True)
  g['automatic_gate']=g['olp_links'] and not any(g[k]for k in ['tex_errors','missing_character','undefined_ref','undefined_citation','duplicate_label','over_2pt','notdef','raw_markers','empty_pages','flagged'])
  save(d/'GATES.json',g)
  print(t,'pages',len(book),'flags',len(flags),flags[:12],'links',len(sources),g['automatic_gate'],flush=True)
  if t!='debug':pages=list(range(1,len(book)+1))
  else:
   from select_debug import select_debug
   pages=select_debug(ed,d,book,sources,flags)
  write(d/'VIEWS.tsv','page image_sha256',[[i,stats[i-1][-2]]for i in pages])
  table=sheets(book,pages,review,pic)
  write(d/'SHEETS.tsv','sheet pages image_sha256 width height',table)
 assert g['automatic_gate'],t
 return g
if __name__=='__main__':ship(*sys.argv[1:])

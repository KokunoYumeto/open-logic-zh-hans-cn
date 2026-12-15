#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Reproduce Chinese release link geometry and reviewed PDF bookmark titles.

Uses the pinned helper snapshot supplied with the accepted English input.
That untracked helper directory is not part of a fresh upstream Git checkout. It changes no
printed page. Assertions verify stream, page, glyph, link and title inverses.
"""
from pathlib import Path
import argparse, csv, gzip, hashlib, importlib.metadata, json, os, shutil, subprocess, sys, tempfile
import fitz
sys.dont_write_bytecode=True

def sha(path):
 with Path(path).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read_rows(path):
 with Path(path).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def read_pins(mode):
 rows=read_rows(Path(__file__).with_name('reader-release-helper-pins.tsv'))
 selected=[r for r in rows if r['mode']==mode]
 assert len(selected)==6 and len({r['helper'] for r in selected})==6
 return {r['helper']:(r['upstream_sha256'],r['installed_sha256']) for r in selected}

def prepare(upstream,target,long_job=False):
 tools=Path(upstream)/'locale/pnb/tools';target=Path(target);target.mkdir(parents=True,exist_ok=True)
 ledger=[]
 for p in sorted(tools.glob('olp_*.py')):
  dst=target/p.name
  code=p.read_text()
  if p.stem=='olp_link_curves':
   # Reuse the upstream cubic-aware segment parser. Reject any suspicious stationary
   # point before using the same rational endpoint tangent and join calculations.
   code=code.replace('for command, subsegment, points in quad.segments(outline):',
       'from olp_link_geometry import segments as exact_segments\n    for command, subsegment, points in exact_segments(outline):')
   key='def stationary(points):'
   assert code.count(key)==1
   code=code.replace(key,key+'''
    if len(points)==4:
        # Derivative divided by three in Bernstein form. One strictly positive
        # (or strictly negative) coordinate on each open dyadic segment suffices.
        def verify(a,b,c,n):
            if any((min(v)>=0 and max(v)>0) or (min(v)<0 and max(v)<=0)
                   for v in zip(a,b,c)):
                return
            mid=lambda r,s: tuple((u+v)/2 for u,v in zip(r,s))
            d,e=mid(a,b),mid(b,c)
            z=mid(d,e)
            assert n<32 and any(z), ('unresolved cubic derivative',a,b,c)
            verify(a,d,z,n+1)
            verify(z,e,c,n+1)
        v=[tuple(y-x for x,y in zip(a,b)) for a,b in zip(points,points[1:])]
        verify(*v,0)
        return None
''')
  if p.stem=='olp_link_geometry':
   key="        elif op == 'Td':"
   assert code.count(key)==1
   code=code.replace(key,"        elif op == 'Tm':\n            assert inside and len(values)==6\n            tm=tlm=tuple(values)\n"+key)
  if p.stem=='olp_link_rectangles':
   if long_job:
    # Reuse identical user-space bounds within this one document and this one
    # chunk. The geometry key contains font, glyph code and all linear stroke
    # parameters. Placement and the current CTM are applied to each occurrence.
    assert code.count("        geometry.linear_cache.clear()")==1
    code=code.replace("        geometry.linear_cache.clear()", "        if len(geometry.linear_cache)>8192:geometry.linear_cache.clear()")
   a=code.index('    for first in range(1, limit + 1, 32):')
   b=code.index('        closed = subprocess.run(command)',a)
   c=code.index('        entry =',b)
   prefix=code[a:code.index('        command = [',a)]
   code=code[:a]+'''    from concurrent.futures import ThreadPoolExecutor
    queue={}
    pool=ThreadPoolExecutor(max_workers=int(os.environ.get('READER_WORKERS','3')))
'''+code[a:b]+'''        queue[first]=pool.submit(subprocess.run,command)
'''+prefix+'''        closed=queue[first].result()
'''+code[c:]
   code=code.replace("    execution.update({'glyph_merge_complete':","    pool.shutdown(wait=True)\n    execution.update({'glyph_merge_complete':")
  compile(code,p.name,'exec')
  if not dst.exists() or dst.read_text()!=code:
   staging=dst.with_suffix('.'+str(os.getpid()));staging.write_text(code);staging.replace(dst)
  ledger.append((p,sha(p),sha(dst)))
 assert len(ledger)==6
 pins=read_pins('long' if long_job else 'short')
 assert {p.name:(before,after) for p,before,after in ledger}==pins, 'Accepted English helper or release adapter differs from its pinned bytes'
 return (target/'olp_xdv_links.py').resolve()

def apply(pdf,output,changes):
 rows=[];lookup={}
 shutil.copyfile(pdf,output)
 with fitz.open(output)as doc:
  seq=doc.get_toc(False)
  for c in changes:
   i=int(c['index']);branch,title,page,item=seq[i-1];xref=item['xref']
   nxt=c['new']
   assert 1<=i<=len(seq) and title==c['old'] and title!=nxt and nxt.strip() and xref not in lookup,(i,title,c)
   assert doc.xref_get_key(xref,'Title')==('string',title)
   old=doc.xref_object(xref)
   lookup[xref]=(i,old)
   doc.xref_set_key(xref,'Title',fitz.get_pdf_str(nxt))
   assert doc.xref_get_key(xref,'Title')==('string',nxt)
   seq[i-1][1]=nxt
   rows.append((i,xref,page,branch,hashlib.sha256(old.encode()).hexdigest(),hashlib.sha256(doc.xref_object(xref).encode()).hexdigest()))
  doc.save(output,incremental=True,no_new_id=True,encryption=fitz.PDF_ENCRYPT_KEEP)
 original_size=pdf.stat().st_size
 with output.open('rb')as f:assert hashlib.sha256(f.read(original_size)).hexdigest()==sha(pdf)
 with fitz.open(pdf)as base,fitz.open(output)as final:
  assert len(base)==len(final) and final.get_toc(False)==seq
  added=final.xref_length()-base.xref_length()
  assert added in (0,1)
  if added:
   assert final.xref_get_key(base.xref_length(),'Type')==('name','/XRef')
  for k in ('Root','ID','Info','Encrypt'):assert base.xref_get_key(-1,k)==final.xref_get_key(-1,k)
  streams=0
  def raw(doc,x):return doc.xref_object(x,compressed=True,ascii=True)
  for x in range(1,base.xref_length()):
   assert final.xref_is_stream(x)==base.xref_is_stream(x)
   if base.xref_is_stream(x):
    assert base.xref_stream_raw(x)==final.xref_stream_raw(x);streams+=1
   if x in lookup:
    assert raw(base,x)!=raw(final,x)
    # Invert the single selected string in memory, preserving the uploaded object.
    val=base.xref_get_key(x,'Title')[1]
    final.xref_set_key(x,'Title',fitz.get_pdf_str(val))
   assert raw(base,x)==raw(final,x),('object mismatch after inverse',x)
  assert final.get_toc(False)==base.get_toc(False)
  return rows,dict(added_cross_reference_streams=added,unchanged_physical_pages=len(base),title_count=len(rows),xref_slots=base.xref_length(),stream_count=streams,rectangle_input_bytes=original_size,rectangle_input_sha256=sha(pdf),final_pdf_sha256=sha(output),all_stream_bytes_equal=True,all_objects_equal_after_title_inverse=True,all_navigation_actions_equal=True,complete_input_prefix_verified=True)

def main():
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--upstream',type=Path,required=True,help='Accepted English OpenLogic checkout at a699128f')
 parser.add_argument('--target',choices=['complete','debug','sets','basics'],required=True)
 parser.add_argument('--xdv',type=Path,required=True)
 parser.add_argument('--output',type=Path,required=True)
 parser.add_argument('--titles',type=Path,help='Reviewed title table; otherwise use the table shipped for this target, if present')
 parser.add_argument('--skip-titles',action='store_true',help='Produce the linked intermediate for a separately recorded title-inverse check')
 parser.add_argument('--keep-worker-evidence',action='store_true',help='Retain per-chunk proof outputs beside the PDF for independent certificate checking')
 parser.add_argument('--workers',type=int,default=3)
 args=parser.parse_args()
 assert __debug__ and 1<=args.workers<=32
 for requirement in Path(__file__).with_name('requirements-release-reader.txt').read_text().splitlines():
  if requirement and not requirement.startswith('#'):
   package,version=requirement.split('==',1)
   assert importlib.metadata.version(package)==version, 'Release converter dependency differs: '+package
 upstream=args.upstream.resolve();source=args.xdv.resolve();output=args.output.resolve()
 assert source.is_file() and source.suffix.lower()=='.xdv' and source!=output
 assert (upstream/'sty/open-logic.sty').is_file()
 output.parent.mkdir(parents=True,exist_ok=True)
 titles=args.titles or Path(__file__).with_name('reader-release-titles-'+args.target+'.tsv')
 changes=read_rows(titles) if titles.is_file() and not args.skip_titles else []
 env=dict(os.environ);env.update(READER_WORKERS=str(args.workers),PYTHONDONTWRITEBYTECODE='1')
 with tempfile.TemporaryDirectory(prefix='.reader-release-',dir=output.parent) as scratch:
  scratch=Path(scratch);helper=prepare(upstream,scratch/'helpers',args.target in ('complete','debug'))
  linked=scratch/(output.stem+'-linked.pdf')
  subprocess.run([sys.executable,'-B',str(helper),'--kpathsea-debug','4','-vv','-o',str(linked),str(source)],env=env,check=True)
  certificate=linked.with_suffix('.olp-links.json.gz')
  with gzip.open(certificate,'rt',encoding='utf8') as f:proof=json.load(f)
  assert proof['status']=='pass' and proof['final_pdf_sha256']==sha(linked)
  if args.keep_worker_evidence:
   workers=proof['glyph_worker_execution_relation']['worker_directory_name']
   assert Path(workers).name==workers
   shutil.copytree(scratch/workers,output.parent/workers)
  if changes:
   rows,inverse=apply(linked,output,changes)
   inverse['titles_sha256']=sha(titles)
   inverse['original_certificate_sha256']=sha(certificate)
   proof.update(final_pdf_sha256=sha(output),outline_title_extension=inverse)
   output.with_suffix('.title-inverse.json').write_text(json.dumps(inverse,ensure_ascii=False,indent=2)+'\n')
  else:shutil.copyfile(linked,output)
  output.with_suffix('.olp-links.json.gz').write_bytes(gzip.compress(json.dumps(proof,ensure_ascii=True,separators=(',',':')).encode()+b'\n',mtime=0))
 print(args.target,output.name,sha(output),'release link and title inverses passed')
if __name__=='__main__':main()

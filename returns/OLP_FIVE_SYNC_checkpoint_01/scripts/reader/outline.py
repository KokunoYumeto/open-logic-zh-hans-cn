# SPDX-License-Identifier: MIT
"""Incrementally adjust only designated outline Title strings, proving full inverses."""
import sys,fitz,gzip,hashlib,shutil
sys.path.insert(0,'run/scripts')
from events import *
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
def install(ed,t,d,pdf,cert,native,g,proof):
 changes=D/ed/'reader'/('TITLES_'+t+'.tsv')
 if not changes.exists():return
 work=read(changes)
 if not work:return
 receipt=d/'TITLES.tsv';final=d/native.name
 rows,tests=apply(pdf,final,work)
 write(receipt,'index xref page level old_object_sha256 new_object_sha256',rows)
 tests.update(titles_sha256=sha(changes),checks_sha256=sha(receipt),original_certificate_sha256=sha(cert))
 save(d/'TITLE_INVERSE.json',tests)
 g.update(linked_before_titles_sha256=g['pdf_sha256'],pdf_sha256=sha(final),bytes=final.stat().st_size,titles=len(rows),title_inverse_sha256=sha(d/'TITLE_INVERSE.json'))
 assert proof['final_pdf_sha256']==tests['rectangle_input_sha256']==g['linked_before_titles_sha256']
 proof.update(final_pdf_sha256=sha(final),outline_title_extension=tests)
 certificate=final.with_suffix('.olp-links.json.gz')
 certificate.write_bytes(gzip.compress(json.dumps(proof,ensure_ascii=True,separators=(',',':')).encode()+b'\n',mtime=0))
 g['audit_sha256']=sha(certificate)
def validate(ed,t,g,book,native):
 full=native.get_toc();changes=D/ed/'reader'/('TITLES_'+t+'.tsv')
 if g.get('titles'):
  for c in read(changes):
   i=int(c['index']);assert full[i-1][1]==c['old']
   full[i-1][1]=c['new']
 assert book.get_toc()==full
if __name__=='__main__'and sys.argv[1]=='--pilot':
 ed=sys.argv[2];d=R/'releases'/ed/'builds/sets';x=d/obj(d/'GATES.json')['pdf'];y=Path('temp/reader')/ed/'check.pdf'
 with fitz.open(x)as book:old_title=book.get_toc()[0][1]
 _,receipt=apply(x,y,[dict(index=1,old=old_title,new=old_title+'修订')])
 out=D/ed/'reader/TITLE_CONTROL.json';save(out,receipt)
 add('reader-outline-control',ed,'one-title control on an isolated chapter copy','sets',str(out.relative_to(R))+' '+sha(out),'Restoring the first bookmark title gives object equality throughout the original chapter. The extra object in the test is the incrementally written cross-reference stream. The original reader remains byte-identical.')

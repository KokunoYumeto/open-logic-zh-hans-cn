# SPDX-License-Identifier: MIT
"""Compare typed reports for a known chapter on both local converter variants."""
from gates import *
def compare(ed):
 job,base,stem,d=where(ed,'sets')
 tex.measure(ed+' sets chunk-local glyph cache cross-check')
 pilot=hold(Path('temp/reader')/ed/'cache')
 original=d/(stem+'.pdf')
 p=json.loads(gzip.decompress((d/(stem+'.olp-links.json.gz')).read_bytes()))
 native=pilot/'marked.pdf'
 native.write_bytes(original.read_bytes()[:p['incremental_rectangle_relation']['exact_original_file_prefix_bytes']])
 assert sha(native)==p['marked_pdf_sha256']
 last=len(p['all_marked_page_relations'])
 assert last<=32
 over=prepare(ed,True).with_name('olp_link_rectangles.py')
 result=pilot/'report.json.gz';meta=pilot/'metadata.json'
 subprocess.run([sys.executable,'-B',str(over),'--glyph-worker',str(native),'1',str(last),str(result),str(meta)],check=True)
 ref=p['glyph_worker_execution_relation']['chunks'][0]
 digest_report=digest(gzip.decompress(result.read_bytes()))
 assert digest_report==ref['report_uncompressed_sha256']==obj(meta)['report_uncompressed_sha256']
 assert obj(meta)['pending']==ref['retained_merged_pending_rows']
 cert=D/ed/'reader/REUSE.json'
 save(cert,dict(reference_pdf=sha(original),reference_marked_pdf=sha(native),old_worker=p['helper_files'][over.name],current_worker=sha(over),pages=last,counts=obj(meta)['counts'],original_typed_report=ref['report_uncompressed_sha256'],new_typed_report=digest_report,identical=True))
 add('reader-cache-check',ed,'bound reuse in 32-page workers','sets',str(cert.relative_to(R))+' '+sha(cert),f'The typed reports agree byte for byte for {last} pages, including {obj(meta)["counts"]["glyphs"]} glyphs. Only the unplaced bounds and outlines of fully matching glyph keys are reusable. Each placement and transform is applied separately.')
 print(cert,digest_report)
if __name__=='__main__':compare(sys.argv[1])

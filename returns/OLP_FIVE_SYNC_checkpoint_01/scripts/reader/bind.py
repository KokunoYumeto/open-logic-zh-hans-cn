# SPDX-License-Identifier: MIT
"""Bind physical views, including findings, without overwriting an existing verdict."""
from gates import *
def bind(ed,t,root=None):
 job,base,stem,d=where(ed,t,root)
 g=obj(d/'GATES.json');pdf=d/g['pdf']
 ph=sha(pdf)
 from preview import recheck
 recheck(ed,t,d,g)
 assert ph==g['pdf_sha256'] and g['automatic_gate']
 notes={}
 for p in sorted((job/'review').glob('notes*.txt')):
  for line in p.read_text().splitlines():
   if not line.strip():continue
   n,v=line.strip().split(' ',1)
   assert int(n)not in notes and v.strip(),line
   notes[int(n)]=v.strip()
 views=read(d/'VIEWS.tsv');expected=[int(x['page'])for x in views]
 assert sorted(notes)==expected,(sorted(set(notes)^set(expected)))
 assert len(set(notes.values()))==len(expected)
 if t!='debug':assert expected==list(range(1,g['pages']+1))
 idx=[]
 for r in read(d/'SHEETS.tsv'):
  assert r['image_sha256']==sha(d/'sheets'/r['sheet'])
  idx.extend(int(i)for i in r['pages'].split(','))
 assert idx==expected
 file=d.parents[1]/('PAGE_RECORDS_'+t+'.tsv')
 rows=[]
 for r in views:
  n=int(r['page']);h=sha(d/'view'/f'{n:04d}.png');assert h==r['image_sha256']
  v=notes[n]
  verdict='finding'if v.lower().startswith('finding')else 'pass'
  rows.append([ed,pdf.name,ph,n,h,v,verdict])
 if file.exists():assert read(file)==[dict(zip('edition pdf pdf_sha256 page image_sha256 observations verdict'.split(),map(str,x)))for x in rows]
 else:write(file,'edition pdf pdf_sha256 page image_sha256 observations verdict',rows)
 tag=t+'-'+ph[:12]
 add('reader-link-'+tag,ed,'link and glyph ownership',t,f"{d.relative_to(R)}/LINK_PAGES.tsv and {g['audit_sha256']}","All "+str(g['original_links'])+" native actions are accounted for. The "+str(g['rectangles'])+" owned regions preserve the printed "+str(g['pages'])+" pages for "+pdf.name+" and leave no foreign ink unresolved.")
 add('reader-health-'+tag,ed,'text, positions and page ink',t,f"{d.relative_to(R)}/PAGE_HEALTH.tsv and POSITION_FLAGS.tsv, PDF "+ph, f"{g['pages']} nonempty pages, {g['links']} usable link rectangles and {g['bookmark_count']} outline entries for {pdf.name}. Every page has the same RGB samples as its native print at 108 dpi, with no missing glyphs or exposed markers.")
 if g.get('titles'):
  cert=obj(d/'TITLE_INVERSE.json')
  assert cert['final_pdf_sha256']==ph
  add('reader-title-'+tag,ed,'title-only incremental update',t,str((d/'TITLE_INVERSE.json').relative_to(R))+' '+sha(d/'TITLE_INVERSE.json'),f"The {cert['title_count']} selected outline entries changed names only. Reversing these strings restored every one of the {cert['xref_slots']-1} original object slots, and all {cert['stream_count']} existing streams already had identical bytes.")
 if t=='debug':
  trig=read(d/'DIAGNOSTIC_TRIGGER.tsv')
  assert sorted(set(int(x['page']) for x in trig))==expected
  units=read(d/'DIAGNOSTIC_UNITS.tsv')
  add('reader-triggers-'+tag,ed,'diagnostic selection','diagnostic reader',str((d/'DIAGNOSTIC_TRIGGER.tsv').relative_to(R))+' '+sha(d/'DIAGNOSTIC_TRIGGER.tsv'),f"{len(set(x['unit']for x in units))} repaired source files checked against the diagnostic recorder. Final traces and repairs generated {len(trig)} reasons leading to {len(expected)} distinct physical views out of {g['pages']}.")
 for _,p,_,n,h,v,status in rows:
  add('reader-view-'+tag+'-'+str(n),ed,'physical page review',p+' page '+str(n),file.relative_to(R).as_posix()+' page '+str(n)+' image '+h,v,status,review)
 results=dict(target=t,pdf=pdf.name,pdf_sha256=ph,pages=g['pages'],pages_reviewed=len(rows),findings=sum(x[-1]!='pass'for x in rows),automatic_gate=g['automatic_gate'],gates_sha256=sha(d/'GATES.json'),page_health_sha256=sha(d/'PAGE_HEALTH.tsv'),views_sha256=sha(d/'VIEWS.tsv'),sheets_sha256=sha(d/'SHEETS.tsv'),page_records_sha256=sha(file))
 results['pass']=g['automatic_gate'] and not results['findings']
 save(d/'READER_CHECKS.json',results)
 print(t,len(rows),ph,results['pass'])
if __name__=='__main__':bind(*sys.argv[1:])

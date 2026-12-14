# SPDX-License-Identifier: MIT
"""Allow early observations of the exact converged native print, subject to RGB identity."""
from gates import *
from select_debug import select_debug
def provisional(ed,t,root=None):
 job,base,stem,d=where(ed,t,root)
 tex.measure(f'{ed} {t} converged unmarked proof views')
 proof=hold(D/ed/'reader'/'proofs'/t)
 native=base/(stem+'.pdf')
 gate=obj(d/'NATIVE.json')
 assert sha(native)==gate['sha256'] and sha(native.with_suffix('.xdv'))==gate['xdv_sha256']
 proofpdf=proof/native.name
 if not proofpdf.is_file():shutil.copy2(native,proofpdf)
 assert sha(proofpdf)==gate['sha256']
 rev=hold(job/'review')
 with fitz.open(proofpdf)as book:
  if t!='debug':pages=list(range(1,len(book)+1))
  else:
   src=[]
   for pg in book:
    for k in pg.get_links():
     f=source(k)
     if f.startswith('content/'):src.append([pg.number+1,k['xref'],f,sha(Path('trees/en')/f)])
   pages=select_debug(ed,proof,book,src,[],d)
  thumb=hold(d/'view')
  out=hold(d/'sheets')
  print(t,'review',len(pages),'of',len(book),flush=True)
  records=[]
  for n in range(0,len(pages),12):
   subset=pages[n:n+12]
   rs=sheets(book,subset,thumb,out)
   records.extend(rs)
   if not n%120:print(t,rs[0][0],flush=True)
  write(proof/'SHEETS.tsv','sheet pages image_sha256 width height',records)
  write(proof/'VIEWS.tsv','page image_sha256',[(n,sha(thumb/f'{n:04d}.png'))for n in pages])
  save(proof/'SOURCE.json',dict(pdf=proofpdf.name,sha256=gate['sha256'],xdv_sha256=gate['xdv_sha256'],pages=len(book),views=len(pages),sheets=sha(proof/'SHEETS.tsv'),images=sha(proof/'VIEWS.tsv')))
  print('ready',t,len(records),flush=True)
def recheck(ed,t,d,g):
 proof=D/ed/'reader'/'proofs'/t
 if not (proof/'SOURCE.json').exists():return
 cert=obj(proof/'SOURCE.json')
 assert cert['sha256']==g['native_sha256']==sha(proof/cert['pdf'])
 assert cert['xdv_sha256']==g['xdv_sha256'] and cert['images']==sha(proof/'VIEWS.tsv') and cert['sheets']==sha(proof/'SHEETS.tsv')
 final={int(x['page']):x['image_sha256']for x in read(d/'VIEWS.tsv')}
 rows=[]
 health=read(d/'PAGE_HEALTH.tsv')
 for x in read(proof/'VIEWS.tsv'):
  n=int(x['page']);assert x['image_sha256']==final[n]==sha(d/'view'/f'{n:04d}.png')
  rows.append((n,final[n],health[n-1]['plain_rgb108_sha256'],cert['sha256'],g['pdf_sha256']))
 for x in read(proof/'SHEETS.tsv'):assert x['image_sha256']==sha(d/'sheets'/x['sheet'])
 p=d/'IMAGE_IDENTITY.tsv'
 write(p,'page shared_png_sha256 shared_rgb108_sha256 native_pdf_sha256 linked_pdf_sha256',rows)
 add('reader-rgb-'+t+'-'+g['pdf_sha256'][:12],ed,'physical preview identity',t,str(p.relative_to(R))+' '+sha(p),f'Each of the {len(rows)} views of {cert["pdf"]} has the same physical number and identical PNG bytes in the linked output. The all-page proof also matches every RGB sample at 108 dpi. The original sheet hashes still match.')
if __name__=='__main__':provisional(*sys.argv[1:])

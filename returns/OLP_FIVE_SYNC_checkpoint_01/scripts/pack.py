# SPDX-License-Identifier: MIT
"""Pack independent volumes without reading a book or an archive into memory.
Call with 01, 02, ... or final. Omitted
and superseded files remain individually visible in the checkpoint index.
"""
import sys,csv,collections,zipfile,hashlib,shutil,os,json,re,time,tempfile
from pathlib import Path
from recover import rows,sha
R=Path('run');LIMIT=95*1024**2; PIECE=87*1024**2; BLOCK=1024**2
def write(p,h,rs):
 with p.open('w',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(h.split());w.writerows(rs)
def files():
 for p in sorted(R.rglob('*')):
  if not p.is_file() or '.git' in p.parts or '__pycache__' in p.parts or p.suffix in {'.pyc','.tmp'}:continue
  assert not p.is_symlink(),p
  n=p.relative_to(R).as_posix()
  if n in ('FILE_LIST.tsv','SPLIT_FILES.tsv','CHECKPOINT_LEFT_OUT.tsv','LEFT_OUT.tsv'):continue
  yield n,p
def generated(n):
 if re.match(r"releases/[^/]+/(repo|assets)/",n):return ""
 if n.endswith('.gz') and not re.match('releases/[^/]+/builds/complete[^/]*/',n):return 'Regenerable compressed logs'
 if re.search(r'/page[-_]?\d+\.json$|/page[-_]?reports?/[^/]+\.json$',n,re.I):return 'Per-page JSON reports'
 return ''
def media(n,p):
 return p.suffix.lower() in ('.jpg','.jpeg','.png','.pdf') and n.startswith(('records/','releases/'))and '/repo/' not in n
def superseded(n,p):
 return media(n,p) and (n.startswith('records/superseded/')or '/trial/' in n or '/superseded/' in n)
def archive(num):
 final=num=='final'
 assert final or (len(num)>=2 and int(num)>0)
 label='OLP_FIVE_SYNC_'+('final' if final else 'checkpoint_'+num)
 link=Path('deliveries')/label
 directory=Path(os.environ.get('VOLUME_OUT','deliveries'))/label
 directory.mkdir(parents=True,exist_ok=False)
 if directory.resolve()!=link.resolve():
  link.symlink_to(directory.resolve(),target_is_directory=True)
 assert (R/'README.md').is_file() and (final or (R/(label+'_out.md')).is_file())
 record=R/'records/EXHIBITS.tsv'
 previous={r['sha256']:r['first_saved'] for r in rows(record)} if record.exists() else {}
 saved=[list(r.values()) for r in rows(record)] if record.exists() else []
 left=collections.defaultdict(lambda:[0,0]); data=[];parts=[];first={};piece_table=[]
 def omit(reason,size):
  left[reason][0]+=1;left[reason][1]+=size
 def claim(n,p):
  size=p.stat().st_size;h=sha(p)
  kind=generated(n)
  item=[n,size,h,'volume',n,'']
  if kind:
   item[3:]=['omitted',kind,''];omit(kind,size)
  elif superseded(n,p) and h in previous and previous[h]!=label:
   item[3:]=['earlier checkpoint',previous[h],''];omit('Replaced build images and PDFs held earlier',size)
  elif h in first and not n.startswith('releases/'):
   item[3:]=['same bytes',first[h],''];omit('Second path to identical delivered bytes',size)
  else:
   first[h]=n
   if size>PIECE:item[3:]=['pieces','SPLIT_FILES.tsv','']
  data.append(item)
  if media(n,p) and h not in previous:
   saved.append([n,size,h,label]);previous[h]=label
 for n,p in sorted(files(),key=lambda pair:('superseded/' in pair[0],pair[0])):
  if p!=record:claim(n,p)
 memo=R/'records/MEDIA_STORAGE.tsv'
 if memo.exists():
  delivered={row[0] for row in data}
  for r in rows(memo):
   n=r['path'];h=r['sha256'];size=int(r['bytes'])
   if n in delivered:continue
   assert superseded(n,Path(n)) and r['first_saved']==previous[h] and previous[h]!=label
   data.append([n,size,h,'earlier checkpoint',previous[h],''])
   omit('Replaced build images and PDFs held earlier',size)
   delivered.add(n)
 write(record,'path bytes sha256 first_saved',saved);claim(record.relative_to(R).as_posix(),record)
 left_name='LEFT_OUT.tsv' if final else 'CHECKPOINT_LEFT_OUT.tsv'
 for k in ('Regenerable compressed logs','Per-page JSON reports','Replaced build images and PDFs held earlier'):left[k]
 write(R/left_name,'category count bytes',[[k,*v] for k,v in sorted(left.items())]);claim(left_name,R/left_name)
 z=None;center=0
 def new():
  nonlocal z,center
  if z is not None:z.close()
  center=0
  parts.append(directory/f'{label}_part{len(parts)+1}.zip')
  z=zipfile.ZipFile(parts[-1],'x',compression=zipfile.ZIP_DEFLATED,compresslevel=4)
 def put(filepath,n,size,offset=0):
  nonlocal center
  margin=size+size//500+2*len(n.encode())+1024
  if z is None or z.fp.tell()+center+margin+4096>LIMIT:new()
  center+=128+len(n.encode())
  h=hashlib.sha256()
  info=zipfile.ZipInfo.from_file(filepath,arcname=n)
  info.file_size=size
  info.compress_type=zipfile.ZIP_STORED if filepath.suffix.lower() in ('.pdf','.png','.jpg','.jpeg','.zip','.gz') else zipfile.ZIP_DEFLATED
  info._compresslevel=4
  with filepath.open('rb') as f,z.open(info,'w') as out:
   f.seek(offset);remain=size
   while remain:
    chunk=f.read(min(BLOCK,remain));assert chunk
    out.write(chunk);h.update(chunk);remain-=len(chunk)
  assert z.fp.tell()+center+64<=LIMIT
  return h.hexdigest(),str(len(parts))
 for item in data:
  n,size,h,source,stored,_=item
  if source=='volume':
   raw,vol=put(R/n,n,size)
   assert raw==h,(n,'changed while archiving')
   item[5]=vol
  elif source=='pieces':
   hashes=[]
   for i,offset in enumerate(range(0,size,PIECE),1):
    part=f'parts/{h}.{i:04d}'
    numbytes=min(PIECE,size-offset)
    raw,vol=put(R/n,part,numbytes,offset)
    piece_table.append([n,part,offset,numbytes,raw,vol])
    hashes.append(vol)
   assert sha(R/n)==h;item[5]=','.join(hashes)
 if piece_table:
  name='SPLIT_FILES.tsv'
  write(R/name,'file piece offset bytes sha256 volume',piece_table)
  q=R/name;size=q.stat().st_size
  raw,vol=put(q,name,size);data.append([name,size,raw,'volume',name,vol])
 name='FILE_LIST.tsv';q=R/name
 write(q,'path bytes sha256 source stored_as volume',sorted(data))
 raw,vol=put(q,name,q.stat().st_size);z.close()
 if len(parts)==1:
  parts[0]=parts[0].rename(directory/(label+'.zip'))
 expected={r[0]:r[2]for r in data if r[3]=='volume'}|{r[1]:r[4]for r in piece_table}|{name:raw}
 for p in parts:
  assert 0<p.stat().st_size<=LIMIT
  with zipfile.ZipFile(p)as book:
   for e in book.infolist():
    with book.open(e) as f:assert hashlib.file_digest(f,'sha256').hexdigest()==expected.pop(e.filename),e.filename
  print(p.name,p.stat().st_size,sha(p),flush=True)
 assert not expected
 print('Manifest',vol,'entries',len(data),'zip parts',len(parts),'omissions',dict(left),flush=True)
if __name__=='__main__':archive(sys.argv[1])

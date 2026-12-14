# SPDX-License-Identifier: MIT
"""Project the reviewed 30 November index onto the verified publication register."""
from register import *
accepted='in a699128f'; kept='a recorded proposal, kept and listed'; returned='neither, returned to the accepted English'
historical={'EN-002':('482-73','115-116'),'EN-003':('482-26','524-525'),'EN-007':('483-60','117-119'),'EN-008':('483-61','129-132'),'EN-009':('E703','115-119'),'EN-010':('480-41','63-65')}
other={'EN-001':('23-24','22','The grammatical introduction preserves the stated form of the last identity inference.'),'EN-004':('109-111','98','Progress and type preservation jointly rule out stuck terms. English verb agreement introduces no different proposition.'),'EN-005':('64-65','53-54','The punctuation of the local free occurrence definition closes its own quotation. The separate same-variable requirement is carried under PR 484.'),'EN-006':('49-50','35','The custody date is May 7 in the final English and Chinese accounts.')}
focus=[('475-35','13-15'),('475-51','81'),('482-46','83-84'),('483-70','38-39'),('483-70','40-43')]
def reason_a(k,doc):
 if k in doc:return doc[k]
 d=A[k]; f=d['file'];s=d['new'].strip()
 if s.startswith('%'):return Path(f).stem+' is filed under '+', '.join(x.strip('% ')for x in s.splitlines())+' in the accepted source.'
 assert s.startswith(r'\OLEndChapterHook'),k
 return 'The '+Path(f).stem+' chapter ends with the prescribed hook.'
def bind(verify=False,log=False):
 trace,mapped,prs=build(verify)
 answers=override()
 assert set(answers)==set(range(1,len(syn)+1))
 doc={'A'+s.split()[0]:s.partition(' ')[2]for s in lines(Home/'Accepted.txt')}
 tx=collections.defaultdict(list)
 for row in trace:tx[row[4]].append(row)
 hashes={}
 def dig(f):
  if f not in hashes:hashes[f]=[sha(En/f),sha(Work/f)]
  return hashes[f]
 def get(k,z):return next(t for t in tx[k]if t[3]==z)
 repair={r['file']:r for r in read(R/'REPAIR.tsv')if r['id'] in [ed+'-'+i for i in ('doubler-target','mp-scope','tc-initial')]}
 out=[];counts=collections.Counter()
 for i,row in enumerate(syn,1):
  f=row['path'];k,v=answers[i];loc=mark_text(f,row['new'])
  cites=''; en='';zh=','.join(loc); tag=k
  if k in P or k in E:
   assert tx[k] and tx[k][0][1]==f,(i,k)
   srcs=tx[k];scored=[(min([dist(x,t[3])for x in loc]+[999]),-len(words(row['evidence'])&words(t[-1])),t)for t in srcs]
   best=min(scored); details=[t for a,b,t in scored if a==best[0] and (b==best[1]or a==0)]
   t=best[-1];verdict=kept;cites=','.join(str(t[0])for t in srcs)
   en=','.join(dict.fromkeys(t[2]for t in srcs));zh=','.join(dict.fromkeys(t[3]for t in srcs))
   why=v or ' '.join(t[-1]for t in details)
  elif k=='R':
   verdict=returned;why=v;h=repair[f]
   tag=h['id'];en=h['english_location'];zh=h['edition_location']
  elif k=='A':
   verdict=accepted;why=v
   if loc:en=','.join(project(f,x,Work,En)for x in loc)
  else:
   assert k in A and A[k]['file']==f,(i,k)
   verdict=accepted;why=v or reason_a(k,doc);en=A[k]['en'];zh=zh or A[k]['tr']
  assert why and f
  counts[verdict]+=1
  out.append([i,row['change_id'],f,en,zh,tag,cites,verdict,*dig(f),why])
 assert len(set(r[-1]for r in out))==len(out)
 for y in (crr,read(Hist/'ENGLISH_ERRATA_NEW.tsv')):
  rows=[];origin='ENGLISH_ERRATA_CARRIED'if y is crr else 'ENGLISH_ERRATA_NEW'
  for i,r in enumerate(y,1):
   id=r.get('erratum')or r['id'];f=r.get('english_file')or r['file']
   if id in historical:
    k,z=historical[id];t=get(k,z);assert t[1]==f
    rows.append([i,id,f,t[2],z,k,t[0],kept,*dig(f),t[-1]])
   else:
    en,z,why=other[id]
    rows.append([i,id,f,en,z,'A','',accepted,*dig(f),why])
  publish(Home/(origin+'_REVIEW.tsv'),'record id file english local key register_line disposition english_sha256 local_sha256 reason',rows,verify)
  if y is crr:
   assert len(y)==6
   out.extend(rows)
 publish(Home/'PROPAGATION_REVIEW.tsv','record change_id file english local key register_line disposition english_sha256 local_sha256 reason',out[:len(syn)],verify)
 publish(Home/'MESSAGE_001.tsv','key file english local register_line reason',[[k,get(k,z)[1],get(k,z)[2],z,get(k,z)[0],get(k,z)[-1]]for k,z in focus],verify)
 addenda=[]
 for k,f,t,l,m,near,code in checks():
  explicit=[r[0]for r in tx[k]];possible=[r[0]for j in near for r in tx[j]if dist(t,r[2])<=1]
  addenda.append([k,f,t,l,m,','.join(map(str,explicit)),','.join(map(str,possible)),E[k]['ids'],digest(E[k]['old']),digest(E[k]['new'])])
 publish(Home/'ERRATA_CROSSWALK.tsv','key file english projection anchor explicit_register_lines nearby_register_lines source_ids description_sha256 proposal_sha256',addenda,verify)
 print('Propagation',counts,'carried',len(crr),'total checks',len(out))
 if log:
  for t in trace:
   j,f,e,z,k,ref,src,n,*_=t
   add('prop-edit-'+str(j),ed,'retained edit '+ref,f+' '+z,'CARRIED_EDITS.tsv row '+str(j)+', English '+e+', '+src+' '+str(n)+', '+k,t[-1],kind=review)
  for j,(k,pr,h,f,e,z,rg,src,ln,why)in enumerate(prs,2):
   if not rg:add('prop-absent-'+k,ed,'reviewed PR wording',f+' English '+e,'PR_DISPOSITIONS.tsv '+str(j)+' '+pr+' hunk '+k,why,kind=review)
  for j,r in enumerate(out,1):
   i,id,f,e,z,k,cites,verdict,enhash,zhhash,why=r
   name='PROPAGATION'if j<=len(syn)else'ENGLISH_ERRATA_CARRIED'
   proof=name+'_REVIEW.tsv '+str(i+1)+' ('+id+') '+k+(' register '+str(cites) if cites else'')
   add('prop-history-'+str(j),ed,verdict,f,proof,why,kind=review)
  for j,(k,z)in enumerate(focus,2):
   t=get(k,z)
   add('prop-message-'+str(j),ed,'13 December message 001',t[1]+' '+z,'MESSAGE_001.tsv '+str(j)+' linked to register '+str(t[0]),t[-1],kind=review)
  add('prop-diff',ed,'proposal source inventory','PR 470 through 484','SOURCES.tsv 15 open heads. HEADS.tsv '+sha(PR/'HEADS.tsv'),'The six refreshed heads and nine unchanged ones account for all '+str(len(P))+' proposal hunks.')
  add('prop-errata',ed,'source errata coverage','ERRATA_FOR_RICHARD.tsv','ERRATA_CROSSWALK.tsv '+str(len(E))+' logical records. Input '+sha(Src/'ERRATA_FOR_RICHARD.tsv'),'Errata remain eligible independently of PR coverage. Exact citations are distinguished from proximity at their historical line numbers.')
  add('prop-bind',ed,'public register reconstruction',REG,sha(OUT)+' checked against CARRIED_EDITS.tsv','All '+str(len(trace))+' quoted pairs are reproduced from the current lines and linked to their own readings and source identifiers.')
  add('prop-extra',ed,'other historical English clues','ENGLISH_ERRATA_NEW.tsv','ENGLISH_ERRATA_NEW_REVIEW.tsv '+sha(Home/'ENGLISH_ERRATA_NEW_REVIEW.tsv'),'The custody date follows the current source and grammatical clues do not require new assertions. Six issues also occur in the carried index.')
if __name__=='__main__':bind('--verify'in sys.argv,'--log'in sys.argv)


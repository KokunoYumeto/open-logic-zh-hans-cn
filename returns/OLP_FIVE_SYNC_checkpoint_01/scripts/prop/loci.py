# SPDX-License-Identifier: MIT
"""Source locations by PR hunk, accepted diff, and erratum. Interpolation is solely for locating likely passages."""
import sys
sys.path.insert(0,'run/scripts')
from events import *
import difflib,bisect,functools,re,itertools
ed=os.environ.get('EDITION','zh-Hans')
En=Path('trees/en'); Base=Path('trees')/ed; Work=Path('work/locale')/ed
Home=D/ed/'proposals'; Tmp=Path('temp')/(ed+'-prop')
Home.mkdir(parents=True,exist_ok=True);Tmp.mkdir(parents=True,exist_ok=True)
Src=Path('src');PR=Src/'updated/open_pr_diffs'; Hist=Base/'evidence/sync-20261130'
@functools.cache
def raw(p):return p.read_text(encoding='utf-8-sig')if p.is_file()else ''
@functools.cache
def lines(p):return raw(p).splitlines()
def span(i,j=None):return str(i)if i==j or j==None else str(i)+'-'+str(j)
def bounds(s):
 a=re.findall(r'\d+',str(s))
 return (int(a[0]),int(a[-1]))if a else(0,0)
def grab(p,r):
 a,b=bounds(r)
 return '\n'.join(lines(p)[max(0,a-1):b])
def sm(s):return re.sub(r'[\s~]+',' ',s.strip())
def norm(s):return re.sub(r'[\s~]|(?<!\\)\{\}','',s)
def clip(s,k=160):
 s=sm(s)
 return s if len(s)<=k else s[:k//2]+' … '+s[-k//2:]
def anchors(text):
 tok=r'(?<!\\)\$(?:\\.|[^$\\]){1,400}?\$|\\(?:begin|end|ollabel|label|cite[a-z]*|olimport|olref|olfileid|iftag|iftrue|tagitem|tagprob|oliflabeldef)(?:\[[^\]]*\])*\{[^}]+\}|!![a-zA-Z^]*\{[^}]+\}|\\[a-zA-Z]+|\\\[|\\\]|[0-9]{2,}|\n[ \t]*\n'
 idx=[-1]+[m.start()for m in re.finditer('\n',text)]
 return [(norm(t.group()),bisect.bisect(idx,t.start()))for t in re.finditer(tok,text)]
@functools.cache
def matches(f,src=En,dst=Work):
 x,y=src/f,dst/f
 if not(x.is_file()and y.is_file()):return []
 p,q=anchors(raw(x)),anchors(raw(y))
 sm=difflib.SequenceMatcher(None,[a for a,l in p],[a for a,l in q],autojunk=False)
 return [(1,1)]+[(p[i+h][1],q[j+h][1])for i,j,k in sm.get_matching_blocks()for h in range(k)]+[(len(lines(x)),len(lines(y)))]
def interp(pairs,x):
 i=bisect.bisect_left(pairs,(x,0));j=bisect.bisect_right(pairs,(x,10**9))
 if i<j:return round((pairs[i][1]+pairs[j-1][1])/2)
 (a,b),(c,d)=pairs[max(0,i-1)],pairs[min(i,len(pairs)-1)]
 return b if a==c else round(b+(x-a)*(d-b)/(c-a))
def project(f,r,src=En,dst=Work):
 pairs=matches(f,src,dst)
 if not pairs:return ''
 a,b=bounds(r)
 return span(*[max(1,min(interp(pairs,i),len(lines(dst/f))))for i in(a,b)])
def parse(path,prefix,now=False):
 k=0
 for block in raw(path).split('diff --git ')[1:]:
  f=block.splitlines()[0].split(' b/',1)[-1]
  for h in re.split('^@@ ',block,flags=re.M)[1:]:
   k+=1;ls=h.splitlines()
   a,b=map(int,re.match(r'-(\d+)(?:,\d+)? \+(\d+)',ls[0]).groups())
   old=[];new=[];span0=[];span1=[];pre=[];post=[]
   for s in ls[1:]:
    if s.startswith(('+','-')):
     if s[0]=='-':old.append(s[1:]);span0.append(a+len(pre))
     else:new.append(s[1:]);span1.append(b+len(post))
    if s[:1] in (' ','-'):pre.append(s[1:])
    if s[:1] in (' ','+'):post.append(s[1:])
   key=prefix+str(k).zfill(2) if not now else 'A'+str(k)
   pos,subset,spots=(b,post,span1) if now else(a,pre,span0)
   if not spots:spots=[pos+len(subset)//2]
   content=lines(En/f)
   ix,jx=min(spots),max(spots)
   match='exact'
   if content[pos-1:pos-1+len(subset)]!=subset:
    hit=[i+1 for i in range(len(content)) if content[i:i+len(subset)]==subset]
    if len(hit)==1:
     ix+=hit[0]-pos;jx+=hit[0]-pos;match='offset'
    else:match='context'
   en=span(max(1,min(ix,len(content))),max(1,min(jx,len(content))))
   yield key,dict(file=f,en=en,tr=project(f,en),old='\n'.join(old),new='\n'.join(new),match=match)
heads=read(PR/'HEADS.tsv')
assert [x['pr']for x in heads]==['#'+str(i)for i in range(470,485)] and all(x['state']=='OPEN'for x in heads)
P={k:v for x in heads for k,v in parse(PR/('PR_'+x['pr'][1:]+'.diff'),x['pr'][1:]+'-')}
A=dict(parse(next((Src/'english').glob('DIFF*.diff')),'',True))
E={}
for n,r in enumerate(read(Src/'ERRATA_FOR_RICHARD.tsv'),1):
 f=r['file'];en=r['line_a699128f'];i,j=bounds(en)
 E['E'+str(n)]=dict(file=f,en=span(i,j),tr=project(f,span(i,j)),old=r['english_text_at_a699128f'],new=r['suggested_fix'],ids=r['source_ids'],pr=r['in_open_pr'])
syn=read(Hist/'PROPAGATION.tsv'); crr=read(Hist/'ENGLISH_ERRATA_CARRIED.tsv')
def digest(s):return hashlib.sha256(s.encode()).hexdigest()
def context(f,sp,w=3):
 a,b=bounds(sp);return span(max(1,a-w),min(len(lines(Work/f)),b+w))
def emit():
 for table,label in [(P,'PR_HUNKS'),(A,'ACCEPTED'),(E,'ERRATA')]:
  rs=[];out=[]
  for k,d in table.items():
   f=d['file'];u=d['en'];v=d['tr']
   w=context(f,v)
   out.append([k,f,u,v,d.get('match',d.get('pr')),digest(d['old']),digest(d['new'])])
   rs.extend([k+' '+f+' '+u+' ~ '+v,'- '+sm(d['old']),'+ '+sm(d['new'])])
   if w:
    a,b=bounds(w)
    rs.extend(str(i+1)+' '+s for i,s in enumerate(lines(Work/f)[a-1:b],a-1))
  write(Home/(label+'.tsv'),'key file en_lines candidate_projection context_or_link before_sha256 after_sha256',out)
  (Tmp/(label+'.txt')).write_text('\n'.join(rs)+'\n')
  print(label,len(out),collections.Counter(d.get('match')for d in table.values()),sum(not r[3] for r in out))
if __name__=='__main__':emit()


# SPDX-License-Identifier: MIT
"""Build adapters locally from the pinned English checkout. Convert a single XDV."""
import sys,importlib,subprocess
sys.path[:0]=['run/scripts','run/scripts/tex']
from events import *
tex=importlib.import_module('print')
def prepare(ed,long_job=False):
 tools=Path('trees/en/locale/pnb/tools');target=Path('temp/readertools')/(ed+('-long'if long_job else''));target.mkdir(parents=True,exist_ok=True)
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
 write(D/ed/'reader'/('LINK_TOOLS_LONG.tsv'if long_job else'LINK_TOOLS.tsv'),'source sha256 installed_sha256',ledger)
 return (target/'olp_xdv_links.py').resolve()
def convert(ed,t,root=None):
 folder,_,base,_,stem=tex.targets(ed,t,root)
 tex.measure(ed+' '+t+' XDV link ownership, 32-page worker blocks')
 env=dict(os.environ);env.update(obj('runtime/tex-env.json'));env.update(PYTHONDONTWRITEBYTECODE='1')
 cmd=[sys.executable,'-B',str(prepare(ed,t in ("complete","debug"))),'--kpathsea-debug','4','-vv','-o',stem+'-linked.pdf',stem+'.xdv']
 with (folder/'reader-console').open('wb') as f:subprocess.run(cmd,cwd=base,env=env,stdout=f,stderr=f,check=True)
 print(t,'linked',sha(base/(stem+'-linked.pdf')))
if __name__=='__main__':convert(*sys.argv[1:])

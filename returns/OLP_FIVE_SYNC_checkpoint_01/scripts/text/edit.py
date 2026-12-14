# SPDX-License-Identifier: MIT
"""Apply anchored, minimal repairs in the order in which they are logged."""
from pathlib import Path
import sys,hashlib
sys.path.insert(0,'run/scripts')
from events import *
ed=sys.argv[1]
src=Path('trees/en'); base=Path('trees')/ed; work=Path('work/locale')/ed
def loc(n):
 if isinstance(n,int):return n,n
 return n
def lines(f,n,root=src):
 a,b=loc(n)
 z=(root/f).read_text(encoding='utf-8-sig').splitlines()
 assert 1<=a<=b<=len(z),(f,n)
 return '\n'.join(z[a-1:b])
def number(n):
 a,b=loc(n);return str(a) if a==b else f'{a}-{b}'
def change(i,f,en,old,new,why,case='omitted passage',edition_line=None):
 k=ed+'-'+i
 if 'five-'+ed+'-repair-'+i in globals_dict:return
 p=work/f
 v=p.read_bytes()
 text=v.decode()
 nl='\r\n' if '\r\n' in text else '\n'
 original=text.replace('\r\n','\n')
 assert old and old!=new and original.count(old)==1,(i,old[:120],original.count(old))
 start=original.index(old);line=original[:start].count('\n')+1
 if edition_line:assert line==edition_line
 changed=original.replace(old,new,1)
 b=changed.replace('\n',nl).encode()
 assert original.replace('\n',nl).encode()==v
 w=(k,ed,f,number(en),number((line,line+old.count('\n'))),case,lines(f,en),old,new,why)
 p.write_bytes(b)
 append(R/'REPAIR.tsv',w)
 add('repair-'+i,ed,case,f+' line '+str(line),'REPAIR.tsv '+k+' matches English '+number(en)+'. Resulting file '+sha(p),why,kind=review)
def replace(i,f,en,zh,new,why,case='missing or incomplete translation'):
 change(i,f,en,lines(f,zh,base),new,why,case)
def finding(i,f,n,issue,correction,proposal,why):
 if 'five-'+ed+'-finding-'+i in old:return
 append(R/'ENGLISH_FINDINGS.tsv',(ed+'-'+i,ed,f,number(n),lines(f,n),issue,correction,proposal,why))
 add('finding-'+i,ed,'accepted source slip',f+' '+number(n),'ENGLISH_FINDINGS.tsv '+ed+'-'+i+' '+proposal,issue+' '+why,status='finding',kind=review)
globals_dict=old

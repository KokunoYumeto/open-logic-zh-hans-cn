# SPDX-License-Identifier: MIT
import sys,re,collections
from pathlib import Path
sys.path.insert(0,'run/scripts')
from events import *
def inspect(ed,target):
 s='open-logic-'+target+'-zh'
 p=Path('temp/tex')/ed/target/'locale'/'zh'
 book=(p/(s+'.out')).read_text()
 def convert(t):
  x=re.sub(r'\\([0-7]{3})',lambda m:chr(int(m[1],8)),t)
  x=re.sub(r'\\([\\()])',r'\1',x)
  return x.encode('latin-1').decode('utf-16')
 titles=[(i,m[1],convert(m[2])) for i,m in enumerate(re.finditer(r'(?m)^\\BOOKMARK \[[^]]+\]\[[^]]*\]\{([^}]+)\}\{(.*)\}\{[^}]*\}%',book),1)]
 log=(p/(s+'.log')).read_text(errors='replace')
 print(target,len(titles),collections.Counter(re.findall(r"removing .([^']+)' on input line",log)))
 write(Path('temp')/('book-'+target+'.tsv'),'index target title',titles)
 if target==sys.argv[2]:
  print(' '.join(str(i)+t for i,a,t in titles if re.search(r'[^\u4e00-\u9fff：、－，（）“”《》与。？ ]',t) or re.search(r'  |^ | $|^[的和与及或]|[和的与及或]$|[、（）]{2}',t)or len(t)<2))
if __name__=='__main__':
 for target in ('complete','debug'):inspect(sys.argv[1],target)

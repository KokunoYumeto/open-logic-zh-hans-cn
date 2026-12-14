# SPDX-License-Identifier: MIT
"""Structure, reachability and flag thresholds following the supplied audit."""
import argparse,csv,difflib,hashlib,json,posixpath,re,statistics,sys
from collections import Counter
from pathlib import Path as P
sys.dont_write_bytecode=True
ed,which=sys.argv[1:3]
base=P('trees'if which=='base' else 'work/locale')/ed
sys.path[:0]=['src/tools',str(base/'tools')]
import audit_edition_vs_master as structural, update_coverage as coverage
def extraids(s):
    return re.findall(r'\\input(?:\s*\{([^}]*)\}|\s+([^ \n%]+))',coverage.uncomment(s))
def ids(s,f):
    result=[(x.command,x.target) for x in coverage.edges(s,f)]
    for x,y in extraids(s):
        p=x or y
        p=posixpath.normpath(posixpath.join(posixpath.dirname(f),p))
        result.append(('input',p if p.endswith('.tex') else p+'.tex'))
    return result
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def fmt(c):
    return ', '.join(k+'='+str(v) for k,v in sorted(c.items()))
def audit(en,local,out,internal):
    def files(base):return {p.relative_to(base).as_posix():p for p in (base/'content').rglob('*.tex')}
    a,b=files(en),files(local)
    if not a or not b: raise ValueError('Check content roots')
    ci={u['path']:u for u in json.loads((local/'COVERAGE.json').read_text())['units']}
    out.mkdir(parents=True,exist_ok=True);internal.mkdir(parents=True,exist_ok=True)
    def write(file,heading,rows,where=out):
        with (where/(file+'.tsv')).open('w',encoding='utf8',newline='') as f:
            w=csv.writer(f,delimiter='\t',lineterminator='\n')
            w.writerow(heading.split());w.writerows(rows)
    entries=[];flagged=[];edge=[];book=[];deltas=[];occ=[];problems=[]
    for f in sorted(a.keys()|b.keys()):
        if f not in a or f not in b: problems.append([f,'no corresponding source']);continue
        s,t=a[f].read_text(encoding='utf-8-sig'),b[f].read_text(encoding='utf-8-sig')
        e,m=map(structural.count_struct,(s,t))
        for text,z in ((s,e),(t,m)):
            z['environments_full']=Counter(structural.ENV_RE.findall(coverage.uncomment(structural.body_only(text))))
            z['letters_ratio']=z['letters']
        entries.append((f,e,m))
        ei,mi=ids(s,f),ids(t,f)
        for cmd,target in sorted(set(ei+mi)):
            edge.append([f,cmd,target,ei.count((cmd,target)),mi.count((cmd,target)),int(target in a),int(target in b),ci.get(target,{}).get('id','')])
        book.append([f,sha(a[f]),sha(b[f]),ci.get(f,{}).get('id',''),len(ei),len(mi)])
    med=statistics.median(m['letters']/e['letters'] for f,e,m in entries if e['letters']>=200)
    for f,e,m in entries:
        r=(m['letters']/e['letters'])/med if e['letters'] else 1
        missing=e['environments_full']-m['environments_full'];extra=m['environments_full']-e['environments_full']
        flags=[]
        if missing:flags.append('environments')
        for k in ('items','disps','fns'):
            if e[k]>m[k]:flags.append(k)
        if e['lbls']-m['lbls']:flags.append('labels')
        if e['inlines']>=10 and m['inlines']<0.85*e['inlines']:flags.append('inlines')
        if e['paras']>=4 and m['paras']<=e['paras']-2:flags.append('paras')
        if e['letters']>=300 and r<0.72:flags.append('letters')
        flagged.append([f,e['letters'],m['letters'],round(r,4),fmt(e['environments_full']),fmt(m['environments_full']),fmt(missing),fmt(extra),*[z[k] for k in ('items','disps','fns','inlines','paras') for z in (e,m)],len(e['lbls']),len(m['lbls']),','.join(sorted(e['lbls']-m['lbls'])),','.join(flags)])
    write('STRUCTURE','file en_letters local_letters ratio_to_median en_environments local_environments missing_env extra_env en_items local_items en_displays local_displays en_footnotes local_footnotes en_inline local_inline en_paragraphs local_paragraphs en_labels local_labels label_keys_absent flags',flagged)
    write('IMPORTS','file command target en_count local_count en_exists local_exists unit',edge)
    write('INVENTORY','file en_sha256 local_sha256 unit en_dependencies local_dependencies',book)
    write('UNPAIRED','file problem',problems)
    summary={'english':len(a),'edition':len(b),'metadata':len(ci),'unpaired':len(problems),'median':med,'flags':dict(Counter(k for x in flagged for k in x[-1].split(',') if k)),'files_flagged':sum(bool(v[-1]) for v in flagged),'imports':dict(Counter(cmd for f,cmd,target,ec,mc,ea,ma,uid in edge for _ in range(ec))),'missing_import_targets':[v for v in edge if not v[-2] or not v[-3]],'missing_unit':[v[0] for v in book if not v[3]]}
    print(json.dumps(summary,indent=2))
    (out/'SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n')
if __name__=='__main__':
    audit(P('trees/en'),base,P('run/records')/ed/'structure'/which,P('temp')/ed)

"""Build-only overlay of the 80 already translated units; masters stay untouched."""
import hashlib
import json
import re
from pathlib import Path, PurePosixPath
import sys
sys.stdout.reconfigure(encoding='utf-8')
ROOT=Path(__file__).resolve().parent
WORK=ROOT.parent/'work'
rows=json.loads((ROOT/'units.json').read_text(encoding='utf-8'))
assert len(rows)==80
by_path={r['path']:r for r in rows}
all_units={r['path']:r for r in (json.loads(v) for v in (ROOT.parent/'UNITS.jsonl').read_text(encoding='utf-8').splitlines())}
repairs=json.loads((ROOT/'repairs.json').read_text(encoding='utf-8'))['replacements']
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest().upper()
pattern=re.compile(r'\\(?P<kind>olimport|subfile)(?P<star>\*)?(?:\[(?P<dir>[^]]*)\])?\{(?P<name>[^}]+)\}')
included=set()
records=[]
contexts={}
for r in rows:
    text=(WORK/'locale/zh'/r['path']).read_text(encoding='utf-8')
    identity=re.search(r'\\olfileid\[zh\]\{([^}]+)\}\{([^}]+)\}\{([^}]+)\}',text)
    if identity and (identity[3]=='int' or str(PurePosixPath(r['path']).parent) not in contexts):
        contexts[str(PurePosixPath(r['path']).parent)]=identity.groups()
for r in rows:
    src=WORK/'locale/zh'/r['path']
    assert sha(src)==r['target_sha256']
    text=src.read_text(encoding='utf-8')
    changes=[]
    def replace(m):
        line_start=text.rfind('\n',0,m.start())+1
        if re.search(r'(?<!\\)%',text[line_start:m.start()]):
            return m.group()
        base=PurePosixPath('content') if m['star'] else PurePosixPath(r['path']).parent
        name=m['name'] if m['name'].endswith('.tex') else m['name']+'.tex'
        path=(base/(m['dir'] or '')/name).as_posix()
        if path in by_path:
            included.add(path)
            return m.group()
        if path in all_units:
            assert all_units[path]['rendered_in_complete']
            changes.append({'source_command':m.group(),'target':'main-reader import omitted from supplement only',
                            'main_unit':all_units[path]['unit'],'main_path':path})
            return '% Main reader: '+all_units[path]['unit']+' ('+path+')\n'
        raise RuntimeError('Unresolved import: '+r['path']+' '+m.group())
    out=pattern.sub(replace,text)
    for repair in repairs:
        if repair['path']!=r['path']:
            continue
        assert r['source_sha256']==repair['source_sha256']
        assert r['target_sha256']==repair['target_sha256']
        assert out.count(repair['old'])==repair['count'],repair['id']
        out=out.replace(repair['old'],repair['new'])
        changes.append({'repair_id':repair['id'],'old':repair['old'],'new':repair['new'],'count':repair['count'],'evidence':'repairs.json'})
    marker=r'\typeout{OLSUP-UNIT '+r['unit']+'}'
    if r'\begin{document}' in out:
        assert out.count(r'\begin{document}')==1,r['unit']
        out=out.replace(r'\begin{document}',r'\begin{document}'+'\n'+marker,1)
    else:
        out=marker+'\n'+out
    changes.append({'coverage_marker':r['unit'],'rendered_text_change':False})
    dst=ROOT/r['path']
    assert ROOT in dst.resolve().parents
    dst.parent.mkdir(parents=True,exist_ok=True)
    dst.write_text(out,encoding='utf-8')
    records.append({'unit':r['unit'],'source_path':r['target_path'],'source_sha256':r['target_sha256'],
                    'overlay_path':r['path'],'overlay_sha256':sha(dst),'changes':changes})
roots=[r for r in rows if r['path'] not in included]
chapters={'first-order-logic':'一阶逻辑补充','incompleteness':'不完备性补充','intuitionistic-logic':'直觉主义逻辑补充',
    'lambda-calculus':r'\texorpdfstring{$\lambda$}{λ} 演算补充','many-valued-logic':'多值逻辑补充','model-theory':'模型论补充',
    'normal-modal-logic':'正规模态逻辑补充','proof-theory':'证明论补充','propositional-logic':'命题逻辑补充',
    'second-order-logic':'二阶逻辑补充','sets-functions-relations':'集合、函数与关系补充'}
body=[]
last=None
for r in roots:
    p=PurePosixPath(r['path'])
    group=p.parts[1]
    if group!=last:
        body.append('\\chapter{'+chapters[group]+'}')
        last=group
    context=contexts.get(str(p.parent),('supp','ext','int'))
    body.append('\\olfileid[zh]{'+'}{'.join(context)+'}')
    body.append('\\typeout{OLSUP-ROOT '+r['unit']+'}')
    body.append('\\subfile{'+r['path'][:-4]+'}')
    body.append('\\clearpage')
(ROOT/'body.tex').write_text('\n'.join(body)+'\n',encoding='utf-8')
(ROOT/'overlay.json').write_text(json.dumps({'schema':'olp-80-overlay/v1','units':records,'roots':[r['path'] for r in roots],
    'policy':'Imports of the 642 main-reader units are suppressed; exact source-token repairs listed in repairs.json are applied. All other text of the 80 translated bodies is preserved.'},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'overlay_units':len(records),'roots':len(roots),'root_paths':[r['path'] for r in roots]},ensure_ascii=False))

"""Bounded emitted-unit/PDF checks. Visual inspection is separately required."""
from pathlib import Path
import hashlib,json,re,sys
from datetime import datetime,timezone
import fitz
sys.stdout.reconfigure(encoding='utf-8')
ROOT=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest().upper()
units=json.loads((ROOT/'units.json').read_text(encoding='utf-8'))
overlay=json.loads((ROOT/'overlay.json').read_text(encoding='utf-8'))
log=(ROOT/'build/reader.log').read_text(encoding='utf-8',errors='replace')
fls=(ROOT/'build/reader.fls').read_text(encoding='utf-8',errors='replace')
assert len(units)==len(overlay['units'])==80
expected_problems=0
for row in units:
    assert sha(ROOT.parent/'work'/row['path'])==row['source_sha256'],row['unit']
    body=(ROOT/row['path']).read_text(encoding='utf-8')
    body=re.sub(r'(?m)(?<!\\)%.*$', '', body)
    expected_problems+=len(re.findall(r'\\begin\{prob(?:tag)?\}',body))
for row in overlay['units']:
    assert sha(ROOT/row['overlay_path'])==row['overlay_sha256'],row['unit']
    assert sha(ROOT.parent/row['source_path'])==row['source_sha256'],row['unit']
emitted=re.findall(r'^OLSUP-UNIT (OLP-ZH-\d+)',log,re.M)
expected=[r['unit'] for r in units]
missing=sorted(set(expected)-set(emitted))
extra=sorted(set(emitted)-set(expected))
duplicates=sorted({x for x in emitted if emitted.count(x)>1})
inputs=set()
for line in fls.splitlines():
    if line.startswith('INPUT '):
        p=Path(line[6:]);p=p if p.is_absolute() else ROOT/p
        inputs.add(str(p.resolve()).lower())
missing_fls=[r['path'] for r in units if str((ROOT/r['path']).resolve()).lower() not in inputs]
problems=re.findall(r'^OLSUP-PROBLEM (\d+) (.+)$',log,re.M)
totals=re.findall(r'^OLSUP-PROBLEMS-TOTAL (\d+)$',log,re.M)
warnings={
    'undefined_reference':re.findall(r"Reference `([^']*)'[^\n]*undefined",log),
    'undefined_reference_summary':bool(re.search(r'There were undefined references',log)),
    'undefined_token':re.findall(r'Token (.+?) undefined',log),
    'missing_glyph':re.findall(r'Missing character:[^\n]+',log),
    'overfull_pt':[float(x) for x in re.findall(r'Overfull \\hbox \(([0-9.]+)pt too wide\)',log)],
    'duplicate_label':re.findall(r"Label `([^']*)' multiply defined",log),
    'rerun':bool(re.search(r'Rerun to get|Rerun .*outlines|Label\(s\) may have changed',log))}
pdf=ROOT/'build/reader.pdf';doc=fitz.open(pdf)
page_bounds=[];body_sizes={};outside=[];bad_chars=[];bad_links=[];link_count=0
for i,p in enumerate(doc):
    page_bounds.append([p.rect.width,p.rect.height])
    txt=p.get_text()
    if '\ufffd' in txt:bad_chars.append(i+1)
    for link in p.get_links():
        link_count+=1
        rect=link['from']
        if rect.x0<-.5 or rect.y0<-.5 or rect.x1>p.rect.width+.5 or rect.y1>p.rect.height+.5:
            bad_links.append({'page':i+1,'problem':'annotation outside page','rect':list(rect)})
        if link.get('kind')==fitz.LINK_GOTO and not 0<=link.get('page',-1)<len(doc):
            bad_links.append({'page':i+1,'problem':'invalid internal target','target':link.get('page')})
    for block in p.get_text('dict')['blocks']:
        for line in block.get('lines',[]):
            for span in line['spans']:
                if re.search('[\u4e00-\u9fff]',span['text']):
                    key=str(round(span['size'],2));body_sizes[key]=body_sizes.get(key,0)+len(span['text'])
                if span['text'].strip():
                    x0,y0,x1,y1=span['bbox']
                    if x0 < -0.5 or y0 < -0.5 or x1>p.rect.width+0.5 or y1>p.rect.height+0.5:
                        outside.append({'page':i+1,'bbox':list(span['bbox']),'text':span['text'][:100]})
out={'utc':datetime.now(timezone.utc).isoformat(),'schema':'olp-80-build-check/v1',
 'pdf':{'path':'build/reader.pdf','sha256':sha(pdf),'bytes':pdf.stat().st_size,'pages':len(doc)},
 'source_units':80,'emitted_unit_markers':len(emitted),'missing_markers':missing,'extra_markers':extra,'duplicate_markers':duplicates,
 'missing_fls_inputs':missing_fls,'source_expected_inline_problems':expected_problems,'inline_problem_count':len(problems),'inline_problem_totals':totals,
 'warnings':warnings,'Chinese_font_size_char_counts':body_sizes,'out_of_page_spans':outside,'replacement_character_pages':bad_chars,
 'link_count':link_count,'bad_links':bad_links,'overlay_sha256':sha(ROOT/'overlay.json'),'repairs_sha256':sha(ROOT/'repairs.json'),
 'driver_sha256':sha(ROOT/'reader.tex'),'build_script_sha256':sha(ROOT/'build.ps1'),
 'visual_qa':'not yet performed on this exact PDF','release_ready':False}
out['mechanical_pass']=not any([missing,extra,duplicates,missing_fls,warnings['undefined_reference'],warnings['undefined_reference_summary'],warnings['undefined_token'],warnings['missing_glyph'],warnings['duplicate_label'],warnings['rerun'],outside,bad_chars,bad_links,warnings['overfull_pt']]) and len(emitted)==80 and bool(totals) and int(totals[-1])==len(problems)==expected_problems
(ROOT/'qa.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,ensure_ascii=False,indent=2))

# SPDX-License-Identifier: MIT
"""Chinese provenance, active and retained source hashes. Do not rewrite the historical texts."""
import sys,re,unicodedata
sys.path.insert(0,'run/scripts')
from events import *
ed='zh-Hans';b=Path('trees')/ed;w=Path('work/locale')/ed;d=D/ed;en=Path('trees/en')
tag='ZH-OLP-PUB-0011-a699128f';commit='a699128f273f258ed289b7219c29db3a037c4877'
prefix='open-logic-zh-Hans-';pdf='01-'+prefix+'complete-a699128f.pdf';source='02-'+prefix+'source-a699128f.zip'
url='https://github.com/KokunoYumeto/open-logic-zh-hans-cn'
p=d/'changes.tsv'
remarks={r['file']:r['reason'] for r in read(p)} if p.exists() else {}
def note(f,reason):
 if (w/f).exists()and(b/f).exists()and sha(w/f)==sha(b/f):return
 remarks[f]=reason
 write(p,'file reason',sorted(remarks.items()))
def put(f,t,reason):
 (w/f).write_text(t);note(f,reason)
pro='GPT-6 Astra (ChatGPT Pro mode)'
opus='Claude Opus 5.5 (Anthropic) at effort max'
cn=f'中文翻译、英文术语括注和排版由人工智能生成，尚未经人工中文审校。{pro} 负责 11 月的原文更新、12 月的本地化迁移及本次同步。{opus} 负责 11 月更新的整合与检查，并编译和发布了 26.12 版本。'
eng=f'The Chinese translation, English term glosses and typesetting were produced by AI. There has been no human Chinese review. {pro} applied the November English revisions, prepared the December layout migration and carried out this synchronization. {opus} integrated and checked the November update and built and published the 26.12 edition.'
def credits():
 releases=obj('src/history/zh-Hans/RELEASES.json')
 assert '中文翻译、英文术语括注与排版均为 AI 生成' in (b/'edition/README.original.md').read_text()
 for k in (0,1):
  assert 'ChatGPT Pro' in releases[k]['body'] and 'effort max' in releases[k]['body']
 write(d/'CREDITS.tsv','source locator sha256 role basis',[
 ['edition/README.original.md','45',sha(b/'edition/README.original.md'),'Chinese translation, glosses and typesetting','The original identifies AI production and disclaims human Chinese review. No specific initial translator model is attributed.'],
 ['history/zh-Hans/RELEASES.json',releases[1]['tag'],sha('src/history/zh-Hans/RELEASES.json'),'November update','GPT-6 Astra (OpenAI), ChatGPT Pro mode applied the English revisions. '+opus+' integrated, built and checked the changes.'],
 ['history/zh-Hans/RELEASES.json',releases[0]['tag'],sha('src/history/zh-Hans/RELEASES.json'),'26.12 migration','GPT-6 Astra (OpenAI), ChatGPT Pro mode prepared and checked the migration. '+opus+' applied, built and published it.']])
 rows=[]
 for f,why in [('README.md','Give the bilingual scope, build path, correction register and the Chinese edition’s own translation and update credits.'),('README.en.md','Specify the accepted English baseline and revision responsibilities for English readers of the Chinese repository.'),('CONTRIBUTING.md','Point correction authors to the new English inventory, name the migration mode and retain the terminology workflow.')]:
  s=(b/f).read_text()
  n=s.count('effort setting was not exposed')
  assert n==1
  s=s.replace('The 2e19d095 English baseline hash records that commit; separately documented proposed corrections are part of the translation\'s provenance.', 'The English files come from `a699128f`. See [the carried corrections](PROPOSED_CORRECTIONS_CARRIED.tsv) for differences still under upstream review.')
  s=s.replace('GPT-6 Astra Pro in ChatGPT; the effort setting was not exposed.',pro+'.').replace('GPT-6 Astra, ChatGPT Pro mode, OLP_WHOLE_FINISH',pro)
  s=s.replace('Clone upstream OpenLogic,','Check out upstream OpenLogic at `a699128f`,').replace('请将此仓库克隆到','请检出英文原文提交 `a699128f`，再将此仓库克隆到')
  s=s.replace('## 输出文件 / Output filenames (26.12)','## 输出文件 / Output filenames')
  if f!='README.en.md':s=s.replace('## 编译与更正','本版收录全部 722 个单元。见[上游审议中的更正](PROPOSED_CORRECTIONS_CARRIED.tsv)。\n\n'+cn+'\n\n## 编译与更正')
  s=s.replace('# Open Logic — Simplified Chinese\n','# Open Logic — Simplified Chinese\n\n'+eng+'\n')
  assert '2e19d095'not in s and 'effort setting' not in s
  put(f,s,why)
  rows.append([f,n,0,sha(b/f),sha(w/f)])
 write(d/'CREDIT_SWEEP.tsv','file prior_hits remaining_hits before after',rows)
 add('credit',ed,'attribution and mode sweep','Chinese translation and release production','records/zh-Hans/CREDITS.tsv, records/zh-Hans/CREDIT_SWEEP.tsv '+sha(d/'CREDIT_SWEEP.tsv'),'The two readmes and contribution guide use the documented Pro mode. The historical translator attribution is limited to AI translation, glosses and typesetting. Original records remain in edition/.')
 detail='Chinese translation history'
 if detail not in (R/'OPEN_DECISIONS.md').read_text():decision(detail,'The preserved Chinese README at line 45 identifies the initial translation, glosses and typesetting as AI-produced. Releases 0001 through 0006 do not assign a model to that initial translation. Use this attribution as written in the record. List the November update and 26.12 migration separately, following releases 0009 and 0010. There is no initial translator model name needing an effort string.')
 guide="""# 编译简体中文版 / Building the Simplified Chinese edition

在 Open Logic 的 `a699128f` 工作树内，将本仓库放在 `locale/zh`。从该目录执行以下命令。主读本和调试本共用 722 个单元，调试本只供核查。

Use OpenLogic at `a699128f273f258ed289b7219c29db3a037c4877`. Put this repository in `locale/zh` and start there. Install Python 3, TeX Live with XeLaTeX, BibTeX, latexmk, the upstream Open Logic packages, xeCJK and the TeX Gyre and Noto CJK families named in the preamble.

```sh
latexmk -xelatex open-logic-complete
latexmk -xelatex open-logic-debug
cd content/sets-functions-relations/sets
latexmk -xelatex sets
latexmk -xelatex basics
```

The complete output is `open-logic-complete-zh.pdf`. The diagnostic output is `open-logic-debug-zh.pdf`. The chapter and section outputs are `sets-zh.pdf` and `basics-zh.pdf`. The release PDF is a byte-for-byte copy of the complete output with a distribution filename.

代码与正文的入口在仓库根目录、`include/` 和 `content/`。旧版的 `source/` 和 `supplement80-source/` 仅保留早期分卷资料。旧版构建记录和校验值只适用于其原发行版。

The current build uses the root drivers and editable units in `content/`. The earlier split readers under `source/` and `supplement80-source/` are historical material. Their old assembly instructions, checksums and page counts apply only to the earlier releases.

## 历史说明 / Historical instructions for the former two-volume build

"""
 put('BUILD.md',guide+(b/'BUILD.md').read_text().replace('# 可重复构建','### 早期合订本',1),'Separate the current XeLaTeX build and four named outputs from the superseded two-volume assembly instructions.')
 fields='langid name language_tag repository newest_release format file url'
 write(w/'EDITIONS.tsv',fields,[['zh','Mainland Simplified Chinese','zh-Hans-CN',url,tag,kind,name,url+'/releases/download/'+tag+'/'+name]for kind,name in [('PDF',pdf),('ZIP',source),('TXT','SHA256SUMS.txt')]])
 note('EDITIONS.tsv','Replace the earlier split downloads and separate gloss list with the three files of the complete publication.')
 cite=(b/'CITATION.cff').read_text().split('abstract:')[0].replace('ZH-OLP-PUB-0009',tag).replace('合订读本','完整读本')
 cite=re.sub(r'(?m)^date-released:.*\n','',cite)
 cite+='abstract: >-\n  本版收录 Open Logic Project 在提交 a699128f 的全部 722 个内容单元。\n  中文翻译与排版由人工智能生成，尚未经人工中文审校。上游仍在审议的更正\n  逐条列于 PROPOSED_CORRECTIONS_CARRIED.tsv。\n'
 put('CITATION.cff',cite,'Identify publication 0011 and its 722-unit reader in citation exports. Publication date will be determined by the live release.')
def current():
 sys.path.insert(0,str(w/'tools'))
 import update_coverage
 rec=update_coverage.regenerate(w,en)
 for f,why in [('COVERAGE.json','Recompute the ordered map of Chinese source bytes and the accepted upstream hashes for each imported unit.'),('open-logic-coverage-map.tex','Regenerate the import map against the accepted English file graph.'),('open-logic-coverage.sty','Regenerate the coverage hooks with the edition’s own utility.')]:
  note(f,why)
 status=read(b/'STATUS.tsv');items={u['path']:u for u in rec['units']}
 assert len(items)==len(status)==722
 for u in status:
  f=u['path'];m=items[f]
  assert sha(w/f)==m['sha256'] and sha(en/f)==rec['upstream_input_sha256'][f] and u['unit']==m['id']
  u.update(english_commit='a699128f',english_sha256=sha(en/f),translation_sha256=sha(w/f))
 write(w/'STATUS.tsv',list(status[0]),[u.values() for u in status])
 note('STATUS.tsv','Bind each of the 722 identifiers to the aligned English and current Simplified Chinese files with byte-level SHA-256 digests.')
if __name__=='__main__':
 for v in sys.argv[1:]:globals()[v]()

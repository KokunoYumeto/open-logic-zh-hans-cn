# 编译简体中文版 / Building the Simplified Chinese edition

在 Open Logic 的 `a699128f` 工作树内，将本仓库放在 `locale/zh`。从该目录执行以下命令。完整读本包括全部 722 个单元；调试本按其驱动文件选取内容，仅供核查。

Use OpenLogic at `a699128f273f258ed289b7219c29db3a037c4877`. Put this repository in `locale/zh` and start there. Install Python 3, TeX Live with XeLaTeX, BibTeX, latexmk, the upstream Open Logic packages, xeCJK and the TeX Gyre and Noto CJK families named in the preamble.

```sh
latexmk -xelatex open-logic-complete
latexmk -xelatex open-logic-debug
cd content/sets-functions-relations/sets
latexmk -xelatex sets
latexmk -xelatex basics
```

The complete output is `open-logic-complete-zh.pdf`. The diagnostic output is `open-logic-debug-zh.pdf`. The chapter and section outputs are `sets-zh.pdf` and `basics-zh.pdf`. These commands build the native TeX PDFs. The distributed reader additionally receives the verified link-area and bookmark-title processing described below; its printed pages are preserved.

代码与正文的入口在仓库根目录、`include/` 和 `content/`。旧版的 `source/` 和 `supplement80-source/` 仅保留早期分卷资料。旧版构建记录和校验值只适用于其原发行版。

The current build uses the root drivers and editable units in `content/`. The earlier split readers under `source/` and `supplement80-source/` are historical material. Their old assembly instructions, checksums and page counts apply only to the earlier releases.

## 发行 PDF 的链接与书签 / Release links and bookmarks

原生 TeX PDF 与发行 PDF 的印刷页面相同。发行流程还核查每个链接所覆盖的字形区域，必要时调整可点击区域，并应用逐项审阅的书签标题表。`tools/release_reader.py` 复现这一步；所需的六个原始辅助程序来自任务所提供英文输入归档中的 `locale/pnb/tools/` 快照；该目录在输入的 `REPO.json` 中被列为未跟踪目录，并不包含在上游 Git 提交中。从全新上游检出重建时，先把归档中的这六个文件放入该相对目录。其原始和经适配后的 SHA-256 值列于 `tools/reader-release-helper-pins.tsv`。

The release converter uses the six pinned helper files supplied at `locale/pnb/tools/` in `OLP_GEMINI_CONT_english_a699128f_repo.zip`. That input's `REPO.json` identifies `locale/pnb/` as untracked: a fresh checkout of upstream commit `a699128f` does not contain these helper files. For a fresh checkout, first copy the six named files from the supplied archive to that relative directory, using `tools/reader-release-helper-pins.tsv` to verify their identities. It checks their exact SHA-256 digests, applies the recorded Chinese geometry adaptations and verifies the transformed helpers against the second set of digests. It verifies page pixels, extracted text, linked glyph bounds and the inverses of changed link fields. If a reviewed bookmark table is shipped for the target, it changes only those title strings and verifies the object and stream inverse. The source text and printed page contents are preserved.

Use Python 3.11 or later with the package versions in `tools/requirements-release-reader.txt`, together with the same TeX installation and named fonts used for the native build. From `locale/zh`, produce the XDV and then the release PDF:

```sh
python3 -m pip install -r tools/requirements-release-reader.txt
latexmk -g -pdf- -xdv -recorder -interaction=nonstopmode -halt-on-error open-logic-complete
python3 tools/release_reader.py --upstream ../.. --target complete --xdv open-logic-complete-zh.xdv --output open-logic-complete-zh.pdf
```

The second command is the normal TeX convergence step; the third performs the separate release conversion. `--workers` controls independent link-check workers and defaults to three. The conversion writes `open-logic-complete-zh.olp-links.json.gz` beside the PDF; its status must be `pass`. A supplied target-specific table named `tools/reader-release-titles-complete.tsv` is read automatically. The corresponding table for another target uses that target's name. No table is needed when the native bookmarks already match their reviewed text.

| Target | XDV produced by the native build | Release PDF |
| --- | --- | --- |
| `complete` | `open-logic-complete-zh.xdv` | `open-logic-complete-zh.pdf` |
| `debug` | `open-logic-debug-zh.xdv` | `open-logic-debug-zh.pdf` |
| `sets` | `content/sets-functions-relations/sets/sets-zh.xdv` | `content/sets-functions-relations/sets/sets-zh.pdf` |
| `basics` | `content/sets-functions-relations/sets/basics-zh.xdv` | `content/sets-functions-relations/sets/basics-zh.pdf` |

For the standalone XDV files, start the corresponding native `latexmk -xelatex -g -pdf- -xdv -recorder` command in their content directory, then run `tools/release_reader.py` from `locale/zh` with the paths in this table. The diagnostic reader remains a verification target. Only the complete reader is distributed as the release PDF. Exact file hashes refer to the packaged build; regenerated PDF dates and font subset identifiers can differ between executions, so reproduction also checks page and object relations.

## 历史说明 / Historical instructions for the former two-volume build

### 早期合订本

源文件也已解压在本仓库中：主读本在 `source/`（在 `source/locale/zh` 中构建），补充读本在 `supplement80-source/`（在 `supplement80-source/supplement/` 中构建）。The sources are also unpacked in this repository: `source/` and `supplement80-source/`.

单卷阅读器由两份分别构建的 PDF 无损合订：

- 主读本：747 页，642 个单元，SHA-256 `7E8EC3D02C7CC61026346035061F621545D90AFBC4ABE237067E6B223CC4BC7C`。
- 补充读本：126 页，80 个单元，SHA-256 `C77E06AB540FD28B28BFDD66DB4E8722E2DE4F45120FE24FEBD4D2EC7A858837`。

所用工具：MiKTeX 26.5（XeTeX 4.18、BibTeX 0.99e），Python 3.13 与 `pypdf 6.12.2`。

## 主读本

解压 `OpenLogic_zh-Hans-CN_Source.zip`，在 `locale/zh` 目录中依次运行：

```
xelatex -interaction=nonstopmode -halt-on-error -file-line-error -recorder -output-directory=BUILD open-logic-complete.tex
bibtex BUILD/open-logic-complete
xelatex ...（同上，BibTeX 之后再运行三遍）
```

`BUILD` 为输出目录，须预先建好其子目录 `content`。BibTeX 报告 `bib/open-logic.bib` 的六条警告，并因找不到 `content/open-logic-about.aux`（该单元没有文献引用）报告一条错误，以退出码 1 结束；BibTeX 之后的第三遍 XeLaTeX 日志无错误、未定义引用、未定义文献或重跑提示（只运行两遍时目录页码尚未稳定）。

## 补充读本

解压 `OpenLogic_zh-Hans-CN_Supplement80_Source.zip`，在 `supplement/` 中先运行 `python prepare.py`（由 `work/` 中的单元与 `repairs.json` 生成构建用的 `content/` 与 `overlay.json`），再运行 `build.ps1 -Stage full`（XeLaTeX、BibTeX（无引用时跳过）、再两遍 XeLaTeX），然后运行 `python check.py`。`check.py` 核对 80 个单元标记、31 个习题、226 个链接、来源哈希、缺字和日志警告。

## 合订

合订脚本 `assemble_combined.py` 在 `OpenLogic_zh-Hans-CN_Standalone722_Evidence.zip` 的 `combined/` 中：

```
python assemble_combined.py MAIN.pdf SUPPLEMENT.pdf OUTPUT.pdf RECEIPT.json
```

脚本逐页保留两份输入的内容流，把补充读本的 208 个内部命名链接改为明确页目标（两册有 214 个相同的目标名称），把补充读本指向主读本的 12 处引用（`\OLMainRef`，在单独的补充读本中链接到本发行版单卷 PDF 的页）改为本书内的页链接，并导入两份书签树。写出后重新打开结果并检查：873 页均为 612 × 792 pt；873 个页面内容流与输入逐字节一致；3,185 个链接（77 个外部链接、2,888 个命名目标链接、220 个页目标链接）中，内部链接的目标均存在，所有链接矩形都在页面以内；书签父入口在第 1 页和第 748 页。输出 PDF 为 6,164,253 字节，SHA-256 `DCDE43464344D92163D9F72D3A7DA55228B140E615221F1649FF7F504115BFB2`。

## 英文术语括注检查

`combined/verify_pdf_glosses.py` 读取 `pdftotext -raw` 抽取的合订本文本，对每处括注检查“中文术语（英文”在全书中出现的次数。其输入为 `combined/placements.json`（每处的中文术语、英文以及括注后是否接续逗号）。结果见 `combined/gloss-check.json`：920 处均恰好出现一次。

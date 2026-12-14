# 编译简体中文版 / Building the Simplified Chinese edition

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

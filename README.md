# 《开放逻辑文本》简体中文版

本仓库是 [Open Logic Text](https://openlogicproject.org/) 的简体中文译本。原书是一部可自由使用的模块化逻辑学教材，面向已修过形式逻辑入门课程的学生。内容包括：集合、关系与函数；命题逻辑与一阶逻辑；模型论；可计算性；图灵机；不完备性；二阶逻辑；Lambda 演算；多值逻辑、模态逻辑、直觉主义逻辑与反事实条件句；证明论；集合论；证明方法；以及逻辑学史。

**[下载完整版（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/open-logic-complete-zh.pdf)**

**教科书:**

- 《[集合、逻辑、计算](textbooks/sets-logic-computation)》，Richard Zach 所著 _Sets, Logic, Computation_ 的简体中文译本：[屏幕版（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/slc-screen-zh.pdf)、[打印版（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/slc-print-zh.pdf)、[封面（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/slc-print-cover-zh.pdf)。
- 《[不完备性与可计算性](textbooks/incompleteness-computability)》（_Incompleteness and Computability_）：[屏幕版（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/ic-screen-zh.pdf)、[打印版（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/ic-print-zh.pdf)、[封面（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/ic-print-cover-zh.pdf)。
- 《[方框与菱形](textbooks/boxes-and-diamonds)》（_Boxes and Diamonds_）：[屏幕版（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/bd-screen-zh.pdf)、[打印版（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/bd-print-zh.pdf)、[封面（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/bd-print-cover-zh.pdf)。
- 《[集合论：开放导论](textbooks/set-theory)》（_Set Theory: An Open Introduction_）：[屏幕版（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/settheory-screen-zh.pdf)、[打印版（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/settheory-print-zh.pdf)、[封面（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/settheory-print-cover-zh.pdf)。
- 《[中级逻辑](textbooks/intermediate-logic)》（_Intermediate Logic_）：[屏幕版（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/il-screen-zh.pdf)、[打印版（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/il-print-zh.pdf)、[封面（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/il-print-cover-zh.pdf)。
- 《[如果……会怎样？](textbooks/what-if)》（_What If?_）：[屏幕版（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/wi-screen-zh.pdf)、[打印版（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/wi-print-zh.pdf)、[封面（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/wi-print-cover-zh.pdf)。
- 《[相继式、证明、类型](textbooks/sequents-proofs-types)》（_Sequents, Proofs, Types_）：[屏幕版（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/spt-screen-zh.pdf)、[打印版（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/spt-print-zh.pdf)、[封面（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/spt-print-cover-zh.pdf)。

## 编译

本仓库采用 OpenLogic 本地化版本的目录结构（[LOCALIZATION.md](https://github.com/OpenLogicProject/OpenLogic/blob/master/locale/LOCALIZATION.md)）：把它克隆为 OpenLogic 仓库中的 `locale/zh`。需要较新的 TeX 发行版，包括 LuaLaTeX、LuaTeX-ja 与 latexmk。`latexmkrc` 选定 LuaLaTeX，并在 PDF 文件名中加上 `-zh`。中文字体在本仓库的 `fonts/` 中：OLP Serif CJK SC 与 OLP Sans CJK SC，即 Noto Serif CJK SC 与 Noto Sans CJK SC 的子集，包含 GB 2312 的全部字符及本译本用到的所有字符（SIL Open Font License 1.1，见 [fonts/FONT_DERIVATION.md](fonts/FONT_DERIVATION.md)），因此无需另装中文字体。

```sh
git clone https://github.com/OpenLogicProject/OpenLogic
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/photos
git clone https://github.com/OpenLogicProject/portraits
cd ../locale
git clone https://github.com/KokunoYumeto/open-logic-zh-hans-cn zh
cd zh
latexmk open-logic-complete
cd content/first-order-logic/completeness
latexmk -r ../../../latexmkrc completeness
```

最后两行单独编译一章。节与部分的编译方法相同。

*In English:* this repository has the layout of an OpenLogic localization. Clone it as `locale/zh` of an OpenLogic checkout and run `latexmk` (LuaLaTeX) as above, on the complete text or on any section, chapter or part. The Chinese fonts come with the repository, in `fonts/` (subsets of Noto Serif CJK SC and Noto Sans CJK SC, SIL Open Font License 1.1), so a TeX distribution (TeX Live or MiKTeX) is all that is needed. It compiles with the version of OpenLogic that uses `cleveref` and with the one that uses `zref-clever`. Corrections are welcome as pull requests to the files in `content/`, or as remarks on a term (“X should be translated as Y”) in an issue.

## 更正

正文的更正请以 *pull request* 的形式提交，修改 `content/` 中的文件。若认为某个术语应另作翻译，请提交 *issue*，说明“X 应译为 Y”。术语见 `open-logic-config.sty` 与 [TERMS.tsv](TERMS.tsv)。

## 致谢与许可

原书由 [Open Logic Project](https://openlogicproject.org/) 及其贡献者撰写。各部分的来源见 `content/` 中的文件。

翻译、修订与排版均由人工智能完成（KokunoYumeto 译丛），未经人工审校。翻译：OpenAI Codex，GPT-5.6 Sol（Ultra）。依 2026 年 11 月与 12 月的英文原文更新：GPT-6.0 Astra 与 GPT-6 Astra（ChatGPT Pro 模式）。目前的目录结构：Claude Opus 5.5（Anthropic，effort max）。此前的各版本及其说明和记录保存在 [archive/edition-2026-12](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/tree/archive/edition-2026-12) 分支和[发布页](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases)。 2026 年 12 月 21 日，Gemini 4 Neon（Google，effort extra high）将译文与英文原文（修订号 `0c87d6b9`）对照，移除了我们为英文原文提出的修正，使译文重新依照英文原文；Claude Opus 5.5（Anthropic，effort max）核查并合并了这些修改。教科书的前言、各章小结与术语表由 Gemini 4 Neon（Google，effort extra high）翻译。2026 年 12 月 22 日，Claude Opus 5.5（Anthropic，effort xhigh）将每个文件与 Richard Zach 的英文原文（修订号 `e96cf52b`）逐句、逐式对照通读，由此所作的修改记录在 [records](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/tree/main/records) 中。2026 年 12 月 23 日，Claude Opus 5.5（Anthropic，effort max）将 Richard Zach 刚并入其原文的第 478 号、第 471 号、第 500 号与第 474 号修正（修订号 `1e06e297`）移入译文；第 474 号修正中改动的公式由程序从他的文本中照搬，改动的句子由 Claude Opus 5.5（Anthropic，effort xhigh）翻译。

本书依[知识共享署名 4.0 国际许可协议](https://creativecommons.org/licenses/by/4.0/deed.zh-hans)发布。[照片](https://github.com/OpenLogicProject/photos)另有各自的使用条件，见书末的图片来源。

[其他语言的译本](https://kokunoyumeto.github.io/OpenLogic-translations/)

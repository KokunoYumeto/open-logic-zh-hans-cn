# 中级逻辑

《中级逻辑》是 Michael Hallett 与 Richard Zach 所著教科书
_[Intermediate Logic](https://builds.openlogicproject.org/textbooks/intermediate-logic/)_
的简体中文译本。本书基于开放逻辑项目，为麦吉尔大学的 Intermediate Logic 课程编写，
内容涵盖基础集合论、一阶逻辑以及哥德尔不完备性定理。

本译文由人工智能完成，未经人工审校。本书第 1–12 章的小结与《集合、逻辑、计算》相同，
取自该书的简体中文译本，由 Gemini 4 Neon（Google，极高努力度，extra high effort）
翻译。本书其余自有的文字（前言、其余各章小结、“Tarski 定理与 Löb 定理”一节，
以及书名与各部分、各章的标题）由 Claude Opus 5.5（Anthropic，极高努力度，effort
xhigh）翻译；其中与《不完备性与可计算性》相同的小结和“算术理论中的推导”一章取自
该书的简体中文译本，前言中与《集合、逻辑、计算》前言相同的段落沿用了 Gemini 4 Neon
的译文措辞。各章正文取自[《开放逻辑文本》简体中文译本](https://github.com/KokunoYumeto/open-logic-zh-hans-cn)
（KokunoYumeto 译丛），翻译各章所用的模型见其 README。

本目录仅包含本书自有的 LaTeX 文件。其余内容位于
_[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ 及其
简体中文译本中。

编译方法：

- 从 [GitHub](https://github.com/OpenLogicProject/OpenLogic/) 下载 _Open
  Logic Text_，并将[照片](https://github.com/OpenLogicProject/photos)放入
  `assets/photos`，将[肖像](https://github.com/OpenLogicProject/portraits)
  放入 `assets/portraits`。
- 将简体中文译本克隆到该副本的 `locale/zh`。
- 在 `locale/zh/textbooks/intermediate-logic/` 中运行
  `latexmk -r ../../latexmkrc il-screen.tex`，或直接运行 `make`。需要较新的
  TeX 发行版，包括 LuaLaTeX、LuaTeX-ja 与 latexmk。

使用 git：
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/open-logic-zh-hans-cn.git zh
cd zh/textbooks/intermediate-logic
latexmk -r ../../latexmkrc il-screen.tex
```

`il-screen.tex` 生成适合屏幕阅读、页边距较窄的彩色版（`il-screen-zh.pdf`），
`il-print.tex` 生成适合在 Crown Quarto 开本纸张上打印的黑白版（`il-print-zh.pdf`，
不含封面）。两者均加载包含全书内容的 `il.tex`，该文件再引入
`locale/zh/content/` 中的译文。

[![知识共享许可协议](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.zh-hans)

[Michael Hallett](https://www.mcgill.ca/philosophy/michael-frank-hallett) 与
[Richard Zach](https://richardzach.org/) 所著
_[Intermediate Logic](https://builds.openlogicproject.org/textbooks/intermediate-logic/)_
依[知识共享署名 4.0 国际许可协议](https://creativecommons.org/licenses/by/4.0/deed.zh-hans)
发布；本译本亦依同一许可协议发布。封面与章节插图中的肖像由 Matthew Leadbeater
创作，依 CC BY-NC 4.0 许可协议使用；照片另有各自的使用条件，见书末的图片来源。

---
title: '中级逻辑：开放导论'
lang: zh-Hans
author:
- Michael Hallett
- Richard Zach
- Open Logic Project
description: |
  Michael Hallett 与 Richard Zach 所著开放教科书 Intermediate Logic 的简体中文人工智能译本：涵盖基础集合论、一阶逻辑与哥德尔不完备性定理
---

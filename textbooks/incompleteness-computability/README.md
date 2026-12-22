# 不完备性与可计算性

《不完备性与可计算性》是 Richard Zach 所著关于哥德尔不完备性定理与可计算性理论的
教科书 _[Incompleteness and Computability](https://ic.openlogicproject.org/)_ 的
简体中文译本。本书基于开放逻辑项目，为卡尔加里大学的 Logic III 课程编写，内容涵盖
递归函数论、语法的算术化、第一与第二不完备性定理、算术模型、二阶逻辑以及 lambda
演算。

本译文由人工智能完成，未经人工审校。本书自有的文字（前言、各章小结、本书独有的几节
与“算术理论中的推导”一章，以及书名与各部分、各章的标题）由 Claude Opus 5.5
（Anthropic，极高努力度，effort xhigh）翻译；其中附录 B、C 的小结沿用了 Gemini 4
Neon（Google，极高努力度，extra high effort）为《集合、逻辑、计算》所作译文的措辞。
各章正文取自[《开放逻辑文本》简体中文译本](https://github.com/KokunoYumeto/open-logic-zh-hans-cn)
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
- 在 `locale/zh/textbooks/incompleteness-computability/` 中运行
  `latexmk -r ../../latexmkrc ic-screen.tex`，或直接运行 `make`。需要较新的
  TeX 发行版，包括 LuaLaTeX、LuaTeX-ja 与 latexmk。

使用 git：
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/open-logic-zh-hans-cn.git zh
cd zh/textbooks/incompleteness-computability
latexmk -r ../../latexmkrc ic-screen.tex
```

`ic-screen.tex` 生成适合屏幕阅读、页边距较窄的彩色版（`ic-screen-zh.pdf`），
`ic-print.tex` 生成适合在 Crown Quarto 开本纸张上打印的黑白版（`ic-print-zh.pdf`，
不含封面）。两者均加载包含全书内容的 `ic.tex`，该文件再引入
`locale/zh/content/` 中的译文。

[![知识共享许可协议](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.zh-hans)

[Richard Zach](https://richardzach.org/) 所著
_[Incompleteness and Computability](https://ic.openlogicproject.org/)_ 依[知识共享
署名 4.0 国际许可协议](https://creativecommons.org/licenses/by/4.0/deed.zh-hans)
发布；本译本亦依同一许可协议发布。封面与章节插图中的肖像由 Matthew Leadbeater
创作，依 CC BY-NC 4.0 许可协议使用；照片另有各自的使用条件，见书末的图片来源。

---
title: '不完备性与可计算性：哥德尔不完备性定理开放导论'
lang: zh-Hans
author:
- Richard Zach
- Open Logic Project
description: |
  Richard Zach 所著开放教科书 Incompleteness and Computability 的简体中文人工智能译本：涵盖递归函数论、哥德尔不完备性定理、算术模型、二阶逻辑与 lambda 演算
---

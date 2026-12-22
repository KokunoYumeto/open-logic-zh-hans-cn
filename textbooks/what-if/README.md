# 如果……会怎样？

《如果……会怎样？》是 Audrey Yap 与 Richard Zach 所著非经典逻辑教科书
_[What If?](https://builds.openlogicproject.org/textbooks/what-if/)_ 的简体中文
译本。本书基于开放逻辑项目，仍在编写之中，尚未完成。

本译文由人工智能完成，未经人工审校。本书自有的文字（前言、导论、“次协调逻辑”一章
的引言，以及书名与各部分、各章的标题）由 Claude Opus 5.5（Anthropic，极高努力度，
effort xhigh）翻译；各章正文取自[《开放逻辑文本》简体中文译本](https://github.com/KokunoYumeto/open-logic-zh-hans-cn)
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
- 在 `locale/zh/textbooks/what-if/` 中运行
  `latexmk -r ../../latexmkrc wi-screen.tex`，或直接运行 `make`。需要较新的
  TeX 发行版，包括 LuaLaTeX、LuaTeX-ja 与 latexmk。

使用 git：
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/open-logic-zh-hans-cn.git zh
cd zh/textbooks/what-if
latexmk -r ../../latexmkrc wi-screen.tex
```

`wi-screen.tex` 生成适合屏幕阅读、页边距较窄的彩色版（`wi-screen-zh.pdf`），
`wi-print.tex` 生成适合在 Crown Quarto 开本纸张上打印的黑白版（`wi-print-zh.pdf`，
不含封面）。两者均加载包含全书内容的 `wi.tex`，该文件再引入
`locale/zh/content/` 中的译文。

[![知识共享许可协议](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.zh-hans)

[Audrey Yap](https://audreysh.wordpress.com/) 与
[Richard Zach](https://richardzach.org/) 所著
_[What If?](https://builds.openlogicproject.org/textbooks/what-if/)_ 依[知识共享
署名 4.0 国际许可协议](https://creativecommons.org/licenses/by/4.0/deed.zh-hans)
发布；本译本亦依同一许可协议发布。封面中的肖像由 Matthew Leadbeater 创作，依
CC BY-NC 4.0 许可协议使用。

---
title: '如果……会怎样？——非经典逻辑开放导论'
lang: zh-Hans
author:
- Audrey Yap
- Richard Zach
- Open Logic Project
description: |
  Audrey Yap 与 Richard Zach 所著非经典逻辑教科书 What If? 的简体中文人工智能译本
---

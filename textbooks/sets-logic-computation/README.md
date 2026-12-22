# 集合、逻辑、计算

[![集合、逻辑、计算](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/slc-zh.png)](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/slc-screen-zh.pdf)

《集合、逻辑、计算》是 Richard Zach 所著元逻辑导论教科书
_[Sets, Logic, Computation](https://slc.openlogicproject.org/)_ 的简体中文
译本。内容涵盖朴素集合论、一阶逻辑、相继式演算与自然演绎、完备性定理、紧致性
定理与勒文海姆--斯科伦定理、图灵机，以及停机问题与一阶逻辑的不可判定性。本书
面向具备一定形式逻辑基础的本科生，例如修习过
_[forall x](https://forallx.openlogicproject.org)_ 类似课程的学生。

- [屏幕版（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/slc-screen-zh.pdf)
- [打印版（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/slc-print-zh.pdf)
- [封面（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/slc-print-cover-zh.pdf)

本译文由人工智能完成，未经人工审校。本书的前言、各章小结与术语表由 Gemini 4
Neon（Google，极高努力度，extra high effort）翻译；各章正文取自[《开放逻辑
文本》简体中文译本](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/blob/main/README.md)（KokunoYumeto 译丛），翻译各章所用的
模型见其 README。

本目录仅包含本书自有的 LaTeX 文件与插图。其余内容位于
_[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ 及其
简体中文译本中。

编译方法：

- 从 [GitHub](https://github.com/OpenLogicProject/OpenLogic/) 下载 _Open
  Logic Text_，并将[照片](https://github.com/OpenLogicProject/photos)放入
  `assets/photos`，将[肖像](https://github.com/OpenLogicProject/portraits)
  放入 `assets/portraits`。
- 将简体中文译本克隆到该副本的 `locale/zh`。
- 在 `locale/zh/textbooks/sets-logic-computation/` 中运行
  `latexmk -r ../../latexmkrc slc-screen.tex`，或直接运行 `make`。需要较新的
  TeX 发行版，包括 LuaLaTeX、LuaTeX-ja 与 latexmk。

使用 git：
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/open-logic-zh-hans-cn.git zh
cd zh/textbooks/sets-logic-computation
latexmk -r ../../latexmkrc slc-screen.tex
```

`slc-screen.tex` 生成适合屏幕阅读的彩色版（`slc-screen-zh.pdf`），
`slc-print.tex` 生成适合打印的黑白版（`slc-print-zh.pdf`）。两者均加载包含
全书内容的 `slc.tex`，该文件再引入 `locale/zh/content/` 中的译文。

[![知识共享许可协议](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.zh-hans)

[Richard Zach](https://richardzach.org/) 所著
_[Sets, Logic, Computation](https://slc.openlogicproject.org/)_ 依[知识共享
署名 4.0 国际许可协议](https://creativecommons.org/licenses/by/4.0/deed.zh-hans)
发布；本译本亦依同一许可协议发布。封面与章节插图中的肖像由 Matthew Leadbeater
创作，依 CC BY-NC 4.0 许可协议使用；照片另有各自的使用条件，见书末的图片来源。

---
title: '集合、逻辑、计算：元逻辑开放导论'
lang: zh-Hans
author:
- Richard Zach
- Open Logic Project
description: |
  Richard Zach 所著元逻辑开放教科书 Sets, Logic, Computation 的简体中文人工智能译本：涵盖一阶逻辑的证明论与模型论、完备性定理、图灵机可计算性以及一阶逻辑的不可判定性
---

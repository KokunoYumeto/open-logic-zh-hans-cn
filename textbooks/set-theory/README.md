# 集合论：开放导论

《集合论：开放导论》是 Tim Button 所著集合论哲学简明导论
_[Set Theory: An Open Introduction](https://st.openlogicproject.org/)_ 的简体中文
译本。本书面向具备一点逻辑背景和一些高中数学知识的学生。读完本书时，读者也许会对
下列问题有所领会：集合论为何产生；如何把大片数学归约为集合论 + 算术；如何把算术
嵌入集合论之中；集合的累积迭代观究竟是什么；人们可以如何尝试为 ZFC 的公理提供辩护。
构成本书正文的材料大多出自 [Tim Button](http://www.nottub.com/) 的
_Open Set Theory_。

本译文由人工智能完成，未经人工审校。本书自有的文字（“关于本书”、导言性的各段与各节，
以及书名与各部分、各章的标题）由 Claude Opus 5.5（Anthropic，极高努力度，effort
xhigh）翻译；各章正文取自[《开放逻辑文本》简体中文译本](https://github.com/KokunoYumeto/open-logic-zh-hans-cn)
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
- 在 `locale/zh/textbooks/set-theory/` 中运行
  `latexmk -r ../../latexmkrc settheory-screen.tex`，或直接运行 `make`。需要较新的
  TeX 发行版，包括 LuaLaTeX、LuaTeX-ja 与 latexmk。

使用 git：
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/open-logic-zh-hans-cn.git zh
cd zh/textbooks/set-theory
latexmk -r ../../latexmkrc settheory-screen.tex
```

`settheory-screen.tex` 生成适合屏幕阅读、页边距较窄的彩色版
（`settheory-screen-zh.pdf`）。它加载包含全书内容的 `settheory.tex`，该文件再引入
`locale/zh/content/` 中的译文。

[![知识共享许可协议](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.zh-hans)

[Tim Button](http://nottub.com/) 所著
_[Set Theory](https://st.openlogicproject.org/)_ 依[知识共享署名 4.0 国际许可协议](https://creativecommons.org/licenses/by/4.0/deed.zh-hans)
发布；本译本亦依同一许可协议发布。封面与章节插图中的肖像由 Matthew Leadbeater
创作，依 CC BY-NC 4.0 许可协议使用；照片另有各自的使用条件，见书末的图片来源。

---
title: '集合论：开放导论'
lang: zh-Hans
author:
- Tim Button
- Open Logic Project
description: |
  Tim Button 所著开放教科书 Set Theory 的简体中文人工智能译本：集合论及其哲学
---

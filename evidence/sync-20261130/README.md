# 2026 年 11 月 30 日更新：英文原文的改动带入中文译文

中文译本译自英文修订 [9620cc73](https://github.com/OpenLogicProject/OpenLogic/tree/9620cc73f9c8e0ad003c514a5d3748f29611c4c0)。此后英文有两类改动。Open Logic Project 截至 2026 年 11 月 24 日的修订
[2e19d095](https://github.com/OpenLogicProject/OpenLogic/tree/2e19d0957dca5effe1e739efb13018573bbc41ce) 改动了 71 个单元；本系列各语种译本发现的英文错误引出的 154 处英文修正，已于 2026 年 11 月 29 日向 Open Logic Project 提出（拉取请求
[451](https://github.com/OpenLogicProject/OpenLogic/pull/451)–[460](https://github.com/OpenLogicProject/OpenLogic/pull/460)）。本次更新（发行版 ZH-OLP-PUB-0007）把这些改动全部带入中文译文，此外不作其他改动。

## 所做的工作

- **改动带入中文译文**由 AI 完成：GPT-6.0 Astra（OpenAI），ChatGPT Pro 模式，2026 年 11 月 29 日 20:44 UTC 至 11 月 30 日约 01:56 UTC，十二种译文一并处理。中文部分，受影响的 540 个文件中每一处英文改动在 [`PROPAGATION.tsv`](PROPAGATION.tsv) 中各占一行：788 处已带入；518 处译文原已如此；253 处只涉及英文措辞（中文译文中没有的拼写、语法或句式）；6 处中文译文缺失的段落经翻译后补回。共 372 个文件改动。每个改动的文件都通过了随任务提供的检查，或检查的每条提示都在 [`CHECKS.tsv`](CHECKS.tsv) 中说明。陈述的核对见 [`CHECK_EVENTS.tsv`](CHECK_EVENTS.tsv)，所用的 45 个术语及其来源见 [`TERMS_USED.tsv`](TERMS_USED.tsv)，指南未能决定的情形见 [`OPEN_DECISIONS.md`](OPEN_DECISIONS.md)（十二种译文共用）。
- **整合、构建与检查**：Claude Opus 5.5（Anthropic），effort max，2026 年 11 月 30 日。构建所需的修补见 [`BUILD_REPAIRS.tsv`](BUILD_REPAIRS.tsv)：我们提出的英文修正中有一处 `\olref[qua]{}` 未指明标签（上游也已修正）；λ 演算 alpha、eta 两节的引用改正；上游在完整版中加入证明论的一行未采用，因为本版已在别处收录这些单元；上游新增的 `maxwidth` 环境已定义；`proofs-in-ax.tex` 的 `multline*` 中一个空行删去（修正后的英文没有该空行，空行会使公式出错）；排版放宽而正文不变（`\emergencystretch`）；两册的标题页和页脚注明本次更新；补充读本指向主读本的引用改为链接到本发行版的单卷 PDF（原先所指的 Zenodo 记录已不存在），并为同步后引用主读本陈述的地方新增 13 条修补（`supplement80-source/supplement/repairs.json` 中的 OLSUP-R019–R031，每条附理由）。
- **英文术语括注**：本版规则是术语在正文中首次出现处加英文括注，全书只出现一次。同步改写段落时删去了 10 处括注；新的英文又使 16 个术语在原括注之前出现。按同一规则，括注已补回或移到新的首次出现处；在命题逻辑部分与一阶逻辑部分共用的单元中，括注写成 `\iftag{notFOL}{（…）}{}`，只排印一次（与本版原有做法相同）；书中已不再出现的三个术语（一致收敛、最上方的最大秩切割、最右的最大秩切割）从对照表中删去；“斯科伦标准形（Skolem normal form）”随英文改为“斯科伦化结果（Skolemization）”。每处调整及理由见 [`GLOSS_MOVES.tsv`](GLOSS_MOVES.tsv)。对照表现有 920 处：主读本 845 处，补充读本 75 处。
- **结果**：主读本 747 页，补充读本 126 页，单卷阅读器 873 页；无错误、无未定义引用。920 处括注在合订本中均恰好出现一次。主读本有 11 行超出版心（前版 44 行），其中 8 行超过 2 pt，说明见 [`../qa.md`](../qa.md)；补充读本没有。

`source/content/` 中的英文仍为 9620cc73 修订（参考文献 `source/bib/open-logic.bib` 除外，取自修正后的英文）。[`ENGLISH_ERRATA_NEW.tsv`](ENGLISH_ERRATA_NEW.tsv) 收有这次工作中发现的关于已修正英文的十条记录（十二种译文共用）。

原作为 Open Logic Project 及其贡献者的作品（CC BY 4.0）；各章作者见书中。

## ZH-OLP-PUB-0008：英文原文的两处旧错误

[`ENGLISH_ERRATA_NEW.tsv`](ENGLISH_ERRATA_NEW.tsv) 的十条记录中，有六条（EN-002、EN-003、EN-007、EN-008、EN-009、EN-010）是我们的修正之前英文原文中已有的错误，已在 Open Logic Project 的拉取请求 [456](https://github.com/OpenLogicProject/OpenLogic/pull/456) 与 [460](https://github.com/OpenLogicProject/OpenLogic/pull/460) 中改正。中文译文沿袭了其中两处，ZH-OLP-PUB-0008 按英文的改正改正：

- “证明示例”一节：形如 φ, Γ ⇒ Δ, φ 的是 G3c 的恒等公理，其余公理是形如 ⊥, Γ ⇒ Δ 的相继式（EN-002，`proof-theory/sequent-calculus/proof-examples.tex`）；
- “正规 N2i-证明与 G2i 之间的转换”一节：主分支中除最后一个相继式（终相继式）外，每个相继式都是某消去规则的大前提，论证只需对第一个相继式用到这一点（EN-007，`proof-theory/normalization/translations.tex`）。

其余四条，中文译文原已正确。两个单元都在补充读本中（主读本不排印它们），主读本未变；每个单元在 `source/` 与 `supplement80-source/` 中的各份副本都已改正。逐条记录见 [`ENGLISH_ERRATA_CARRIED.tsv`](ENGLISH_ERRATA_CARRIED.tsv)。改正：Claude Opus 5.5（Anthropic），effort max，2026 年 11 月 30 日。合订本仍为 873 页；920 处英文术语括注的位置与 ZH-OLP-PUB-0007 相同；补充读本无错误、无未定义引用、无 overfull hbox。

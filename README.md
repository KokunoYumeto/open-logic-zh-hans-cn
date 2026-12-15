# Open Logic — 简体中文

本版收录全部 722 个单元。见[上游审议中的更正](PROPOSED_CORRECTIONS_CARRIED.tsv)。

中文翻译、英文术语括注和排版由人工智能生成，尚未经人工中文审校。GPT-6.0 Astra (ChatGPT Pro mode) 负责 2026 年 11 月的原文更新；GPT-6 Astra (ChatGPT Pro mode) 负责 2026 年 12 月的本地化迁移及本次同步。Claude Opus 5.5 (Anthropic) at effort max 负责 11 月更新的整合与检查，并编译和发布了 26.12 版本。

## 编译与更正

请检出英文原文提交 `a699128f`，再将此仓库克隆到 OpenLogic 的 locale/zh 目录中。以下命令编译完整文本、调试版本和一个章节。请对 content/ 中的文件提交更正请求。术语见 TERMS.tsv；也可以提交问题，说明“术语 X 应译为 Y”。

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -xelatex sets
latexmk -xelatex basics
```


# Open Logic — Simplified Chinese

The Chinese translation, English term glosses and typesetting were produced by AI. There has been no human Chinese review. GPT-6.0 Astra (ChatGPT Pro mode) applied the November English revisions. GPT-6 Astra (ChatGPT Pro mode) prepared the December layout migration and carried out this synchronization. Claude Opus 5.5 (Anthropic) at effort max integrated and checked the November update and built and published the 26.12 edition.

Check out upstream OpenLogic at `a699128f`, then clone this repository as `OpenLogic/locale/zh`. Start the following commands in `locale/zh`. The root `latexmkrc` selects xelatex; a command started in a content subdirectory names its engine explicitly. Install TeX Live with the packages and fonts in BUILD.md.

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -xelatex sets
latexmk -xelatex basics
```

Use the corresponding filename for any part, chapter, or standalone section. The files in `include/` are templates loaded by content files.

Send a pull request changing a file under `content/`. For a terminology correction, consult `TERMS.tsv`, identify the token and its `set_in` location, and open an issue saying “term X should be translated as Y”. `STATUS.tsv` records the source revision and hashes. The English files come from `a699128f`. See [the carried corrections](PROPOSED_CORRECTIONS_CARRIED.tsv) for differences still under upstream review.

The original credits and licenses remain in this repository. This migration and its added documentation are AI-produced by GPT-6 Astra (ChatGPT Pro mode). No human review is claimed.

## Provenance and earlier instructions

The supplied release instructions and credits are preserved byte for byte:

- [README.md](edition/README.original.md)

The commands above use the current common layout. Historical release and packaging commands remain in those linked originals.

[Contribution guide](CONTRIBUTING.md) · [Terminology](TERMS.tsv) · [Source status](STATUS.tsv) · [Exact migration record](README_MIGRATION.json)

[Published editions](EDITIONS.tsv)

[CITATION.cff](CITATION.cff) · [LICENSE.md](LICENSE.md)

[Earlier migrated README, preserved exactly](edition/README.before-instruction-migration.md)

This documentation was finalized by GPT-6 Astra (ChatGPT Pro mode). AI-produced; no human review is claimed. New documentation: CC BY 4.0.


## 输出文件 / Output filenames

- `open-logic-complete-zh.pdf`
- `open-logic-debug-zh.pdf`

The source filenames stay unchanged. `latexmk` writes `<source>-zh.pdf`, including commands run in `content/`. The matching auxiliary files use the same suffix. Each driver supplies its original basename as `\oljobname`, so the complete-text tags are loaded.

# Simplified Chinese comparison and reader checks

Run in the common working directory above `run`, with the verified English and Chinese sources, extracted control material under `src`, the restored TeX installation and the candidate tree in place. Keep a replay separate from the reviewed outputs. A newly generated PDF can have a different digest, even for the same inputs.

## Source comparison

```bash
bash run/scripts/resources.sh 'Chinese occurrence reconciliation'
for stage in base final
do
  python -B run/scripts/reader/in031.py zh-Hans "$stage"
  python -B run/scripts/reader/queue031.py zh-Hans "$stage"
done
python -B run/scripts/reader/bind031.py zh-Hans
python -B run/scripts/reader/bind031.py zh-Hans --release
python -B run/scripts/reader/rows031.py zh-Hans --release
```

The signed comparison precedes the compile-only repair at reductions.tex lines 254 and 267. To reproduce the signed view, reverse only the paragraph repair by its exact before and after spans in an isolated copy first. Restore those two comment lines afterward and run `python -B run/scripts/reader/post031.py zh-Hans` to reproduce the current-content cross-check at `comparison/POST_COMPILE.tsv`. The original ledger is preserved.

The comparison uses document bodies without comments. Formula extraction and normalization come from the supplied `audit_formulas_local.py`. Label and reference commands retain their argument strings and namespaces, removing whitespace. Multiplicity is counted separately for each unit and kind. A sequence comparison gives locations for the unmatched occurrences after equal multiplicities are cancelled. The comparison tables preserve both bag digests. The empty residual-delimiter report is a separate check. Table line skips resembling display openers are independently tested in `ROWSPACING.tsv`.

`QUEUE.tsv` is a set of leads. A projected line number is a location aid when only one side has a residual object. The exact side-specific line lists are in `GAPS.tsv`. Use `queue031.py zh-Hans base 1501` for a local window. The four single-letter files in the comparison directory contain passage assessments. The Focused file documents the supplementary readings of ambiguous spacing or hunk matches, including the six clusters where a changed-line bag could otherwise have been used more than once. The remaining proposal rows consume individual removals and additions from their named PR hunk, with no occurrence reused. The arrangement rows compare the ordered character stream after grouping, spacing, delimiter, ellipsis and macro-spelling normalization. Their signature is in the assessment field. References and labels never use this arrangement rule.

`INITIAL.tsv` and `RESOLUTION.tsv` cross-index initial and final groups by file, kind and both exact normalized occurrence bags, choosing the nearest coordinates in a tie. File repair identifiers refer to `REPAIR.tsv`. A repair reading includes the initial diagnosis and the disposition. Any group that survives a repair is still accounted for, and every new residual signature requires a Revised reading of its own. Run the binding command without the release flag after any new edit to list fresh residuals. Recheck changed source hashes and the proposal register before issuing a new result.

## Reader production

The TeX scripts write a separate directory per target and a native receipt in its build directory. The chapter and section use the same command sequence as the long jobs with `sets` and `basics` in place of `complete`. Run the chapter cache comparison after linking the chapter. For the two long targets, run the preview after native convergence. The preview can run alongside the XDV converter if it finishes before the final gates.

```bash
python -B run/scripts/reader/cache_compare.py zh-Hans
target=complete
python -B run/scripts/reader/preview.py zh-Hans "$target"
python -B run/scripts/reader/xdv.py zh-Hans "$target"
python -B run/scripts/reader/gates.py zh-Hans "$target"
python -B run/scripts/reader/bind.py zh-Hans "$target"
```

The converter adapter is derived from the six pinned helpers named in the LINK_TOOLS tables. Bounds for matching glyphs are reused within one 32-page worker in the long jobs. The chapter control compares its complete typed report with the one from the independently reset cache. When an outline title schedule applies, place it in `records/zh-Hans/reader/TITLES_<target>.tsv` within the run before the gates. The title update extends the link certificate. It must preserve the preceding bytes, all existing streams and the inverse of each selected object, including the action. The title pilot command is `python -B run/scripts/reader/outline.py --pilot zh-Hans`.

Each page listed in the target's VIEWS table needs a direct observation. The diagnostic list comes only from mapped repairs, active boundary checks, page flags and changed images when replacing a print. A diagnostic unit outside the recorder has no pages. A nested table follows its host and caption. Store the observations as `temp/tex/zh-Hans/<target>/review/notesNNN.txt`, with physical page number, one space and the observation on each line. Use the prefix “Finding.” for a defect. Multiple files can partition the pages. The binding command requires exactly the listed pages and unique notes. Native observations transfer only through an exact PNG, sheet and physical-page comparison on the linked output, in addition to independent checks of every RGB sample at 108 dpi. The binding records are `PAGE_RECORDS_<target>.tsv` and `builds/<target>/READER_CHECKS.json`. Retain the original view and a separate observation when a new rendering changes the page.

Documentation licensed under CC BY 4.0.

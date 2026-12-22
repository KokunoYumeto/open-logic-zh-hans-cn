# Records of the full reading

Every file of this edition (777 files) was read against Richard Zach's English (the master branch of OpenLogicProject/OpenLogic, e96cf52b), sentence by sentence and formula by formula, by Claude Opus 5.5 (Anthropic) at effort xhigh, from 2026-12-22 16:34 to 2026-12-22 22:09 UTC. The changes are in commit [`ff308dd1`](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/commit/ff308dd1b5f8158da77924a6c1b90e1fd0a368df) and later commits that name this reading. A row whose reason names another model was written by that model.

- `full_reading_changes.tsv`: one row for each change: the file, the line, the kind of change, the text before and after, and the reason, which quotes his English at that place. The kinds:
  - `less` (86): words of his that had been dropped, put back;
  - `more` (93): words he does not have, taken out;
  - `meaning` (82): the meaning corrected;
  - `grammar` (35): the grammar corrected;
  - `term` (178): a term of the edition's glossary corrected;
  - `ours` (81): a correction of ours that his master does not have, taken out (it stays in our separate list of proposed corrections);
  - `gloss` (87): the English term beside a technical term, put back (OpenLogic-translations#1).
- `english_glosses_restored.tsv`: the 118 English glosses that were missing from the text on 22 December 2026 (OpenLogic-translations#1), each with its status: put back as listed (`restored`), put back after a token (`restored-token`), with his word instead of the list's (`restored-different`), at another term because the listed one no longer occurs (`restored-other-term`), still present (`present`), or no longer needed, with the reason (`not-needed`). Placed by Claude Opus 5.5 (Anthropic) at effort xhigh.
- `full_reading_ledger.tsv`: one row for each file read: its paragraphs, its changes and the places where his own text has a slip. A later row for the same file counts it again after a later change.

Where his own text has a slip (572 places), the edition keeps his reading. These places are reported to him separately and are not listed here.

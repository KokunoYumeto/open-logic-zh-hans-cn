# Simplified Chinese proposed corrections

The root register has 1,400 separate edits in 405 files. Its SHA-256 is `5af74652142b6df5c64fa31591d2237dfdc0cc4246257a853c4c4e9d98aec228`. The 15 open PRs account for 1,257 of these edits and 96 individual errata account for 143 more. The count measures retained changes. A proof step and its application can supply different rows. Repeated historical observations of one change do not multiply it.

## Reading the register

The number after the filename gives the Chinese line or inclusive range. The parenthesis locates the accepted English. The last cell identifies the PR or one unambiguous source identifier from the errata table. The two quotations preserve the indicated source text with tabs and line boundaries flattened. Each data line links by physical line number, counting the header as line 1, to its own explanation and file and quotation hashes in CARRIED_EDITS.tsv.

SOURCES.tsv binds the refreshed December 13 diffs. A key such as 475-35 means hunk 35 of PR 475. The PR files yield 915 hunks, of which 899 support at least one retained edit. PR_DISPOSITIONS.tsv explains separate edits within hunks and the remaining 16, including supported alternatives. The five lines of MESSAGE_001.tsv cover the four requested passages. The normalization passage contains distinct changes in prose and display.

E followed by a number denotes the corresponding logical record of ERRATA_FOR_RICHARD.tsv, counting from one after the header. ERRATA_CROSSWALK.tsv distinguishes specific citations from nearby register lines. Nearness is a search aid, not evidence of adoption. For instance E717 is covered once by 480-30, while E703 supports the distinct argument in the biconditional case. When an English description moved, the quoted text supplies the anchor where possible. Final quotations use the reviewed lines.

## Reading the November history

PROPAGATION_REVIEW.tsv gives a separate decision for each of 1,565 records. There are 583 accepted cases, 979 retained proposals and three returns. The returns concern the example reference at 389, the scope of modus ponens at 546 and the initial-sequent description at 934. The last keeps the independently accepted bracket correction. ENGLISH_ERRATA_CARRIED_REVIEW.tsv accounts for six additional retained proposals. ENGLISH_ERRATA_NEW_REVIEW.tsv checks ten historical leads, including those six.

The history's register references give all the edits for the corresponding source key, with the reason indicating the relevant aspect. A followed by a number refers to the hunk of the accepted net change in ACCEPTED.tsv. A alone denotes accepted wording, including changes earlier than this interval or English grammar with no distinct Chinese counterpart. Line fields are blank when a lead has no distinct textual replacement to locate. The file hashes still identify both witnesses. The locator projections in PR_HUNKS.tsv, ACCEPTED.tsv and ERRATA.tsv guide review. Only the public register and CARRIED_EDITS.tsv identify the exact lines adopted for each retained change.

Run `python -B run/scripts/prop/adjudicate.py --verify` from the production root with the source inputs, restored English and Chinese witnesses and final candidate in place. This reproduces the register, dispositions, references and quotation hashes from the source lines and saved decisions. It adds no new check events.

CC BY 4.0

# OLP_FIVE_SYNC • Checkpoint 01

Work continues on Chinese. The complete and diagnostic readers are building. Next come their final checks, the page reviews and staging.

## Received

Message 001 is in force. The 13 December diff ZIP matched its 210,615 bytes and digest. All four named proposals are carried. The normalization passage contains two distinct edits.

- #475 in `content/computability/recursive-functions/primes.tex`, English 15-17 and Chinese 13-15, register line 57. Divisibility is defined by multiplication. Only for positive divisor is it explained by remainder. The separate negative clause follows English.
- #475 in `content/turing-machines/machines-computations/introduction.tex`, English 119 and Chinese 81, register line 1361. Zuse's workshop in Berlin replaces the living room.
- #482 in `content/proof-theory/proof-search/introduction.tex`, English 103-104 and Chinese 83-84, register line 1031. The chapter restricts validity to finite sequents of equality-free first-order sentences, the passage singled out in message 001.
- #483 in `content/proof-theory/propositions-as-types/normalization.tex`, English 40-41 and Chinese 38-39, register line 1056. Complexity counts principal beta redexes and is zero on beta-normal terms.
- #483 in `content/proof-theory/propositions-as-types/normalization.tex`, English 42-45 and Chinese 40-43, register line 1057. The maximum in the display ranges over principal beta redex subterms.

## Findings and tests

- in_042 item 2 is already settled in the Chinese base. The supplement readme contains no removed-record link. The whole repository scan also returned zero such links.
- The old card’s count of two stale targets describes that former release. Against the current base, 550 target values differ when resolved at the repository root. The retained subdirectory’s separate inventory has 247 divergent hashes and an entry for a relocated driver. Rehash the 722 pairs against STATUS.tsv, the 80 archived pairs against the retained masters and the 265 inventory entries against their actual files. README_MIGRATION.json locates the driver and verifies its digest.
- The historical traceback and reviewer records needed 32 absolute references removed. Two style comments carried contact addresses. The preflight and full repeat in records/zh-Hans/asset_preflight and asset_clean show the four paths before correction and zero remaining hits.
- Earlier targeting required individual resolution of three entries. See PROPAGATION_REVIEW.tsv rows keyed 389, 546 and 934 and the corresponding repair records. The remaining 1,562 are accepted or listed. The early PDF bookmark conversion also drops mathematical names, distinguishable by matching section headings to the TeX conversion warnings. The metadata repair is in progress.
- The Chinese translator credit in the initial record is general AI production. Later update and migration credits are separately documented. No named model currently needs a setting supplied.

### Accepted English

These are findings for upstream. The edition keeps the accepted text except where it already carries a documented proposal.

- zh-Hans-remainder in `content/computability/recursive-functions/primes.tex` at 17-18. The remainder interchanges the divisor and dividend. For \(x>0\) take the remainder of \(y\) divided by \(x\). For \(x=2,y=4\), divisibility holds while division in the printed order has positive remainder. The existing Chinese text had neither version of that clause.

- zh-Hans-ax-premise in `content/intuitionistic-logic/soundness-completeness/soundness-axd.tex` at 40-42. The last entailment loses the index of the premise. Write \(\Gamma \Entails !A_n\) in this case. The assumption concerns \(!A_n\). A premise need not entail some different formula \(!A\).

- zh-Hans-bhk in `content/intuitionistic-logic/introduction/bhk-interpretation.tex` at 102-103. The first occurrence omits the parameter of the curried function. Use \(k_{g,M}\) for both occurrences. The subsequent evaluation depends on both the construction and the function. The current edition retains the shorter first occurrence.

- zh-Hans-recursive-index in `content/computability/recursive-functions/trees.tex` at 49-56. The last index in the helper is inclusive but the application gives the length. The display also drops the subscript. Use a count with an empty base, or adjust the last index and specify the empty case. Keep the function name consistent. Neither the level correction in PR 475 nor the parallel erratum alters the recursion. The release follows the accepted definition.

- zh-Hans-eigen-n1 in `content/proof-theory/natural-deduction/rules-N1.tex` at 128-131. The displayed subproof typically starts from a witness instance, so an unrestricted ban on occurrence in open assumptions excludes intended applications. Exclude the discharged witness assumptions and name the conclusion, major premise and remaining open assumptions. Erratum 896 addresses a distinct table with different rule statements. This caption retains the accepted wording.

- zh-Hans-tc-initial in `content/incompleteness/arithmetization-syntax/proofs-in-lk.tex` at 79-80. The prose calls the paired leaf code the number of the initial sequent. Describe the pair as the number of the derivation consisting of that initial sequent. The first component is the arity marker for a leaf, and the second already holds the sequent code.

The comparison and test identifiers are in CHECKS.tsv with their dates in CHECK_EVENTS.tsv. Message 001 introduced no additional theorem. The first complete pass stopped at an empty line left by our diagram correction. Two comment lines now prevent paragraph tokens inside the display. We are rerunning the checks. No input is blocking progress. A release receipt for the initial Chinese translation naming its translator model and setting would refine the earlier general AI credit if such a record exists.

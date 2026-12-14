# SPDX-License-Identifier: MIT
from events import *
from collections import Counter
ed='zh-Hans'
rel=R/'releases'/ed
d=D/ed
f='PROPOSED_CORRECTIONS_CARRIED.tsv'
register=Path('work/locale')/ed/f
count=len(read(register))
assert count==1400
pr=read(d/'proposals/PR_DISPOSITIONS.tsv')
cases=[('475-35','15-17'),('475-51','119'),('482-46','103-104'),('483-70','40-41'),('483-70','42-45')]
evidence=[]
for key,lines in cases:
 row,=[r for r in pr if r['key']==key and r['en_lines']==lines]
 i=row['register_line']
 assert read(register)[int(i)-2]['the proposal']==row['proposal']
 add('001-'+key+'-'+lines,ed,'Telegram 001 wording',row['file'],'English '+lines+', Chinese '+row['zh_lines']+', correction register line '+i,row['reason'],kind=review)
 evidence.append(f"- {row['proposal']} in `{row['file']}`, English {lines} and Chinese {row['zh_lines']}, register line {i}. "+row['reason'])
pages={}
for target in ('sets','basics'):
 book=obj(rel/'builds'/target/'READER_CHECKS.json')
 assert book['pass'] and book['pages_reviewed']==book['pages']
 pages[target]=book['pages']
assert sum(pages.values())==8
findings=read(R/'ENGLISH_FINDINGS.tsv')
ledger=read(R/'REPAIR.tsv')
checks=read(R/'CHECKS.tsv')
brief="""0 of 5 release packages made. Remaining in order are zh-Hans, hi, id, jv and gu.  
Chinese is in production. The complete and diagnostic XeLaTeX builds are running. Check the final logs, links and pages next, then stage the assets and hub change.  
Chinese page review covers 8 of 8 standalone pages. No complete or diagnostic pages are credited yet. Their final pagination and diagnostic selection are still being determined.
"""
(R/'README.md').write_text(brief+f"""
# Open Logic • Five editions • Checkpoint 01

Work continues. This is a recovery point, with a partial Chinese package. The GitHub publication steps belong to the maintainer. No live release or public readback has been claimed.

## Evidence at this point

- All 722 indexed Chinese source paths are present. The incoming import check resolved all 734 occurrences. The English baseline is `a699128f273f258ed289b7219c29db3a037c4877`. The supplied Chinese base is `a1adea5e547394ee267d946fc968bc78b570a103`.
- The history tables cover 551 serial and 540 net changes. 497 serial changes are represented in the edition, 46 do not reach a translation, and eight required repairs. See `ENGLISH_HUNKS_zh-Hans.tsv` and `records/zh-Hans/hunks/CUMULATIVE.tsv` for the passages and their decisions.
- Structural screening found 42 files for reading. The 39 residual structural flags after repair are accounted for individually. See `records/zh-Hans/structure/PASSAGES.tsv` and the comparison and proposals directories.
- The register contains {count:,} carried corrections across 405 files. Inspect `releases/zh-Hans/repo/{f}` with `records/zh-Hans/proposals/CARRIED_EDITS.tsv`. The latter gives the reasons, source identities and hash bindings for the four-column register. The 1,565 November entries break down into 583 in the accepted English, 979 retained proposals and three restorations. Six of six carried errata have register entries. See the three review tables under records/zh-Hans/proposals.
- The sets chapter has seven inspected pages, basics one. Records under `releases/zh-Hans/builds/` bind the images and logs to the actual output. No preliminary long build counts toward the shipment. The first complete pass stopped at page 684 with a paragraph inside a display. The repair at reductions.tex lines 254 and 267 puts a comment on each emptied label line. Both jobs must pass again. Bookmarks that lost the names of Greek letters during TeX conversion are under review.
- The earlier two-volume package lost a pointer when its old driver moved. The archive and the active index are repinned separately. The working-tree privacy recheck passed after a failed initial scan. The recursive check on the release assets is still to come.

## Recovery

Extract the independently readable volumes of this checkpoint into one directory. Run `python -B scripts/recover.py .` there to reconstruct identical paths or large files and verify the root inventory. This directory is named `run` in the production scripts. Run the remaining commands from its parent.

1. Measure the storage and memory with `bash run/scripts/resources.sh restore`. Supply the original files in `upload` and verified Drive archives in `depot`. Consult `records/INPUTS.tsv`, `records/REUSED_SOURCES.tsv`, the resource log and the TeX inventories.
2. Use the original English and hub repository archives to populate `trees/en` and `trees/hub` with their repository contents. Place the manifest and repository metadata for each under `depot/en` and `depot/hub`. Validate with `python -B run/scripts/restore.py en hub`. Prepare only Chinese with `python -B run/scripts/restore.py zh-Hans` and `python -B run/scripts/extract_controls.py zh-Hans`.
3. Apply the partial overlay with `python -B run/scripts/reconstruct.py zh-Hans`. Verify the historical logs with `python -B run/scripts/events.py`. The release folder’s file list covers the whole working repository. The outer inventory covers the material delivered in this checkpoint.
4. Resume the two long builds from the indexed trees. Regenerate a transient output if necessary. Preserve the reviewed standalone PDFs and their evidence. Complete one package before opening the next repository.

New code is MIT licensed. New documentation is CC BY 4.0. The textbooks and retained material retain their own licenses and attribution. Production credits in these records follow the project convention for GPT-6 Astra (OpenAI), ChatGPT Pro mode. The historical Chinese credit evidence is in `records/zh-Hans/CREDITS.tsv`.
""")
(R/'PROGRESS.md').write_text(brief+f"""
## First interval • 13 December 2026 • UTC

Work began at 20:46:02. Inputs were checked before Chinese was opened. Only Chinese was extracted among the five. Message 001 superseded the earlier PR evidence. The 15 updated proposal comparisons and the accepted-history comparison use separate tables.

{len(ledger)} text repair records in {len(set(r['file']for r in ledger))} files replay from the input copy. The checks cover the accepted text, the indexed content, the two small readers, their links and the current inventory. Earlier failures remain in chronological order. Their independent rechecks carry separate IDs.

The long builds and page records still control release readiness. Also remaining are final compilation and font receipts, the consolidated comparison check, recursive release scan, bilingual release notes, local commit and tag test, catalogue projection and site validation. No other edition is in progress.
""")
(D/'HOW_THE_RUN_WORKED.md').write_text("""# How the run worked

## First interval

The production team used the supplied accepted tree, history patches, repository manifests, previous release records and an updated set of open pull requests. The edition queue is serial. Within Chinese, independent work covered TeX and font resolution, the 30 November amendments, formula and reference alignment, the history changes, and the structural and release checks. Every worker used the same verified input. The active Chinese tree was kept separate from its base.

The expensive reading was at the places where edit histories overlap. The serial map catches a short-lived intermediate reading even where the cumulative patch shows only its replacement. The formula pass separates changed mathematical assertions from reorderings and changes of identifier. The structural pass also catches missing prose with no changed formula. Only flagged passages were compared. The register preserves the actual text at each location. The separate evidence file distinguishes multiple edits in one hunk. A second check removed a duplicate attribution to an erratum where PR 484 already covered the same substitution.

The build process uses isolated job directories. Each small reader was printed and checked separately. Font traces identify collection faces. The vector link test checks the actual printed paths and the contact sheets support individual page observations. Convergence of the two large books takes longer than the short examples and proceeds while source records are checked.

The delivered overlay is derived by comparing the entire candidate against the supplied base. A script verifies that applying the recorded changes gives exactly the current repository inventory. Verification of a staged source asset will include all members of the archive. Each checkpoint has a separate outer manifest. Superseded media stay in the first checkpoint that captured them with receipt entries for subsequent restores.
""")
msg="""# OLP_FIVE_SYNC • Checkpoint 01

Work continues on Chinese. The complete and diagnostic readers are building. Next come their final checks, the page reviews and staging.

## Received

Message 001 is in force. The 13 December diff ZIP matched its 210,615 bytes and digest. All four named proposals are carried. The normalization passage contains two distinct edits.

"""+'\n'.join(evidence)+"""

## Findings and tests

- in_042 item 2 is already settled in the Chinese base. The supplement readme contains no removed-record link. The whole repository scan also returned zero such links.
- The old card’s count of two stale targets describes that former release. Against the current base, 550 target values differ when resolved at the repository root. The retained subdirectory’s separate inventory has 247 divergent hashes and an entry for a relocated driver. Rehash the 722 pairs against STATUS.tsv, the 80 archived pairs against the retained masters and the 265 inventory entries against their actual files. README_MIGRATION.json locates the driver and verifies its digest.
- The historical traceback and reviewer records needed 32 absolute references removed. Two style comments carried contact addresses. The preflight and full repeat in records/zh-Hans/asset_preflight and asset_clean show the four paths before correction and zero remaining hits.
- Earlier targeting required individual resolution of three entries. See PROPAGATION_REVIEW.tsv rows keyed 389, 546 and 934 and the corresponding repair records. The remaining 1,562 are accepted or listed. The early PDF bookmark conversion also drops mathematical names, distinguishable by matching section headings to the TeX conversion warnings. The metadata repair is in progress.
- The Chinese translator credit in the initial record is general AI production. Later update and migration credits are separately documented. No named model currently needs a setting supplied.

### Accepted English

These are findings for upstream. The edition keeps the accepted text except where it already carries a documented proposal.

"""+'\n\n'.join('- '+r['id']+' in `'+r['file']+'` at '+r['line']+'. '+r['defect']+' '+r['correction']+' '+r['reason'] for r in findings)+"""

The comparison and test identifiers are in CHECKS.tsv with their dates in CHECK_EVENTS.tsv. Message 001 introduced no additional theorem. The first complete pass stopped at an empty line left by our diagram correction. Two comment lines now prevent paragraph tokens inside the display. We are rerunning the checks. No input is blocking progress. A release receipt for the initial Chinese translation naming its translator model and setting would refine the earlier general AI credit if such a record exists.
"""
(R/'OLP_FIVE_SYNC_checkpoint_01_out.md').write_text(msg)

0 of 5 release packages made. Remaining in order are zh-Hans, hi, id, jv and gu.  
Chinese is in production. The complete and diagnostic XeLaTeX builds are running. Check the final logs, links and pages next, then stage the assets and hub change.  
Chinese page review covers 8 of 8 standalone pages. No complete or diagnostic pages are credited yet. Their final pagination and diagnostic selection are still being determined.

# Open Logic • Five editions • Checkpoint 01

Work continues. This is a recovery point, with a partial Chinese package. The GitHub publication steps belong to the maintainer. No live release or public readback has been claimed.

## Evidence at this point

- All 722 indexed Chinese source paths are present. The incoming import check resolved all 734 occurrences. The English baseline is `a699128f273f258ed289b7219c29db3a037c4877`. The supplied Chinese base is `a1adea5e547394ee267d946fc968bc78b570a103`.
- The history tables cover 551 serial and 540 net changes. 497 serial changes are represented in the edition, 46 do not reach a translation, and eight required repairs. See `ENGLISH_HUNKS_zh-Hans.tsv` and `records/zh-Hans/hunks/CUMULATIVE.tsv` for the passages and their decisions.
- Structural screening found 42 files for reading. The 39 residual structural flags after repair are accounted for individually. See `records/zh-Hans/structure/PASSAGES.tsv` and the comparison and proposals directories.
- The register contains 1,400 carried corrections across 405 files. Inspect `releases/zh-Hans/repo/PROPOSED_CORRECTIONS_CARRIED.tsv` with `records/zh-Hans/proposals/CARRIED_EDITS.tsv`. The latter gives the reasons, source identities and hash bindings for the four-column register. The 1,565 November entries break down into 583 in the accepted English, 979 retained proposals and three restorations. Six of six carried errata have register entries. See the three review tables under records/zh-Hans/proposals.
- The sets chapter has seven inspected pages, basics one. Records under `releases/zh-Hans/builds/` bind the images and logs to the actual output. No preliminary long build counts toward the shipment. The first complete pass stopped at page 684 with a paragraph inside a display. The repair at reductions.tex lines 254 and 267 puts a comment on each emptied label line. Both jobs must pass again. Bookmarks that lost the names of Greek letters during TeX conversion are under review.
- The earlier two-volume package lost a pointer when its old driver moved. The archive and the active index are repinned separately. The working-tree privacy recheck passed after a failed initial scan. The recursive check on the release assets is still to come.

## Recovery

Extract the independently readable volumes of this checkpoint into one directory. Run `python -B scripts/recover.py .` there to reconstruct identical paths or large files and verify the root inventory. This directory is named `run` in the production scripts. Run the remaining commands from its parent.

1. Measure the storage and memory with `bash run/scripts/resources.sh restore`. Supply the original files in `upload` and verified Drive archives in `depot`. Consult `records/INPUTS.tsv`, `records/REUSED_SOURCES.tsv`, the resource log and the TeX inventories.
2. Use the original English and hub repository archives to populate `trees/en` and `trees/hub` with their repository contents. Place the manifest and repository metadata for each under `depot/en` and `depot/hub`. Validate with `python -B run/scripts/restore.py en hub`. Prepare only Chinese with `python -B run/scripts/restore.py zh-Hans` and `python -B run/scripts/extract_controls.py zh-Hans`.
3. Apply the partial overlay with `python -B run/scripts/reconstruct.py zh-Hans`. Verify the historical logs with `python -B run/scripts/events.py`. The release folder’s file list covers the whole working repository. The outer inventory covers the material delivered in this checkpoint.
4. Resume the two long builds from the indexed trees. Regenerate a transient output if necessary. Preserve the reviewed standalone PDFs and their evidence. Complete one package before opening the next repository.

New code is MIT licensed. New documentation is CC BY 4.0. The textbooks and retained material retain their own licenses and attribution. Production credits in these records follow the project convention for GPT-6 Astra (OpenAI), ChatGPT Pro mode. The historical Chinese credit evidence is in `records/zh-Hans/CREDITS.tsv`.

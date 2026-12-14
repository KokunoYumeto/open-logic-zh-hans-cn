# Replaying the TeX checks

The build uses the three archives listed in `TEX_SOURCES.tsv`. The table identifies all eight extracted members, each archive digest, the individual member digests and the expected member sizes. Verification reads the compressed archive sizes and digests directly from the supplied prompt. The input archives remain with their owners.

## Fresh installation

Use the same Debian TeX environment, providing the system TeX binaries, Fontconfig, dpkg and Python 3.11 or later. The version criterion is the executable and package digests in `TEX_VERIFICATION.tsv`. Copy the returned scripts to `run/scripts` in an empty working directory, put the supplied prompt in `upload` and prepare the three complete archives under their original names in `depot`. The working directory should have no previous `runtime` link and no existing event ledgers. From that working directory run

```sh
mkdir -p run/records
python -B run/scripts/tex/installation.py --install
source runtime/tex-env.sh
```

The installer reads the archive list and restore helpers directly from their verified members. It downloads the 25 Debian packages in `TEX_PACKAGES.tsv`, checks every package before extraction and records the retained and omitted payload sizes. It binds the supplied configuration helper to the fresh work directory, builds formats and maps, verifies the auxiliary archive in `TEX_AUXILIARY.tsv` and generates its two Docstrip products. Both substitutions are exact working-directory bindings. No previous translation tree is required.

## This run

An available installation already held these payloads. The verification branch ran with the same command, omitting `--install`. The 25 extraction receipts were checked against both the pinned archive table and the independent package counts. Verification also checks all three selected executable hashes, nineteen package lookups, eleven font families, the separately downloaded archive and both Docstrip products. The three formats are generated locally, so the check records both hashes and verifies the new format location and build log. The current receipts do not claim a second download of the Debian packages.

## Font evidence

`FONTS.tsv` combines the per-edition tables. Rows distinguish trials from production and give a SHA-256 digest for each loaded file. The source prefixes identify private runtime files, system resources and any fonts supplied by the edition itself. Names under these prefixes are inventory keys. Search paths and local machine names are omitted. A recorder pass named `last` is the recorder retained beside the final engine output. Metrics and mapping files have no embedded font number. For outline resources the native and linked object numbers identify the PDF subsets matched to the opened font file.

For XeLaTeX, `fonts.py` compares every recorder with the files opened during ordinary and reader-link conversion. It inspects the actual collection index and name table. For the two Noto CJK collections the shared CFF name refers to the common outlines and the selected face at index 2 is Simplified Chinese. The per-edition Fontconfig report gives the matching digest and face. The checks also verify embedded data and subset-name multiplicities in the linked PDF.

CC BY 4.0


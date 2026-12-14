#!/bin/bash
# SPDX-License-Identifier: MIT
# Keep a short-lived private snapshot while the current production resumes.
set -euo pipefail
num=$1
bash run/scripts/resources.sh "Checkpoint $num, measured snapshot and streamed assembly"
python -B run/scripts/delta.py "$2" "$num"
python -B run/scripts/events.py
python -B run/scripts/verify.py
df -h .
home=$(pwd -P)
mkdir -p deliveries
snap=$(mktemp -d "$home/snapshot-XXXXXXXX")
ln -s "$home/deliveries" "$snap/deliveries"
python -B run/scripts/snapshot.py "$snap/run"
echo "Fixed inputs for $num"
(cd "$snap" && python -B run/scripts/pack.py "$num")
for p in FILE_LIST.tsv SPLIT_FILES.tsv CHECKPOINT_LEFT_OUT.tsv LEFT_OUT.tsv records/EXHIBITS.tsv
do if test -f "$snap/run/$p"; then cp "$snap/run/$p" "run/$p"; fi
done
python -B -c 'import sys,shutil,pathlib; p=pathlib.Path(sys.argv[1]); assert p.parent==pathlib.Path.cwd() and p.name.startswith("snapshot-");shutil.rmtree(p)' "$snap"

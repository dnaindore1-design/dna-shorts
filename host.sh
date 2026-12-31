#!/bin/bash
# Puts the given videos on the "media" branch (replacing older ones) and prints a public link for each.
set -e
R="$(git -C "$(dirname "$0")" remote get-url origin)"; T=$(mktemp -d); cp "$@" "$T"/; cd "$T"
git init -q -b media; git add .; git commit -qm "Videos for upload"; git push -qf "$R" media
S=$(git rev-parse HEAD)
for f in *.mp4; do U="https://raw.githubusercontent.com/dnaindore1-design/dna-shorts/$S/$f"; for i in 1 2 3 4 5; do [ "$(curl -sL "$U" | sha256sum | cut -c1-64)" = "$(sha256sum "$f" | cut -c1-64)" ] && { echo "$U"; break; }; sleep 4; [ $i = 5 ] && { echo "NOT READY $U"; exit 1; }; done; done

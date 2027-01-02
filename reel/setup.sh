#!/bin/bash
# bash reel/setup.sh <template folder, e.g. 02-hyperkalemia> <new work folder>: everything needed to make a Reel
set -e
H="$(cd "$(dirname "$0")" && pwd)"; W="$2"; mkdir -p "$W/v"; cp "$H/$1"/* "$H"/common/* "$H"/fonts/* "$W"/
C="$HOME/dna-cache/kokoro-full"; bash "$H/../setup.sh"; pip install --break-system-packages -q scikit-image
[ -f "$C/kokoro-multi-lang-v1_0/model.onnx" ] || { mkdir -p "$C"; curl -fsSL --retry 3 -o "$C/k.tbz" https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/kokoro-multi-lang-v1_0.tar.bz2; tar xjf "$C/k.tbz" -C "$C"; rm "$C/k.tbz"; }
cd "$W"; [ -d node_modules/three ] || { npm init -y >/dev/null; npm i three@0.188 esbuild >/dev/null 2>&1 || npm i three esbuild >/dev/null; }
python3 sdf.py >/dev/null; python3 heart.py >/dev/null; npx esbuild w.js --bundle --minify --outfile=w.b.js --log-level=error
echo "ready: cd $W ; export DNA_ENGINE=$H/../engine"

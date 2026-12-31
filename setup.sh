#!/bin/bash
# Installs the voice engine and speech checker. Safe to run again.
set -e
export DNA_CACHE="${DNA_CACHE:-$HOME/dna-cache}"; mkdir -p "$DNA_CACHE"; cd "$DNA_CACHE"
pip install --break-system-packages -q numpy pillow soundfile onnxruntime num2words scipy playwright espeakng-loader phonemizer-fork "sherpa-onnx==1.12.28" "sherpa-onnx-core==1.12.28"
B=https://github.com/k2-fsa/sherpa-onnx/releases/download
[ -f kokoro-int8-multi-lang-v1_0/voices.bin ] || { curl -fsSL --retry 3 -o k.tbz $B/tts-models/kokoro-int8-multi-lang-v1_0.tar.bz2; tar xjf k.tbz; rm k.tbz; }
[ -f sherpa-onnx-whisper-base.en/base.en-tokens.txt ] || { curl -fsSL --retry 3 -o w.tbz $B/asr-models/sherpa-onnx-whisper-base.en.tar.bz2; tar xjf w.tbz; rm w.tbz; }
ls /usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf /usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf >/dev/null
echo ready

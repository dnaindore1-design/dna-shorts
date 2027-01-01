# 3D clinical scenario Reel (sample, waiting for the owner's approval)
Topic of the sample: acute haemolytic transfusion reaction, stop the transfusion first. Sources: StatPearls NBK448158; NDSU nursing skill Y003. Not uploaded anywhere.

Copy this folder to a work folder, then: `npm i three esbuild`; `mkdir v; python3 voice_lines.py` (voice and tm.json); `npx esbuild w.js --bundle --minify --outfile=w.b.js`; `python3 render.py c frames.png 0.8 7 16 22.9` (check frames); `python3 mix.py` (sound); `python3 render.py r 0 690 p1.mp4` and `r 690 1362 p2.mp4` side by side (about 12 minutes); join with the concat demuxer and mix.wav.

Voice: Kokoro full model `kokoro-multi-lang-v1_0` from the sherpa-onnx tts-models release, unpacked to `../tts/`, speaker 33 (Indian male), with the Indian phonemes of `engine/voice.py`.

`w.js` holds the three 3D worlds (blood vessel; ward with bag, drip, monitor; patient's forearm), `reel.html` the text. All cuts follow tm.json. Burst times after the burst scene starts (1.1, 1.95, 2.7, 3.5, 4.2) must match in all three files. Fonts: Anton and Poppins (SIL OFL).

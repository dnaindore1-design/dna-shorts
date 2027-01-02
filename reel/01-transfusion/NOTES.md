# 3D clinical scenario Reel (sample, waiting for the owner's approval)
Topic of the sample: acute haemolytic transfusion reaction, stop the transfusion first. Sources: StatPearls NBK448158; NDSU nursing skill Y003. Not uploaded anywhere.

Copy this folder to a work folder, then: `npm i three esbuild`; `pip install scikit-image` and `python3 sdf.py` (makes mesh.js: gloved hand, patient, blanket); `mkdir v; python3 voice_lines.py` (voice and tm.json); `npx esbuild w.js --bundle --minify --outfile=w.b.js`; `python3 render.py c frames.png 0.8 7 16 22.9` (check frames); `python3 mix.py` (sound); `bash w1.sh 0 190 190 330 ...` twice side by side, each with its own list of first and last frames (pieces of at most 240 frames; longer ones ran out of memory). 4K output with the 3D at 1620 px wide takes about 20 to 25 minutes for 1270 frames; check the frame count of every piece; join with the concat demuxer and mix.wav.

Voice: Kokoro full model `kokoro-multi-lang-v1_0` from the sherpa-onnx tts-models release, unpacked to `../tts/`, speaker 33 (Indian male), with the Indian phonemes of `engine/voice.py`.

`w.js` holds the four 3D worlds (blood vessel; bag, drip and monitor close up; patient's forearm; the room with the patient in bed), `reel.html` the text. All cuts follow tm.json. Burst times after the burst scene starts (1.1, 1.95, 2.7, 3.5, 4.2) must match in all three files. Fonts: Anton and Poppins (SIL OFL).

`logo.png` is the full logo with the ribbon, sent by the owner on 2 January 2027. Show it whole, never cropped to a circle.

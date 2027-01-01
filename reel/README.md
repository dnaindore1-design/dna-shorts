# 3D clinical scenario Reel (sample, waiting for the owner's approval)
Topic of the sample: acute haemolytic transfusion reaction, stop the transfusion first. Sources: StatPearls NBK448158; NDSU nursing skill Y003. Not uploaded anywhere.

Copy this folder to a work folder, then: `npm i three esbuild`; `mkdir v; python3 voice_lines.py` (voice and tm.json); `npx esbuild w.js --bundle --minify --outfile=w.b.js`; `python3 render.py c frames.png 0.8 7 16 22.9` (check frames); `python3 mix.py` (sound); `python3 render.py r 0 640 p1.mp4` and `r 640 1153 p2.mp4` side by side (about 5 minutes); join with the concat demuxer and mix.wav.

`w.js` holds the two 3D worlds (blood vessel; ward with bag, drip, monitor), `reel.html` the text. Cut times follow tm.json, but the burst times (22.05 to 25.25) are fixed in all three files. Fonts: Anton and Poppins (SIL OFL).

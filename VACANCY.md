# Vacancy poster Shorts

Owner's request, 1 January 2027: every new nursing vacancy goes on the website and, as a poster Short with its details, on YouTube (Public), without being asked each time.

- Post only a vacancy whose notice is open on the official website. Posts, dates, qualification, age and fee must come from that notice. News reports, coaching sites and "expected" figures are not enough: report those to the owner and do not upload them, unless the owner has approved that exact poster.
- `vacancies/posted.json` lists every vacancy by `key`. `posted`: has a video id. `skip`: on the website before posters began, no poster. `waiting_owner`: poster made, upload only when the owner says yes. Never post a key twice. A later stage of the same vacancy (admit card, changed last date) is a new key.
- Look: the owner asked on 1 January 2027 for rich, attractive posters (3D art, big gold headline), not flat tables. Use `engine/poster.html` only.
- Make `vacancies/NN.json` (next number) in the shape of `01.json`: `head` (short, gold), `sub` (e.g. "नई भर्ती 2027, फॉर्म शुरू"), `hero`, `posts`, `posts_label`, exactly 3 `cards` [icon cal/org/web/cap/age/fee, label, short value] (usually last date, qualification, age), `note` (one line, e.g. form opening date or "फॉर्म से पहले आधिकारिक नोटिस पढ़ें"), `cta`, `sources`. Words like "आने वाली है" only for an approved "coming soon" poster. Leave out what the notice does not say; put the official website in the YouTube description.
- `hero`: "br" (Bihar map) or "x" (medical cross, for everything else). A new state map: in a venv `pip install bpy svgpathtools shapely`, then `python engine/3d/scene.py <state id in locs.json> <absolute path>/engine/heroes/<id>.png 1500 1280 90 "STATE NAME"` (about 1 minute). If that fails, use "x".
- `python3 engine/poster.py vacancies/NN.json` makes the 4:5 poster (for WhatsApp and Instagram) and a 9:16 still. Look at both: nothing cut off or overlapping ("CHECK" means shorten a text), and every number equals the notice. `python3 engine/vacancy.py vacancies/NN.json` makes the 20-second MP4.
- Send the owner the 4:5 poster with SendUserFile every time.
- `./host.sh out/DNA_Vacancy_NN.mp4` gives the public link. Before uploading, check the channel's recent uploads (playlist UUCFZE_GUQIemD95lPn78PnA) for the same vacancy.
- Zapier YouTube "Upload Video": category 27, public, made_for_kids false, default_language hi. Title `<Name>: <posts> पद, आखिरी तारीख <date> #shorts` (max 100 characters). Description: details, official link, "फॉर्म भरने से पहले आधिकारिक नोटिस पढ़ें", academy name, address, 7000921956, 4 or 5 hashtags.
- Right after each upload, save the video id in `posted.json` and push to main (pull first; do not touch `state.json`). At most 2 posters a day, the nearest last date first.

Map outlines: @svg-maps/india, CC BY 4.0.

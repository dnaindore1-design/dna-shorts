# Vacancy poster Shorts

Owner's request, 1 January 2027: every new nursing vacancy goes on the website and, as a poster Short with its details, on YouTube (Public) and Instagram (@dnaindore), without being asked each time to make it.

MOST IMPORTANT, owner's rule of 2 January 2027: show every poster to the owner before it is posted anywhere. Upload to YouTube or Instagram only after the owner has seen that exact poster and said yes in chat. Silence is not a yes. This comes before every other line in this file. Each Short goes to both YouTube and Instagram.

- Where to look: `DEPARTMENTS.md` (central bodies, 28 states, 8 union territories) with `coverage.json`. Permanent, contractual and संविदा posts all count. If only residents of one state or people registered with one council can apply, say so on the website, in the poster note and in the description.
- Post only a vacancy whose notice is open on the official website. Posts, dates, qualification, age and fee must come from that notice. News reports, coaching sites and "expected" figures are not enough: report those to the owner and make no upload from them.
- `vacancies/posted.json` lists every vacancy by `key`. `posted`: has a video id. `skip`: on the website before posters began, no poster. `queued`: confirmed, but the poster is not made yet or an approved upload is left; make its poster on the next day, the nearest last date first, and show it to the owner (a note says so if the owner has already approved it and only the upload failed). `waiting_owner`: poster made, upload only when the owner says yes. Never post a key twice. A later stage of the same vacancy (admit card, changed last date) is a new key.
- Look: the owner asked on 1 January 2027 for rich, attractive posters (3D art, big gold headline), not flat tables. Use `engine/poster.html` only.
- Make `vacancies/NN.json` (next number) in the shape of `01.json`: `head` (short, gold), `sub` (e.g. "नई भर्ती 2027, फॉर्म शुरू"), `hero`, `posts`, `posts_label`, exactly 6 `cards` [icon cal/org/web/cap/age/fee, label, short value]: Form Starts, Last Date, Form Correction, Age Limit, Qualification, Exam Date ("Not announced yet" or "See official notice" when the notice is silent), `note` (one line, e.g. form opening date or pay and fee), `tag` ("Indore | Nursing Vacancy Update"), `cta` ("Join Nursing Coaching"), `sources`. Words like "आने वाली है" only for an approved "coming soon" poster. Leave out what the notice does not say; put the official website in the YouTube description.
- The owner's choices of 1 January 2027: one separate poster and Short for each vacancy, never two in one. All poster text, title and description in English. Shape: `03-en.json`.
- `hero`: "br" (Bihar map) or "x" (medical cross, for everything else). A new state map: in a venv `pip install bpy svgpathtools shapely`, then `python engine/3d/scene.py <state id in locs.json> <absolute path>/engine/heroes/<id>.png 1500 1280 90 "STATE NAME"` (about 1 minute). If that fails, use "x".
- `python3 engine/poster.py vacancies/NN.json` makes a 1:1 square, a 4:5 poster and a 9:16 still. Look at all of them: nothing cut off or overlapping ("CHECK" means shorten a text), and every number equals the notice. `python3 engine/vacancy.py vacancies/NN.json` makes the 20-second MP4.
- Send the owner the square poster and the video with SendUserFile every time, set the key to `waiting_owner`, ask, and stop. Do the steps below only after a yes for that poster.
- `./host.sh out/DNA_Vacancy_NN.mp4` gives the public link. Before uploading, check the channel's recent uploads (playlist UUCFZE_GUQIemD95lPn78PnA) for the same vacancy.
- Zapier YouTube "Upload Video": category 27, public, made_for_kids false, default_language en. Title `<Name> Recruitment: <posts> Posts, Last Date <date> #shorts` (max 100 characters). Description: details, official link, "Read the official notice before filling the form.", academy name, address, 7000921956, 4 or 5 hashtags.
- Instagram, after the same yes: Zapier "Instagram for Business" "Publish Video", account dnaindore, the same video, an English caption with the same details ("Follow" instead of "Subscribe", official website in plain text).
- Right after each upload, save the video id in `posted.json` and push to main (pull first; do not touch `state.json`). No limit on posters a day (owner, 2 January 2027): make one for every confirmed vacancy, the nearest last date first. YouTube uploads through Zapier are limited (see RUNBOOK.md, Limits): after the owner's yes post all on Instagram, and on YouTube as many as it takes that day, the rest on the next day.

Map outlines: @svg-maps/india, CC BY 4.0.

Instagram "Video is still processing": nothing is posted yet. Wait 4 minutes, check the account's latest media, then send the same call with the same words once more; it worked every time on 2 January 2027.

## Pending uploads: never forget one (owner's order, 2 January 2027)
- First thing in every daily run, before any search: read `vacancies/posted.json` and find every entry whose note says the owner approved it and that is missing `video` (YouTube) or `instagram`. Look at the channel and the Instagram account first; what is already there is only recorded.
- Upload each missing one without asking again, the nearest last date first. If the video file is gone, build it again with `engine/vacancy.py` from the same json file; do not change the json.
- YouTube: at most 2 vacancy videos a day, because Zapier takes 5 uploads in 24 hours and the evening videos need the rest. More than 2 only when a last date is 2 days away or nearer.
- An entry stays pending until both ids are saved. Only then set `posted`. If its last date has passed, do not upload it: set `skip`, write why, and tell the owner.
- Every closing message lists all pending videos by name, with the place that is missing, also when nothing else is new.

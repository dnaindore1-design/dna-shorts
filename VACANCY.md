# Vacancy poster Shorts

Owner's request, 1 January 2027: every new nursing vacancy goes on the website and, as a poster Short with its details, on YouTube (Public), without being asked each time.

- Post only a vacancy whose notice is open on the official website. Posts, dates, qualification, age and fee must come from that notice. News reports, coaching sites and "expected" figures are not enough: report those to the owner and do not upload them, unless the owner has approved that exact poster.
- `vacancies/posted.json` lists every vacancy by `key`. `posted`: has a video id. `skip`: on the website before posters began, no poster. `waiting_owner`: poster made, upload only when the owner says yes. Never post a key twice. A later stage of the same vacancy (admit card, changed last date) is a new key.
- Make `vacancies/NN.json` (next number) in the shape of `01.json`: `status` ("नई भर्ती", "फॉर्म शुरू", "एडमिट कार्ड जारी"), `title`, `posts`, `posts_label`, 4 to 6 `rows` (फॉर्म शुरू, आखिरी तारीख, योग्यता, आयु, फीस, वेबसाइट), `note`, `checked`, `sources`. `soon` true only for an approved "coming soon" poster. Leave out what the notice does not say.
- `python3 engine/vacancy.py vacancies/NN.json` makes the PNG and a 20-second MP4 with music. Look at the PNG and compare every number with the notice again.
- `./host.sh out/DNA_Vacancy_NN.mp4` gives the public link. Before uploading, check the channel's recent uploads (playlist UUCFZE_GUQIemD95lPn78PnA) for the same vacancy.
- Zapier YouTube "Upload Video": category 27, public, made_for_kids false, default_language hi. Title `<Name>: <posts> पद, आखिरी तारीख <date> #shorts` (max 100 characters). Description: details, official link, "फॉर्म भरने से पहले आधिकारिक नोटिस पढ़ें", academy name, address, 7000921956, 4 or 5 hashtags.
- Right after each upload, save the video id in `posted.json` and push to main (pull first; do not touch `state.json`). At most 2 posters a day, the nearest last date first.

# Daily nursing Shorts: Drishti Nursing Academy, Indore

Since 2 January 2027 (owner's order) every day at 6 PM India time, all Public. **YouTube gets all three; Instagram (@dnaindore), and the Facebook Page when it is connected, get two: the quiz and the reel.** The classic question and its answer go only on YouTube.
- **classic**: one colourful question Short; its answer and rationale go up the next day (sections 2 and 3).
- **quiz**: one 43-second navy/cyan "Clinical Challenge" with question, countdown, answer and rationale in one video (section 3b).
- **reel**: one 3D clinical scenario Reel. It has its own guide, `reel/README.md`, and its own scheduled task.

Each day: (1) if `current_answer_uploaded` is false, upload that classic answer first (section 2); (2) one new classic question; (3) one new quiz. The two styles no longer take turns; `next_style` in `state.json` is not used any more. Three different topics on one day. Go by `state.json`, not by the date, so a missed day does not break the order. `history` notes for every video its `youtube` and `instagram` ids.

## 1. Check first
- `state.json` holds what has been done. If `last_run_date` is today (Asia/Kolkata), check `current_answer_uploaded` and `history` and do only what is missing. Never upload the same video twice: before each upload, list the channel's recent uploads (playlist `UUCFZE_GUQIemD95lPn78PnA`) and look for the same title.
- Run `./setup.sh` (voice engine, about 250 MB).

## 2. Answer to the current question
    python3 engine/make.py questions/NN.json a 6 20 -1   # check frames: out/Answer_Rationale_c.png
    python3 engine/make.py questions/NN.json a           # out/DNA_MCQ_NN_Answer_Rationale.mp4

## 3. New question: questions/NN.json (next number)
Copy the shape of `questions/01.json`:
- `topic` (max about 20 characters), `q` (max about 185 characters, 6 lines; put `*` round 2 or 3 key words), `stem` (the last sentence of q), `o` (4 options, max about 28 characters each), `c` (index of the correct one, 0 to 3; vary it from day to day)
- `why`: exactly 4 [heading, one short sentence]; `not`: 4 entries, null at the correct one; `rem`: one take-home sentence (max about 150 characters)
- `hook`: a question of 4 to 6 words. `vital` [label, value, unit] and `bag` (max 6 characters) only when the stem has a vital sign and an IV drug or fluid; otherwise leave both out.
- English only, NORCET / staff nurse level, clinical scenarios preferred. Rotate: Medical-Surgical, Pediatric, Obstetric, Psychiatric, Community Health, Fundamentals, Pharmacology, Critical Care, Nutrition, Anatomy and Physiology, Microbiology, Nursing Management.
- Do not repeat a concept in `history`. Write an original question; do not copy one from a book or site.
- **Verify**: confirm the correct answer and every number, dose and claim against at least two trustworthy sources (WHO, CDC, NIH/StatPearls, MoHFW, national guidelines, standard texts). Exactly one option may be defensible. Put the links in `sources`. If anything is doubtful, choose another question. If none can be verified, upload only the answer and say so.

Render with mode `q` (check frames at 1.5, 25, -1).

## 3b. New quiz Short: quiz/NN.json (own numbering)
If `ready_quiz` in `state.json` names a file, use that one (the owner approved it) and then set `ready_quiz` to null. Otherwise write the next number.

    python3 engine/quiz.py quiz/NN.json 2 8 16.5 20 28.5 39.5 42   # check frames: out/quiz_c.png
    python3 engine/quiz.py quiz/NN.json                             # out/DNA_Quiz_NN.mp4 (43 s)

Copy the shape of `quiz/01.json`. Same rules on topics, history, originality and verification as section 3.
- Marks: `*cyan*` `!red!` (the abnormal finding) `^gold^` (FIRST, priority) `_green_` (rationale). Do not use these characters otherwise.
- `q` about 140 characters, ending with the question; `stem` = that last sentence; `o` 4 options, up to about 28 characters; `c` index of the correct one, varied.
- `monitor` only when the stem has a vital sign or lab value: `label`, `value`, `unit`, `fill` (0 to 1, position on the gauge), `wave` ("pleth" for SpO₂, otherwise "ecg"). Leave it out if there is none.
- `art`: "bed" only when the answer is raising the head of the bed; otherwise leave it out and give `key` (one key point, about 70 characters).
- `why`, `priority` about 110 characters each; `remember` in capitals, about 25 characters.
- `say` (optional: `q`, `o`, `why`, `priority`, `remember`): a shorter spoken version when the script says the text is too long, or to spell out units. The meaning must stay the same. `phonemes` (optional): word to IPA, for a word spoken wrongly.
- The script stops and names the part to shorten if a text does not fit.
- To check the voice, cut the finished video into parts under 15 seconds (`ffmpeg -ss .. -t .. -ac 1 -ar 16000`) and run `engine/listen.py` on them.

## 4. Check before upload
- Look at the frames: nothing cut off or overlapping, logo, address and phone visible. Each video under 60 seconds (shorten the text if not).
- `cd out && python3 ../engine/listen.py i_*.wav` transcribes every spoken line. A medical word that comes out wrong: add its phonemes to `OWN` in `engine/voice.py`, delete `out/i_*.wav`, render again. Small slips by the transcriber on Indian vowels are normal.

## 5. Upload
- `./host.sh` with the day's files in ONE call (for example `./host.sh out/DNA_MCQ_NN_Answer_Rationale.mp4 out/DNA_Quiz_MM.mp4`) prints public links; a second call replaces the first files.
- Zapier YouTube "Upload Video": answer first, then the question. category 27, privacy public, made_for_kids false, default_language en.
- Title, description and tags: section 6.
- Add each new Short to `history` with its `style` (`classic` or `quiz`); a quiz entry has `quiz_video` and does not change `current_question` or `current_answer_uploaded`.
- After each upload, save `state.json` and push to main at once, so a rerun cannot upload it again.
- Then check that YouTube shows processing succeeded.

## 6. Title, description and tags (owner's request, 1 January 2027: written to be found and watched by more people)
Everything in English, and true to the video. No invented figures ("99% get this wrong"), no "asked in NORCET" unless a source shows it, no exam name that does not fit the question.

**Title** (max 100 characters, the hook within the first 40 because phones cut the rest): hook + topic in the words students search + exam + `#shorts`. Change the pattern from day to day and do not reuse a title:
- `SpO₂ 86%! What Will You Do FIRST? 🚨 | NORCET 12 Nursing MCQ #shorts`
- `Can You Save This Patient? 🤔 Magnesium Toxicity MCQ | Staff Nurse #shorts`
- `Most Students Get Confused Here 😳 <topic> | Nursing Officer MCQ #shorts` (only for a truly confusing pair)
- `10 Seconds! Which Drug Is the Antidote? ⏱️ | NORCET MCQ #shorts` (quiz style, which has a countdown)
- Answer video: `Answer: Why STOP the Infusion First? ✅ <topic> Rationale | NORCET #shorts`

One emoji, at most two. Capitals for one or two words only. Never give the answer away in a question or quiz title. Exam names: NORCET 12 until that exam is over (then the next one), Staff Nurse, Nursing Officer, CHO, RRB, ESIC, DSSSB, MP NHM; use the one or two that fit.

**Description**, in this order:
1. First line: the question in one sentence with the main search words (topic, "nursing MCQ", exam).
2. What to do: question "Comment A, B, C or D 👇 Answer with rationale tomorrow."; quiz "Did you get it right? Comment your answer 👇"; answer: the correct option and one line of rationale.
3. `Useful for NORCET, AIIMS Nursing Officer, RRB, ESIC, DSSSB, Staff Nurse, CHO and MP NHM exam preparation.`
4. `Subscribe for a new nursing MCQ every day 🔔` An answer video also links its question video: `Question: https://www.youtube.com/shorts/<id>`.
5. Academy name, address, `Contact: 7000921956`, https://drishtinursingacademyindore.com
6. 5 or 6 hashtags. YouTube shows up to three beside the title. Always #NORCET #NursingMCQ #NursingOfficer, then #StaffNurse, the subject and the topic (e.g. #ObstetricNursing #MagnesiumSulfate). No unrelated tags such as #trending or #viral; YouTube's rules forbid misleading ones.

**Tags** (the `tags` field of the upload action, 10 to 15, under 450 characters in all): nursing mcq, norcet 12, norcet mcq, nursing officer exam, staff nurse mcq, aiims nursing officer, cho exam, rrb nursing superintendent, mp nhm staff nurse, nursing quiz, <subject>, <topic>, <topic> nursing mcq, drishti nursing academy.

**The video itself** counts most: YouTube goes by how many people stay instead of swiping, and how much they watch. So `hook` and the first words of `q` must put the patient in danger at once, and the shorter version of a text is the better one. Keep classic question Shorts near 30 to 40 seconds where the text allows.

**Learning**: save each title in `history` as `title`. Every Monday read the view and like counts of the Shorts in `history` (videos.list, part statistics), note in `seo_notes` of `state.json` which title pattern, subject and style did best (at least 3 videos each before drawing a conclusion), use more of it, and tell the owner in one line.

## Limits
Upload only these videos. A Zapier "throttled" answer means the limit of Zapier's free and trial plans, 5 YouTube uploads in 24 hours according to Zapier staff (all tasks together, vacancy posters too; Instagram does not count): look at the channel, wait, try once more, then save the rest under `pending_upload` and report it. Never delete or edit other videos, comments or settings on the channel. If an upload fails, look for the video on the channel before trying once more. On a Zapier task-limit error, stop and report it. Nothing private goes in this public repository.

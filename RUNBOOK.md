# Daily nursing Shorts: Drishti Nursing Academy, Indore

Each day: upload the answer to the current question, then upload one new question. Both Public.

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

## 4. Check before upload
- Look at the frames: nothing cut off or overlapping, logo, address and phone visible. Each video under 60 seconds (shorten the text if not).
- `cd out && python3 ../engine/listen.py i_*.wav` transcribes every spoken line. A medical word that comes out wrong: add its phonemes to `OWN` in `engine/voice.py`, delete `out/i_*.wav`, render again. Small slips by the transcriber on Indian vowels are normal.

## 5. Upload
- `./host.sh out/DNA_MCQ_NN_Answer_Rationale.mp4 out/DNA_MCQ_MM_Question.mp4` prints public links.
- Zapier YouTube "Upload Video": answer first, then the question. category 27, privacy public, made_for_kids false, default_language en.
- Titles: `Answer: <subject>, with Rationale #shorts` and `<Subject>: <short question> #shorts` (max 100 characters).
- Description: one line on the video (answer: the correct option; question: "Comment your answer: A, B, C or D. Answer and rationale tomorrow."), then
  Drishti Nursing Academy, Indore / 101, 102 First Floor, G, Sachanand Complex, Vijay Nagar Square, Indore / Contact: 7000921956, then 4 or 5 hashtags.
- After each upload, save `state.json` and push to main at once, so a rerun cannot upload it again.
- Then check that YouTube shows processing succeeded.

## Limits
Upload only these videos. Never delete or edit other videos, comments or settings on the channel. If an upload fails, look for the video on the channel before trying once more. On a Zapier task-limit error, stop and report it. Nothing private goes in this public repository.

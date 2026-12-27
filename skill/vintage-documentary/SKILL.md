---
name: vintage-documentary
description: Turn a voiceover into a finished vintage/sepia history documentary video. It mixes four looks - a desk of old photographs with a push-in, sepia postcard frames on parchment with typewriter labels, dark grunge chapter titles with gold letters, and big years that arrive digit by digit with light leaks - plus film grain, a piano-and-strings score that builds to drums, and SFX. Use when someone wants a documentary, history, war, biography or "old photographs" style video made from their narration, or uploads/mentions a voiceover for this style.
---
# Vintage Documentary

Input: **one voiceover audio file** (mp3/wav/m4a, 15 s to ~5 min).
Output: a 1920×1080, 30 fps MP4 with the voiceover, generated music and SFX, plus `credits.json` for the video description.

The whole video is driven by one file, `shots.json`. Before planning, read `references/style-guide.md` (what the four looks are and when to use each). Before writing shots, read `references/shot-schema.md`. `references/example/shots.json` is a complete, approved 32-second film: copy its rhythm.

Scripts live in `scripts/` next to this file (call it `$SKILL`). Work in a project folder `$P` (e.g. `~/Documents/Documentary/<title>`), and keep everything there.

## 0. Ask for the voiceover first
If the user has not given a voiceover yet, **ask for it before anything else**, in one short message:
> Send me your voiceover (mp3 or wav). Optional: the video title for the end card, and any photos you want used.

Do not plan, search or render until the voiceover arrives. When it arrives, copy it to `$P/voiceover.mp3` (convert with ffmpeg if it isn't mp3), then work through the steps below without stopping for approval. If the user wants to review a part first (e.g. "first 15 s"), set `duration` to that point and deliver that part.

## 1. Setup (once per machine)
```bash
bash $SKILL/scripts/setup.sh
```
It installs numpy, scipy, pillow, faster-whisper, and imageio-ffmpeg if there's no system ffmpeg. All scripts find ffmpeg on their own.

## 2. Timestamp the voiceover
```bash
python3 $SKILL/scripts/transcribe.py $P/voiceover.mp3 $P/words.json
```
Read the transcript and the `word@time` line, and note the audio length. Fix misspelled names by meaning; the timings stay valid.

## 3. Plan the beats
Split the narration into beats: one sentence or clause per beat, 2–5 s each. Give each beat a shot type using the table in the style guide:
- opening hook → `desk`
- a place or atmosphere → `living`
- people, quotes or small facts → `postcard`
- a big claim or new chapter → `title` or `plates`
- a date or turning point → `year`
- the last 1.5 s → `endcard`

Alternate the looks. Never put two `postcard` shots or two `living` shots back to back without a different transition. Check any fact you'll print on screen (years, places, names); search the web if you aren't sure. Keep on-screen text short: 2–6 words per line.

## 4. Source images
```bash
cd $P
python3 $SKILL/scripts/images.py search "Tokyo 1945 aerial" "Hirohito portrait" "Japanese family radio 1945"
```
- Use period black-and-white photos of the actual subject.
- Prefer **Public domain / CC0**, then CC BY / BY-SA (these need credit).
- Need at least 1000 px wide, 1600+ for `living` and `year`.
- Expect roughly 10–14 images per 30 s.

Write `$P/want.json` as `{"key": "Exact File Title.jpg"}` with short snake_case keys, then:
```bash
python3 $SKILL/scripts/images.py fetch $P $P/want.json
python3 $SKILL/scripts/images.py sheet $P      # look at $P/sources_sheet.jpg
```
Look at the sheet and replace anything that is wrong: wrong person, a map instead of a photo, colour or modern images, watermarks. Leave out graphic images of the dead or wounded. If the user supplied photos, save them as `$P/img/<key>.jpg` and skip the search. If Wikimedia can't be reached, ask the user for images.

## 5. Write `$P/shots.json`
Follow `references/shot-schema.md` exactly. The rules that matter most:
- Every `start` and every `at` comes from `words.json`, at the start of the word it illustrates.
- Cuts and impacts land on strong words. Text appears on the word it shows.
- Set `duration` to the last word's end plus about 1.9 s. The last shot is an `endcard` starting about 1.5 s before `duration`, with `"in": "tvoff"`.
- Set `music.epic_from` to the time the story turns dramatic (usually around the last third). Silence the music for about 0.5 s before a big `title` hit with `music.silence`.
- Avoid Unicode arrows (`→`) in `postcard` text rendered with `Quicksand.ttf` (use plain ASCII `to` instead to avoid missing-glyph boxes).

## 6. Preview, fix, preview
```bash
python3 $SKILL/scripts/render.py $P/shots.json preview 1.0,3.2,5.5,...
```
This writes `$P/preview.jpg`, 4 frames per row. Pick 2 times per shot: just after its text lands, and near its end. Look at the sheet and fix text that overlaps a photo or runs off-screen, faces cut off, labels that are wrong, and empty or too-dark frames. Repeat until it's clean; each preview takes seconds.

## 7. Render and mix
```bash
python3 $SKILL/scripts/render.py $P/shots.json video $P/video_noaudio.mp4
python3 $SKILL/scripts/sound.py  $P/shots.json $P/video_noaudio.mp4 "$P/<Title>.mp4"
```
The render takes about 1 minute per 10 s of video, using every CPU core. Run it in the background for long videos. For a quick check of one section, set `START=20 END=26` in the environment to render only that slice.

## 8. QC
- Make a contact sheet at 2 fps (`ffmpeg -i final.mp4 -vf "fps=2,scale=480:-2,tile=6x6" qc_%02d.jpg`) and look at every frame.
- Check the levels. Gaps between sentences should read about −26 to −32 dB mean (`volumedetect`), and speech about −17 dB. If the music is too loud or quiet, set `"music_db": -3` (or `+2`) and re-run only `sound.py`.
- Confirm the duration covers the whole voiceover.

## 9. Deliver
Send the MP4 with a short table of what each part shows. Also list the image credits from `credits.json`, and say which on-screen wording is yours (such as the end-card subtitle). Then ask what to change. Every change is an edit to `shots.json` followed by a re-run of steps 7–8.

When uploading to Google Drive, save the final `.mp4` directly into **`For muse` → `Business diary `** (folder ID: `1p7P2a7Jqr-K6LeLGweMtRkaPs0nVH_Ea`, parent `For muse`: `18GpmtgpWL4j-r3YtTUE_AAnb3t5GFDwx`). Place `qc_sheet.jpg` and `credits.json` inside a per-video subfolder under `Business diary `.
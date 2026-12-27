# Documentary Studio — Project Rules

Always follow these rules when working in this repository across any account or chat:

## 1. Video Delivery Preferences (Google Drive)
- Upload finished `.mp4` files **directly inside** **`For muse` → `Business diary `** (note the trailing space in `"Business diary "`):
  - `For muse` folder ID: `18GpmtgpWL4j-r3YtTUE_AAnb3t5GFDwx`
  - `Business diary ` folder ID: `1p7P2a7Jqr-K6LeLGweMtRkaPs0nVH_Ea`
- Put companion files (`qc_sheet.jpg`, `credits.json`, etc.) inside a **per-video subfolder** under `Business diary `.
- Attach the uploaded Drive video file (`drive/file`) and companion subfolder (`drive/folder`) to project resources when inside a project, and provide **both the view link and direct download link**.

## 2. Production Defaults
- **Target length:** **~15 minutes** per documentary (`~2,350–2,600` words at `edge-tts` `en-US-GuyNeural --rate=+2%`, which runs ~158 wpm). Always verify `voiceover.mp3` duration with `ffprobe`/`ffmpeg` before building `shots.json`.
- **Resolution & Render Engine:** **4K Ultra HD (`3840×2160`, `30 fps`, H.264 `CRF=22`, `PRESET=medium`, `OUT_4K=1`)** rendered on **50 parallel GitHub Actions Ubuntu runners** using `templates/render-4k.yml`.
- **Skill:** Use `skill/vintage-documentary/` (install to `~/.gemini/skills/vintage-documentary/` if not already installed).

## 3. Quality Checklist
- Zero hero image repeats; use unique archival images (`iiurlwidth=1920` from Wikimedia Commons).
- Strictly landscape/square images (`w >= h`) for `living` and `year` shots.
- Plain ASCII only inside `Quicksand` postcard text (no Unicode arrows or em-dashes).
- Keep postcard lines short (~22 chars max in `hero_center` / `wide_portrait`) to prevent right-edge clipping.
- Always visually inspect image contact sheets, preview sheets, and final `qc_sheet.jpg` before uploading.

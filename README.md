# Documentary Studio

All-in-one portable project for producing **~15-minute Vintage/Sepia 4K Ultra HD (`3840×2160`, 30 fps) history & business-rivalry documentaries** rendered on **50 parallel GitHub Actions Ubuntu runners** and delivered to Google Drive (**`For muse` → `Business diary `**).

## Use From Any Account or Chat (Antigravity Projects)

1. Open Antigravity on **any account** and create or open a Project.
2. Attach this GitHub repository as a project resource:
   - `opg96826-cpu/documentary-studio`
3. Start a new chat inside that Project and say:
   > *"Use `skill/vintage-documentary/` and follow `GEMINI.md` to create a new ~15-minute 4K documentary on: **[Topic]**."*
4. Because `GEMINI.md`, `CATALOG.md`, `skill/vintage-documentary/`, `templates/render-4k.yml`, and all 10 completed film sources live right here, every new chat or account immediately inherits your exact visual style, rules, scripts, fonts, and Drive delivery folder.

## Repository Layout

```text
documentary-studio/
├── README.md                  # Multi-account / multi-chat setup guide
├── CATALOG.md                 # Master index of all 10 films + Drive & GitHub links
├── GEMINI.md                  # Always-on project rules (Drive folder, 15-min, 4K, QA)
├── skill/
│   └── vintage-documentary/   # Portable skill (SKILL.md, scripts/, assets/, references/)
├── templates/
│   └── render-4k.yml          # Proven 50-runner 4K Ultra HD GitHub Actions workflow
└── films/
    ├── 01_the_current_war/
    ├── 02_whos_paying_for_ai/
    ├── 03_asml_machine/
    ├── 04_os_war/
    ├── 05_chip_war/
    ├── 06_console_war/
    ├── 07_car_war/            # Full 17:36 4K source
    ├── 08_cola_war/           # Full 14:25 4K source
    ├── 09_sneaker_war/        # Full 14:55 4K source
    └── 10_space_war/          # Full 14:20 4K source
```

## Quick Install of the Skill in a New Environment

```bash
mkdir -p ~/.gemini/skills/vintage-documentary
cp -r skill/vintage-documentary/* ~/.gemini/skills/vintage-documentary/
```

## Standard ~15-Min 4K Production Pipeline

1. **Script:** Write **~2,350–2,600 words** in `narration.txt` (`~158 wpm` with `edge-tts`).
2. **Voiceover:**
   ```bash
   python3 -m edge_tts --voice en-US-GuyNeural --rate=+2% --file narration.txt --write-media voiceover.mp3
   ```
3. **Timestamps:**
   ```bash
   python3 scripts/transcribe.py voiceover.mp3 words.json
   ```
4. **Archival Images:** Download unique, high-res (`iiurlwidth=1920`) Wikimedia Commons images via batched `titles=` queries into `img/` and visually inspect the contact sheet.
5. **Shot List:** Build `shots.json` (landscape-only `living`/`year` shots, ASCII-only postcard copy, zero hero repeats, zero consecutive same shot types) and inspect preview frames.
6. **4K Render (50 Runners):** Copy `templates/render-4k.yml` to `.github/workflows/render.yml` inside a dedicated `*-render` repo and push to `main`.
7. **Deliver to Drive:** Save final `.mp4` directly in **`For muse` → `Business diary `** (`1p7P2a7Jqr-K6LeLGweMtRkaPs0nVH_Ea`), companions (`qc_sheet.jpg`, `credits.json`) in a per-video subfolder under `Business diary `.

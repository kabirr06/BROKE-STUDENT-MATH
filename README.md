# Broke Student Math

The pipeline behind the YouTube channel [@brokestudentmath](https://www.youtube.com/@brokestudentmath): short, animated videos that show the math behind everyday money.

Every video is drawn in code (no stock footage), every number is computed from a sourced input, and the music and sound effects are generated, so nothing here is licensed from anyone else.

## How a Short gets made

1. **Facts:** `tools/facts.py` holds every sourced input (tax brackets, loan rates, prices) with its source link, and computes every number that appears on screen. Run it after changing an input. It writes `specs/facts.json`.
2. **Script:** `tools/make_specs.py` writes one spec per Short in `specs/`: the series tag, color theme, on-screen lines with their timing, the animation timeline and the source line shown at the bottom.
3. **Voice (optional):** put the narration lines in `voice/<name>.json` and push. The GitHub Action in `.github/workflows/tts.yml` voices it for free with Kokoro (Apache-2.0). Each video gets its own voice matched to its tone, and a voice isn't reused within 12 videos (`voice/voices.json`).
4. **Preview:** `python3 tools/render.py specs/<name>.json --preview 0 5 10 15` makes a contact sheet of those moments in `out/`. Check it for overlaps and for anything in YouTube's button areas.
5. **Render:** `python3 tools/render.py specs/<name>.json` writes `out/<name>.mp4` (1080×1920, 30 fps). Narration in `audio/<name>.wav` is mixed in automatically, with the music ducking under it.
6. **Review:** nothing is posted until a person has watched it and approved it.
7. **Post:** finished MP4s are copied to the public media repo, then uploaded to YouTube as scheduled private videos through Windsor.

Requirements: Python 3 with numpy, Pillow and Playwright; Google Chrome; ffmpeg.

## Series

| Tag | What it is |
|---|---|
| Real Cost | A small, repeated cost turned into its yearly and 10-year total |
| Where It Goes | A paycheck, loan or bill broken down into where the money ends up |
| Myth vs Math | A popular money claim checked with the actual numbers |
| Do My Math | A viewer's own numbers from the comments, worked out |

## Rules every video follows

- **Every number comes from `tools/facts.py`.** Nothing is typed in from memory, and every source is listed in the video's description.
- **Education, not advice.** No narrator pretends to be an expert, and nothing tells viewers what they should do. Each video shows "not financial advice" on screen.
- **Real variety.** Each video gets a new calculation, a new angle and its own visual style. We never re-skin the same template.
- **Original audio only.** No licensed music.
- **A person approves every batch before it goes public.**

## Folders

```
engine/page.html     the animation engine: one scene per visual style
tools/facts.py       sourced inputs and on-screen math
tools/make_specs.py  writes the per-video specs
tools/render.py      renders previews and final MP4s, plus original music
tools/tts.py         free narration with Kokoro (run by the GitHub Action)
specs/               one JSON per Short, plus facts.json
voice/               narration scripts and the voice catalog
```

# Presenter Edit

A video-editing skill by **Stephano German** (Steph AI), built with his
AI agent Muse.

Send a reference video or link. The agent watches it in full, breaks
down the editing style beat by beat — hook, pacing, kinetic
typography, layering, transitions, colour, sound, ending — and saves
it as a named, reusable style in
[`references/style-library.md`](references/style-library.md). Later,
send a raw video, get the transcript first, then apply any saved style
to your own footage.

## How it works

1. **Reference in** — a video file or a link (Instagram, YouTube, …).
2. **Study** — watch it properly, never judge from a thumbnail.
3. **Save the style** — a named entry with structure, timing rules,
   visual rules, sound rules, a reusable recipe, and what to avoid.
4. **Transcript first** — when raw footage arrives, transcribe it with
   timestamps and confirm the words before any edit starts.
5. **Apply** — rebuild the style around the new footage: cut-out
   subject, giant keyword type layered behind/in front, tilted cards,
   stretchy elastic text, varied seamless transitions, no transition
   whooshes.

Technique is learned; a reference creator's footage, music, script and
branding are never reused.

## Styles in the library

- Eclipse Kinetic Type
- Red Studio Founder Intro
- Yellow Reintroduction
- Red Proof Collage
- Cream Studio Offer
- Blue Studio Editor Pitch
- Lime Kinetic Pitch
- Grey Studio Diagram Pitch
- Blue Orbit Collage
- Cobalt Ivory Intro
- Red Laser Founder Intro
- White Serif Keyword Pitch
- Gradient Cursor Portfolio
- Viral Caption Stack
- Clap Chant Gel Wash
- Palette Choice Tour
- REC Viewfinder Tool Demo
- Green Numbered Listicle

Every new reference Stephano sends is studied and added to this same
repository, so this repo is the complete, growing collection.

## Files

- [`SKILL.md`](SKILL.md) — the skill instructions
- [`references/style-library.md`](references/style-library.md) — every
  learned style, with the entry template for new ones
- [`scripts/analyze_reference.py`](scripts/analyze_reference.py) —
  probe a reference file, extract frames and a contact sheet, detect
  scene changes
- [`assets/sfx/`](assets/sfx/README.md) — Stephano's 56-sound Presenter
  Edit SFX pack (pops, clicks, typing, notifications, data, money,
  impacts, risers, stings; no whooshes), curated from Wyzowl SFX Kit
  under CC0, with [`scripts/build_sfx_pack.py`](scripts/build_sfx_pack.py)
  to build the WAV files into place
- [`references/scarlet-learnings.md`](references/scarlet-learnings.md) —
  dialogue, hook, punch-in, music-ducking, transition and caption
  techniques adapted from the MIT Scarlet AI video editor
- [`skill.yaml`](skill.yaml) — skill metadata

## License

MIT — see [LICENSE](LICENSE). The SFX pack sounds are CC0 1.0 — see
[`assets/sfx/LICENSE-CC0.txt`](assets/sfx/LICENSE-CC0.txt); credit
welcome: "SFX Kit by Wyzowl".

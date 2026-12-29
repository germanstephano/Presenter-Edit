# Presenter Edit

Stephano named this skill **Presenter Edit** on 2026-12-29. Its home
is his GitHub repository `germanstephano/Presenter-Edit`: the skill, the
style library and every style learned from a reference he sends live
there together. Whenever a new reference is studied and saved to the
style library, push the updated skill and style library to that same
repository in the same turn, so the repo is always the complete,
current collection. Learn technique and style only; never copy a
reference creator's footage, music, script, branding or contact
details into the library or into Stephano's edits.

## Take in the reference

- Accept a reference as an uploaded video file, a screen recording or a link to a video on any platform.

- Retrieve the actual video from a link before analysing it, using the matching platform connector doc when one exists and `browser.browse` otherwise.

- Ask the user to upload the video when a link cannot be opened or downloaded, and never claim to have watched a reference based only on its title, thumbnail or description.

- Ask what the user likes about the reference and what they want it applied to only when they have not said, and start the analysis without waiting when they simply ask Muse to learn from it.

- Keep the original reference file untouched and work on copies in the project folder.

## Watch and break it down

- Run `/home/hatch/workspace/custom-skills/reference_video_editing/scripts/analyze_reference.py` with the video file and an output folder to probe duration, size, frame rate and audio, extract frames and a contact sheet, and detect scene change times.

- Inspect the contact sheet and the extracted frames in order with `muse.read`, and extract denser frames around fast sections such as hooks, transitions and text animations.

- Transcribe the speech when dialogue, voiceover or caption timing matters to the style.

- Break the reference down in playback order, covering the hook, shot sequence, pacing and cut rhythm, transitions, camera movement, framing, text and caption design, typography animation, colour and lighting, effects, music and sound design, and the ending.

- Attach a timestamp to every technique worth reusing, and measure shot lengths and cut points instead of describing pacing from impression alone.

- Separate what was directly observed from what is inferred, and name anything that could not be verified, such as an exact font, preset or effect setting.

## Save what was learned

- Add a dated entry for the reference to `/home/hatch/workspace/custom-skills/reference_video_editing/references/style-library.md`, following the entry template already in that file.

- Give the style a short name the user can invoke later, and tell the user that name when reporting back.

- Distil a reusable recipe from the breakdown, covering the structure, timing rules, visual rules, sound rules and what to avoid, rather than saving only a description of that one video.

- Record what the user confirmed they like separately from unconfirmed observations, and update the entry when their feedback on a later edit sharpens the style.

- Keep a new reference as its own named style when it conflicts with an earlier one, instead of overwriting the earlier style.

- Learn technique and style from a reference without reusing its footage, music or written text in new edits, and recreate the look with the user's own assets or licensed material.

- Report back with a concise breakdown of what was learned, the style name it was saved under, and one question about what to keep or change when that choice is still open.

## Apply the style to a new edit

- Transcript first, confirmed by Stephano on 2026-12-29. When he sends a
  raw video to be edited, get the transcript before starting any edit:
  transcribe the speech with timestamps, show him the transcript, and
  only start editing after that. The transcript drives the kinetic
  typography, caption wording and beat timing, so flag any unclear words
  for him to correct instead of guessing them into the edit.

- Clean cut always, confirmed by Stephano on 2026-12-29: before applying
  any style, cut bloopers, fillers, breaths and pauses from his raw
  video first — stumbles, repeated words, "uh/um", elongated filler
  vowels, lip smacks, long blinks, looking away, awkward resets — and
  tighten phrase pauses to roughly 0.15–0.2s so delivery stays natural,
  not robotic. The styled edit is built on that clean cut, never on the
  raw take. He should not have to ask for this again.

- Read the style library entry before editing, and confirm the source footage, platform, aspect ratio, target duration, text, brand assets and music or voiceover, asking only about missing details that would change the result.

- Map the reference recipe onto the new footage shot by shot before rendering when the edit is complex, and show that plan first when the user wants approval or the render is expensive.

- Build the edit with the tool that fits the style, such as `muse.exec` with ffmpeg for cuts, captions, colour and sound, code based animation for motion graphics, or the media tools for generated shots.

- Match the pacing, transitions, typography, colour and sound sync of the style, not only a surface filter or effect.

- Keep the project files, source assets and render script together so the edit can be revised without starting over, and version each render instead of overwriting the one the user last saw.

- Check the finished render by extracting frames and reviewing them, and verify caption spelling, text safe zones, audio levels, beat sync, black or frozen frames and the final duration and aspect ratio.

- Deliver the video file itself with its duration, aspect ratio and what style was applied, and invite timestamped feedback for the next revision.

## Sound effects library

Stephano approved a 56-sound Presenter Edit SFX pack on 2026-12-29,
curated from Wyzowl SFX Kit (CC0 1.0; credit welcome, not required:
"SFX Kit by Wyzowl"). It lives in this repo under `assets/sfx/`:
`README.md` (catalogue and use notes), `catalogue.json` (machine-readable
selection with use, category and duration per sound) and
`LICENSE-CC0.txt`. Build the WAV files into `assets/sfx/sounds/` with
`python3 scripts/build_sfx_pack.py` when they are not already present.

Use it by default for presenter edits: pops/clicks on keyword and card
landings, typing under caption or DM-keyword typing, dings/chimes for
correct/confirmed/money beats, impacts/booms/risers for title landings
and reveals, and a short sting to close. Keep effects under the voice.
The pack deliberately contains no whooshes, per Stephano's rule: never
add a whoosh to a transition. Let Stephano listen to any new sound
before adding it to the pack or the repo.

## Techniques learned from Scarlet

Studied 2026-12-29 from Forward-Future/scarlet (MIT AI video editor);
full notes in `references/scarlet-learnings.md`. Apply by default,
under Stephano's confirmed rules where they differ:

- Dialogue: a correction replaces the mistake alone, a qualification
  keeps both lines; repeated lines play once with the fuller take and
  any unique setup kept; cut the mistake and the noticing together;
  restarts can be dropped half-clauses or hums the transcript misses, so
  listen where words stop; check grammar across every join; keep
  emphasis repetition and natural breaths.
- Shorts: hook in the first 2–3 seconds, one idea that pays off, end on
  the payoff without sign-off, visual change every 2–3 seconds, cards
  clear of the face, no intro card or decoration unless requested.
- Hook/cold open: propose the strongest later moment copied to the
  front, original left intact, and get Stephano's approval first.
- Punch-ins: ~110% across jump cuts, ~120% for emphasis, eyes a third
  down, size changes on cuts or between sentences, never mid-word.
- Music under speech: start ~18 dB down, ease in over ~0.3s, rise over
  ~0.8s, swell only in pauses of about two seconds or more.
- Captions: 1–2 lines of 32–42 characters, ~15–17 characters per
  second, break on phrases, keep names/numbers/units together.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask for two or three references in the same style when one video leaves the rules ambiguous, since the shared traits across references are the real style.

- Offer a short test edit in the learned style before a full production when the user has not yet confirmed the breakdown matches what they meant.

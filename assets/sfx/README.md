# Presenter Edit SFX

Stephano's sound-effects pack for presenter edits: **56 sounds** curated
from [Wyzowl SFX Kit](https://github.com/wyzowl/sfx-kit) and organised for
kinetic typography, UI cards, captions, data beats, money beats, reveals
and outro stings.

The sounds are **CC0 1.0 Universal** — free for commercial use, editing and
sharing, no credit required. Credit is welcome: "SFX Kit by Wyzowl". See
[`LICENSE-CC0.txt`](LICENSE-CC0.txt). The selection, naming, categories and
use notes are Stephano German's (Steph AI) Presenter Edit curation.

## Get the sounds

The WAV files (48 kHz, 24-bit) are built into `assets/sfx/sounds/` by:

```bash
python3 scripts/build_sfx_pack.py
```

That downloads the CC0 source kit and copies the 56 selected sounds into
place with the names in [`catalogue.json`](catalogue.json). If the WAV
files are already present in this folder, use them directly.

## How Stephano uses them

- Pops and clicks land **on** the keyword, card or list item appearing.
- Typing sits under caption / DM-keyword typing, low under the voice.
- Dings and chimes mark correct, confirmed and money beats only.
- Impacts, booms and risers are for title landings and reveals.
- **No whooshes on transitions** — Stephano's standing rule. This pack
  deliberately contains none.
- Keep effects under the voice; a sound you notice more than the word is
  too loud.

## Catalogue

| # | File | Use it for | Length |
|---|---|---|---|
| 1 | `sounds/pops/01-pop-small-in.wav` | Small keyword / list item pop | 0.04s |
| 2 | `sounds/pops/02-pop-medium-in.wav` | Main keyword pop | 0.06s |
| 3 | `sounds/pops/03-pop-large-in.wav` | Giant title pop | 0.11s |
| 4 | `sounds/pops/04-pop-medium-bubble.wav` | Playful bubble pop | 0.13s |
| 5 | `sounds/interface/05-click-button-medium.wav` | Button press | 0.02s |
| 6 | `sounds/interface/06-click-mouse-medium.wav` | Mouse / cursor click | 0.09s |
| 7 | `sounds/interface/07-click-tap-soft.wav` | Soft tap | 0.02s |
| 8 | `sounds/interface/08-click-snap-medium.wav` | Snap accent | 0.13s |
| 9 | `sounds/interface/09-click-toggle-on-medium.wav` | Toggle on | 0.03s |
| 10 | `sounds/interface/10-click-toggle-off-medium.wav` | Toggle off | 0.05s |
| 11 | `sounds/interface/11-click-hover-soft.wav` | Hover / highlight | 0.01s |
| 12 | `sounds/keyboard/12-keyboard-letter-medium.wav` | Single key | 0.08s |
| 13 | `sounds/keyboard/13-keyboard-return-medium.wav` | Enter / send | 0.10s |
| 14 | `sounds/keyboard/14-keyboard-typing-quick-short.wav` | Quick typing burst | 0.73s |
| 15 | `sounds/keyboard/15-keyboard-typing-steady-medium.wav` | Steady typing | 1.53s |
| 16 | `sounds/notifications/16-notification-message-in-soft.wav` | DM / message in | 0.42s |
| 17 | `sounds/notifications/17-notification-success-ding-ding.wav` | Success ding-ding | 0.99s |
| 18 | `sounds/notifications/18-notification-success-chime.wav` | Success chime | 0.96s |
| 19 | `sounds/notifications/19-notification-success-soft.wav` | Soft success | 0.53s |
| 20 | `sounds/notifications/20-notification-error-soft.wav` | Soft error | 0.57s |
| 21 | `sounds/notifications/21-notification-failure-fall.wav` | Failure / crossed out | 1.32s |
| 22 | `sounds/notifications/22-notification-alert-soft.wav` | Soft alert | 0.46s |
| 23 | `sounds/tones-data/23-tone-ding-mid.wav` | Highlight ding | 1.06s |
| 24 | `sounds/tones-data/24-tone-ding-high.wav` | Bright ding | 0.81s |
| 25 | `sounds/tones-data/25-tone-step-1.wav` | List step 1 | 0.51s |
| 26 | `sounds/tones-data/26-tone-step-3.wav` | List step 3 | 0.40s |
| 27 | `sounds/tones-data/27-tone-step-5.wav` | List step 5 | 0.35s |
| 28 | `sounds/tones-data/28-data-tick.wav` | Counter tick | 0.02s |
| 29 | `sounds/tones-data/29-data-countup-short.wav` | Short count-up | 0.62s |
| 30 | `sounds/tones-data/30-data-number-land.wav` | Number lands | 0.23s |
| 31 | `sounds/tones-data/31-data-chart-reveal.wav` | Chart reveal | 0.83s |
| 32 | `sounds/money/32-money-coin-drop.wav` | Coin drop | 0.68s |
| 33 | `sounds/money/33-money-register.wav` | Cash register | 0.91s |
| 34 | `sounds/money/34-money-card-tap.wav` | Card tap / payment | 0.27s |
| 35 | `sounds/impacts-reveals/35-impact-medium-firm.wav` | Card / title impact | 0.17s |
| 36 | `sounds/impacts-reveals/36-impact-deep-firm.wav` | Deep impact | 1.15s |
| 37 | `sounds/impacts-reveals/37-boom-hit-soft.wav` | Soft boom hit | 1.02s |
| 38 | `sounds/impacts-reveals/38-boom-drop-medium.wav` | Boom drop | 3.44s |
| 39 | `sounds/impacts-reveals/39-cinematic-slam-big.wav` | Cinematic title slam | 2.23s |
| 40 | `sounds/impacts-reveals/40-riser-1s-soft.wav` | 1s soft riser | 1.19s |
| 41 | `sounds/impacts-reveals/41-riser-2s-strong.wav` | 2s strong riser | 2.19s |
| 42 | `sounds/impacts-reveals/42-faller-1s-soft.wav` | 1s soft faller | 0.86s |
| 43 | `sounds/impacts-reveals/43-shimmer-short-sparkle.wav` | Short sparkle | 0.53s |
| 44 | `sounds/impacts-reveals/44-shimmer-medium-soft.wav` | Soft shimmer | 1.13s |
| 45 | `sounds/digital-motion/45-digital-glitch-subtle.wav` | Subtle glitch | 0.16s |
| 46 | `sounds/digital-motion/46-digital-blip-clear.wav` | Digital blip | 0.16s |
| 47 | `sounds/digital-motion/47-digital-power-up.wav` | Power up | 1.13s |
| 48 | `sounds/digital-motion/48-mechanical-shutter-light.wav` | Camera shutter | 0.11s |
| 49 | `sounds/digital-motion/49-transform-stretch.wav` | Stretchy text | 0.60s |
| 50 | `sounds/digital-motion/50-transform-grow.wav` | Grow / scale up | 0.69s |
| 51 | `sounds/digital-motion/51-appear-flip-quick.wav` | Quick card flip | 0.18s |
| 52 | `sounds/digital-motion/52-move-bounce.wav` | Bounce in | 0.93s |
| 53 | `sounds/stings/53-sting-minimal-short.wav` | Minimal outro sting | 1.26s |
| 54 | `sounds/stings/54-sting-bold-short.wav` | Bold outro sting | 1.71s |
| 55 | `sounds/stings/55-sting-tech-short.wav` | Tech outro sting | 3.14s |
| 56 | `sounds/stings/56-sting-warm-short.wav` | Warm outro sting | 1.67s |

#!/usr/bin/env python3
"""Build Stephano's Presenter Edit SFX pack (56 sounds).

Downloads Wyzowl SFX Kit (CC0 1.0, https://github.com/wyzowl/sfx-kit)
and copies the curated selection into assets/sfx/sounds/.
Credit welcome, not required: "SFX Kit by Wyzowl".
"""
import io, shutil, sys, urllib.request, zipfile
from pathlib import Path

SELECTION = [('pops/pop-small-in.wav', 'pops/01-pop-small-in.wav'), ('pops/pop-medium-in.wav', 'pops/02-pop-medium-in.wav'), ('pops/pop-large-in.wav', 'pops/03-pop-large-in.wav'), ('pops/pop-medium-bubble.wav', 'pops/04-pop-medium-bubble.wav'), ('interface/click-button-medium.wav', 'interface/05-click-button-medium.wav'), ('interface/click-mouse-medium.wav', 'interface/06-click-mouse-medium.wav'), ('interface/click-tap-soft.wav', 'interface/07-click-tap-soft.wav'), ('interface/click-snap-medium.wav', 'interface/08-click-snap-medium.wav'), ('interface/click-toggle-on-medium.wav', 'interface/09-click-toggle-on-medium.wav'), ('interface/click-toggle-off-medium.wav', 'interface/10-click-toggle-off-medium.wav'), ('interface/click-hover-soft.wav', 'interface/11-click-hover-soft.wav'), ('keyboard/keyboard-letter-medium.wav', 'keyboard/12-keyboard-letter-medium.wav'), ('keyboard/keyboard-return-medium.wav', 'keyboard/13-keyboard-return-medium.wav'), ('keyboard/keyboard-typing-quick-short.wav', 'keyboard/14-keyboard-typing-quick-short.wav'), ('keyboard/keyboard-typing-steady-medium.wav', 'keyboard/15-keyboard-typing-steady-medium.wav'), ('notifications/notification-message-in-soft.wav', 'notifications/16-notification-message-in-soft.wav'), ('notifications/notification-success-ding-ding.wav', 'notifications/17-notification-success-ding-ding.wav'), ('notifications/notification-success-chime.wav', 'notifications/18-notification-success-chime.wav'), ('notifications/notification-success-soft.wav', 'notifications/19-notification-success-soft.wav'), ('notifications/notification-error-soft.wav', 'notifications/20-notification-error-soft.wav'), ('notifications/notification-failure-fall.wav', 'notifications/21-notification-failure-fall.wav'), ('notifications/notification-alert-soft.wav', 'notifications/22-notification-alert-soft.wav'), ('tones/tone-ding-mid.wav', 'tones-data/23-tone-ding-mid.wav'), ('tones/tone-ding-high.wav', 'tones-data/24-tone-ding-high.wav'), ('tones/tone-step-1.wav', 'tones-data/25-tone-step-1.wav'), ('tones/tone-step-3.wav', 'tones-data/26-tone-step-3.wav'), ('tones/tone-step-5.wav', 'tones-data/27-tone-step-5.wav'), ('data/data-tick.wav', 'tones-data/28-data-tick.wav'), ('data/data-countup-short.wav', 'tones-data/29-data-countup-short.wav'), ('data/data-number-land.wav', 'tones-data/30-data-number-land.wav'), ('data/data-chart-reveal.wav', 'tones-data/31-data-chart-reveal.wav'), ('money/money-coin-drop.wav', 'money/32-money-coin-drop.wav'), ('money/money-register.wav', 'money/33-money-register.wav'), ('money/money-card-tap.wav', 'money/34-money-card-tap.wav'), ('impacts/impact-medium-firm.wav', 'impacts-reveals/35-impact-medium-firm.wav'), ('impacts/impact-deep-firm.wav', 'impacts-reveals/36-impact-deep-firm.wav'), ('booms-and-bass/boom-hit-soft.wav', 'impacts-reveals/37-boom-hit-soft.wav'), ('booms-and-bass/boom-drop-medium.wav', 'impacts-reveals/38-boom-drop-medium.wav'), ('cinematic-hits/cinematic-slam-big.wav', 'impacts-reveals/39-cinematic-slam-big.wav'), ('risers-and-fallers/riser-1s-soft.wav', 'impacts-reveals/40-riser-1s-soft.wav'), ('risers-and-fallers/riser-2s-strong.wav', 'impacts-reveals/41-riser-2s-strong.wav'), ('risers-and-fallers/faller-1s-soft.wav', 'impacts-reveals/42-faller-1s-soft.wav'), ('shimmers/shimmer-short-sparkle.wav', 'impacts-reveals/43-shimmer-short-sparkle.wav'), ('shimmers/shimmer-medium-soft.wav', 'impacts-reveals/44-shimmer-medium-soft.wav'), ('digital/digital-glitch-subtle.wav', 'digital-motion/45-digital-glitch-subtle.wav'), ('digital/digital-blip-clear.wav', 'digital-motion/46-digital-blip-clear.wav'), ('digital/digital-power-up.wav', 'digital-motion/47-digital-power-up.wav'), ('mechanical/mechanical-shutter-light.wav', 'digital-motion/48-mechanical-shutter-light.wav'), ('shape-changes/transform-stretch.wav', 'digital-motion/49-transform-stretch.wav'), ('shape-changes/transform-grow.wav', 'digital-motion/50-transform-grow.wav'), ('appear-and-vanish/appear-flip-quick.wav', 'digital-motion/51-appear-flip-quick.wav'), ('bounce-spin-zoom/move-bounce.wav', 'digital-motion/52-move-bounce.wav'), ('logo-stings/sting-minimal-short.wav', 'stings/53-sting-minimal-short.wav'), ('logo-stings/sting-bold-short.wav', 'stings/54-sting-bold-short.wav'), ('logo-stings/sting-tech-short.wav', 'stings/55-sting-tech-short.wav'), ('logo-stings/sting-warm-short.wav', 'stings/56-sting-warm-short.wav')]

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "sfx" / "sounds"
URLS = [
    "https://codeload.github.com/wyzowl/sfx-kit/zip/refs/heads/main",
    "https://codeload.github.com/wyzowl/sfx-kit/zip/refs/heads/master",
]

def main():
    data = None
    for url in URLS:
        try:
            print(f"Downloading {url} ...")
            with urllib.request.urlopen(url, timeout=120) as r:
                data = r.read()
            break
        except Exception as e:
            print(f"  failed: {e}", file=sys.stderr)
    if not data:
        sys.exit("Could not download Wyzowl SFX Kit.")
    zf = zipfile.ZipFile(io.BytesIO(data))
    names = zf.namelist()
    prefix = names[0].split("/")[0] + "/sounds/"
    made = 0
    for src, dst in SELECTION:
        member = prefix + src
        if member not in names:
            sys.exit(f"Missing in source kit: {src}")
        target = OUT / dst
        target.parent.mkdir(parents=True, exist_ok=True)
        with zf.open(member) as f, open(target, "wb") as out:
            shutil.copyfileobj(f, out)
        made += 1
    print(f"Done: {made} sounds in {OUT}")

if __name__ == "__main__":
    main()

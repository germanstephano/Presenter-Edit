#!/usr/bin/env python3
"""Probe a reference video and extract frames for visual analysis.

Usage:
    analyze_reference.py <video-file> <output-dir>

Writes probe.json, analysis.json, summary.md, frames/ and contact-sheet.jpg
into the output directory. Requires ffmpeg and ffprobe on PATH.
"""

import json
import math
import re
import subprocess
import sys
from pathlib import Path


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    video = Path(sys.argv[1]).expanduser()
    out = Path(sys.argv[2]).expanduser()
    if not video.is_file():
        print(f"Not a file: {video}")
        return 1
    out.mkdir(parents=True, exist_ok=True)
    frames_dir = out / "frames"
    frames_dir.mkdir(exist_ok=True)

    probe = run([
        "ffprobe", "-v", "quiet", "-print_format", "json",
        "-show_format", "-show_streams", str(video),
    ])
    if probe.returncode != 0:
        print(f"ffprobe failed: {probe.stderr.strip()}")
        return 1
    probe_data = json.loads(probe.stdout)
    (out / "probe.json").write_text(json.dumps(probe_data, indent=2))

    fmt = probe_data.get("format", {})
    duration = float(fmt.get("duration") or 0)
    streams = probe_data.get("streams", [])
    vstream = next((s for s in streams if s.get("codec_type") == "video"), {})
    astream = next((s for s in streams if s.get("codec_type") == "audio"), None)

    fps = None
    rate = vstream.get("avg_frame_rate") or vstream.get("r_frame_rate") or ""
    if "/" in rate:
        num, den = rate.split("/", 1)
        if float(den):
            fps = round(float(num) / float(den), 3)

    # Aim for one frame per second, capped so long videos stay reviewable.
    target_frames = max(8, min(60, math.ceil(duration) if duration else 12))
    interval = duration / target_frames if duration else 1.0
    fps_filter = 1.0 / interval if interval else 1.0

    frame_cmd = run([
        "ffmpeg", "-y", "-v", "error", "-i", str(video),
        "-vf", f"fps={fps_filter:.6f},scale=480:-2",
        "-frames:v", str(target_frames),
        str(frames_dir / "frame-%03d.jpg"),
    ])
    frame_files = sorted(frames_dir.glob("frame-*.jpg"))

    cols = 6
    rows = max(1, math.ceil(len(frame_files) / cols)) if frame_files else 1
    sheet_cmd = run([
        "ffmpeg", "-y", "-v", "error", "-i", str(video),
        "-vf", f"fps={fps_filter:.6f},scale=320:-2,tile={cols}x{rows}:margin=4:padding=4",
        "-frames:v", "1", str(out / "contact-sheet.jpg"),
    ])

    # Scene-change timestamps give a first read on cut rhythm.
    scene_cmd = run([
        "ffmpeg", "-v", "info", "-i", str(video),
        "-vf", "select='gt(scene,0.4)',showinfo",
        "-f", "null", "-",
    ])
    scene_times = [
        round(float(t), 3)
        for t in re.findall(r"pts_time:([0-9.]+)", scene_cmd.stderr)
    ]

    audio_stats = None
    if astream:
        vol = run([
            "ffmpeg", "-v", "info", "-i", str(video),
            "-af", "volumedetect", "-f", "null", "-",
        ])
        mean = re.search(r"mean_volume:\s*(-?[0-9.]+) dB", vol.stderr)
        peak = re.search(r"max_volume:\s*(-?[0-9.]+) dB", vol.stderr)
        audio_stats = {
            "codec": astream.get("codec_name"),
            "channels": astream.get("channels"),
            "sample_rate": astream.get("sample_rate"),
            "mean_volume_db": float(mean.group(1)) if mean else None,
            "max_volume_db": float(peak.group(1)) if peak else None,
        }

    analysis = {
        "source": str(video),
        "duration_seconds": round(duration, 3) if duration else None,
        "width": vstream.get("width"),
        "height": vstream.get("height"),
        "fps": fps,
        "video_codec": vstream.get("codec_name"),
        "audio": audio_stats,
        "frame_interval_seconds": round(interval, 3),
        "frames_extracted": len(frame_files),
        "scene_change_times_seconds": scene_times,
        "scene_changes_detected": len(scene_times),
        "frames_ok": frame_cmd.returncode == 0,
        "contact_sheet_ok": sheet_cmd.returncode == 0,
    }
    (out / "analysis.json").write_text(json.dumps(analysis, indent=2))

    lines = [
        "# Reference video analysis",
        "",
        f"- Source: {video.name}",
        f"- Duration: {analysis['duration_seconds']} seconds",
        f"- Size: {analysis['width']}x{analysis['height']} at {fps} fps",
        f"- Frames extracted: {len(frame_files)} "
        f"(one every {analysis['frame_interval_seconds']} seconds)",
        f"- Scene changes detected: {len(scene_times)} "
        f"at {scene_times}",
    ]
    if audio_stats:
        lines.append(
            f"- Audio: {audio_stats['codec']}, "
            f"mean {audio_stats['mean_volume_db']} dB, "
            f"peak {audio_stats['max_volume_db']} dB"
        )
    else:
        lines.append("- Audio: none detected")
    lines += [
        "",
        "Inspect contact-sheet.jpg and the frames in order, then write the",
        "style breakdown with timestamps into the style library.",
        "",
    ]
    (out / "summary.md").write_text("\n".join(lines))
    print(json.dumps(analysis, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())

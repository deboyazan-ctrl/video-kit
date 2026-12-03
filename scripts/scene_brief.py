#!/usr/bin/env python3
"""
scene_brief.py <video> [--out DIR] [--width N] [--cuts-threshold F]

Describe a clip in numbers, so a music suggestion rests on something.

Claude cannot hear. It can look at frames and it can measure, so the useful
division is: this reports what the footage objectively IS - how often it cuts,
how much it moves, how bright, how saturated, how warm - and renders a contact
sheet to look at. The suggestion that follows is then argued from those
numbers instead of from an impression, and the person who can actually hear
makes the call.

Everything is measured on frames scaled down to --width; nothing here needs
the full resolution and 4K decodes slowly.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw


def probe(path, entries, stream=None):
    cmd = ["ffprobe", "-v", "error"]
    if stream:
        cmd += ["-select_streams", stream]
    cmd += ["-show_entries", entries, "-of", "default=nw=1:nk=1", str(path)]
    out = subprocess.run(cmd, capture_output=True, text=True).stdout
    return [l for l in out.strip().splitlines() if l]


def audio_level(path):
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "info", "-i", str(path),
                        "-vn", "-af", "volumedetect", "-f", "null", "-"],
                       capture_output=True, text=True)
    out = {}
    for line in r.stderr.splitlines():
        if "mean_volume:" in line:
            out["mean_db"] = float(line.split("mean_volume:")[1].split("dB")[0])
        if "max_volume:" in line:
            out["max_db"] = float(line.split("max_volume:")[1].split("dB")[0])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--out", default=None)
    ap.add_argument("--width", type=int, default=320)
    ap.add_argument("--cuts-threshold", type=float, default=28.0,
                    help="mean per-pixel change that counts as a cut")
    ap.add_argument("--sheet", type=int, default=8, help="frames in the contact sheet")
    args = ap.parse_args()

    video = Path(args.video)
    if not video.exists():
        sys.exit(f"{video} not found")
    out = Path(args.out) if args.out else Path.cwd() / "brief"
    out.mkdir(parents=True, exist_ok=True)

    W0, H0 = (int(v) for v in probe(video, "stream=width,height", "v:0")[:2])
    rate = probe(video, "stream=r_frame_rate", "v:0")[0]
    num, den = (float(x) for x in rate.split("/"))
    fps = num / den
    dur = float(probe(video, "format=duration")[0])
    has_audio = bool(probe(video, "stream=index", "a"))

    w = args.width
    h = int(round(H0 * w / W0 / 2) * 2)
    raw = subprocess.run(
        ["ffmpeg", "-nostdin", "-v", "error", "-i", str(video),
         "-vf", f"scale={w}:{h}", "-fps_mode", "passthrough",
         "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
        capture_output=True, check=True).stdout
    n = w * h * 3
    frames = [np.frombuffer(raw[i * n:(i + 1) * n], np.uint8).reshape(h, w, 3)
              .astype(np.float32) for i in range(len(raw) // n)]
    if not frames:
        sys.exit("decoded nothing")

    # --- cuts: a jump in mean per-pixel change ---------------------------
    diffs = np.array([np.abs(frames[i] - frames[i - 1]).mean()
                      for i in range(1, len(frames))])
    cut_at = [0] + [i + 1 for i, d in enumerate(diffs) if d > args.cuts_threshold] \
             + [len(frames)]
    shots = [(a, b) for a, b in zip(cut_at, cut_at[1:]) if b - a >= 3]

    # --- look --------------------------------------------------------------
    stack = np.stack(frames)
    luma = stack.mean(axis=3)
    mx = stack.max(axis=3); mn = stack.min(axis=3)
    sat = np.where(mx > 1, (mx - mn) / np.maximum(mx, 1), 0)
    warm = stack[..., 0] - stack[..., 2]

    # A wiper, a strobe, a passing fence - anything periodic throws a big
    # frame difference and reads as a cut. The tell is that the "shots" come
    # out all the same length: real cuts almost never do. On the clip this was
    # written against, one continuous 25 s drive through rain came back as
    # eleven shots, nine of them 1.40 s to the frame, and a music suggestion
    # built on "it cuts every 1.4 s" would have been matching a rhythm that
    # does not exist.
    suspect = None
    mid = [(b - a) / fps for a, b in shots][1:-1]
    if len(mid) >= 4:
        m = float(np.mean(mid))
        spread = float(np.std(mid)) / m if m else 1.0
        if spread < 0.08:
            suspect = (f"{len(shots)} shots were found and the middle ones are all "
                       f"{m:.2f}s give or take {spread:.0%} - that regularity is "
                       f"something moving through the frame on a cycle, not editing. "
                       f"Look at the sheet before using any of the cut numbers.")

    brief = {
        "file": video.name,
        "resolution": f"{W0}x{H0}",
        "fps": round(fps, 2),
        "duration_s": round(dur, 2),
        "frames": len(frames),
        "has_audio": has_audio,
        "shots": len(shots),
        "cuts_per_minute": round(60 * max(len(shots) - 1, 0) / dur, 1),
        "cuts_look_wrong": suspect,
        "shot_lengths_s": [round((b - a) / fps, 2) for a, b in shots][:40],
        "motion": {
            "mean_change_per_frame": round(float(diffs.mean()), 2),
            "quietest": round(float(np.percentile(diffs, 10)), 2),
            "busiest": round(float(np.percentile(diffs, 90)), 2),
        },
        "light": {
            "mean_luma_0_255": round(float(luma.mean()), 1),
            "darkest_frame": round(float(luma.mean(axis=(1, 2)).min()), 1),
            "brightest_frame": round(float(luma.mean(axis=(1, 2)).max()), 1),
            "contrast_within_frame": round(float(luma.std(axis=(1, 2)).mean()), 1),
        },
        "colour": {
            "mean_saturation_0_1": round(float(sat.mean()), 3),
            "warm_minus_cool": round(float(warm.mean()), 1),
            "reading": None,
        },
    }
    wmc = brief["colour"]["warm_minus_cool"]
    brief["colour"]["reading"] = ("warm" if wmc > 6 else
                                  "cool" if wmc < -6 else "close to neutral")
    if has_audio:
        brief["audio"] = audio_level(video)

    # --- contact sheet, one frame from each shot (or evenly spaced) --------
    picks = [a + (b - a) // 2 for a, b in shots][:args.sheet]
    while len(picks) < min(args.sheet, len(frames)):
        step = max(len(frames) // (args.sheet + 1), 1)
        picks = list(range(step, len(frames), step))[:args.sheet]
        break
    tiles = []
    for i in picks:
        im = Image.fromarray(frames[i].astype(np.uint8)).resize((w, h), Image.LANCZOS)
        ImageDraw.Draw(im).text((6, 5), f"{i / fps:.1f}s", fill=(255, 80, 80))
        tiles.append(im)
    if tiles:
        cols = min(4, len(tiles))
        rows = (len(tiles) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * w + (cols - 1) * 6,
                                  rows * h + (rows - 1) * 6), (18, 18, 18))
        for i, t in enumerate(tiles):
            sheet.paste(t, ((i % cols) * (w + 6), (i // cols) * (h + 6)))
        sheet.save(out / "sheet.png")
        brief["sheet"] = str(out / "sheet.png")

    (out / "brief.json").write_text(json.dumps(brief, indent=2))
    print(json.dumps(brief, indent=2))
    if suspect:
        print(f"\n!! {suspect}")
    print(f"\n-> {out}/brief.json  and  {out}/sheet.png")


if __name__ == "__main__":
    main()

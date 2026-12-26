"""Measure how a video is cut and graded, for references and for our own exports.

Run: uv run --no-project --with librosa --with numpy python -I measure.py video.mp4 [more.mp4 ...]

"on a sound onset" and "on a beat" are printed next to the score a random cut would get,
because music has so many onsets that a high percentage alone means little.
"""
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

import librosa
import numpy as np

FFMPEG = shutil.which("ffmpeg") or "/opt/homebrew/bin/ffmpeg"
FFPROBE = shutil.which("ffprobe") or "/opt/homebrew/bin/ffprobe"
WINDOW = 0.08  # seconds either side that still counts as "on it"


def measure(path):
    info = json.loads(subprocess.run(
        [FFPROBE, "-v", "error", "-show_entries", "stream=codec_type,width,height,r_frame_rate", "-of", "json", str(path)],
        capture_output=True, text=True, check=True).stdout)["streams"]
    video = next(s for s in info if s["codec_type"] == "video")
    num, den = map(int, video["r_frame_rate"].split("/"))
    fps = num / den
    w = 90
    h = max(2, round(w * video["height"] / video["width"] / 2) * 2)
    raw = subprocess.run([FFMPEG, "-v", "error", "-i", str(path), "-vf", f"scale={w}:{h}", "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    v = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3).astype(np.float32)
    n = len(v)

    # A cut is a frame difference that stands out from its neighbours.
    diff = np.r_[0, np.abs(np.diff(v, axis=0)).mean(axis=(1, 2, 3))]
    cuts = [i for i in range(2, n - 2)
            if diff[i] > 18 and diff[i] > 2.5 * np.median(diff[max(0, i - 8):i + 9]) and diff[i] == diff[i - 2:i + 3].max()]
    edges = [0] + cuts + [n]
    lens = np.array([(b - a) / fps for a, b in zip(edges, edges[1:])])
    body = lens[1:-1] if len(lens) > 2 else lens

    print(f"\n{path.name}: {video['width']}x{video['height']} {fps:.0f}fps {n / fps:.1f}s")
    print(f"  shots {len(lens)} | typical (median, without first and last) {np.median(body):.2f}s | "
          f"first {lens[0]:.1f}s | last {lens[-1]:.1f}s | under 0.5s {np.mean(lens < 0.5):.0%} | over 2s {np.mean(lens > 2):.0%}")

    luma = v @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    mx, mn = v.max(axis=3), v.min(axis=3)
    saturation = ((mx - mn) / np.maximum(mx, 1)).mean()
    print(f"  black point {np.percentile(luma, 2):.0f} | white point {np.percentile(luma, 98):.0f} | "
          f"average brightness {luma.mean():.0f} | saturation {saturation:.2f}")

    if not any(s["codec_type"] == "audio" for s in info):
        print("  no audio")
        return
    with tempfile.TemporaryDirectory() as tmp:
        wav = pathlib.Path(tmp) / "a.wav"
        subprocess.run([FFMPEG, "-v", "error", "-i", str(path), "-vn", "-ac", "1", "-ar", "22050", str(wav)], check=True)
        y, sr = librosa.load(wav)
    tempo, beats = librosa.beat.beat_track(y=y, sr=sr, units="time")
    onsets = librosa.onset.onset_detect(y=y, sr=sr, units="time")
    times = np.array(cuts) / fps
    every = np.arange(n) / fps

    def hit(points, at):
        return np.mean([np.min(np.abs(points - t)) <= WINDOW for t in at]) if len(points) and len(at) else 0.0

    print(f"  tempo {float(np.atleast_1d(tempo)[0]):.0f} | cuts on a sound onset {hit(onsets, times):.0%} "
          f"(random {hit(onsets, every):.0%}) | on a beat {hit(beats, times):.0%} (random {hit(beats, every):.0%})")
    log = subprocess.run([FFMPEG, "-hide_banner", "-i", str(path), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
                         capture_output=True, text=True).stderr.split("Summary:")[-1]
    loud, peak = re.search(r"I:\s+(-?[\d.]+) LUFS", log), re.search(r"Peak:\s+(-?[\d.]+) dBFS", log)
    if loud and peak:
        print(f"  loudness {loud[1]} LUFS | true peak {peak[1]} dBFS")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for name in sys.argv[1:]:
        measure(pathlib.Path(name))

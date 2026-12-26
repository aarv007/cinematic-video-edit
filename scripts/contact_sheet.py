"""Make contact sheets: one row of 8 frames per clip, labelled with time.

Run: uv run --no-project --with pillow python -I contact_sheet.py <output-folder> clip.mov [more.mov ...]
"""
import io
import json
import pathlib
import shutil
import subprocess
import sys

from PIL import Image, ImageDraw

FFMPEG = shutil.which("ffmpeg") or "/opt/homebrew/bin/ffmpeg"
FFPROBE = shutil.which("ffprobe") or "/opt/homebrew/bin/ffprobe"
FRAMES, CELL, ROWS = 8, 240, 8


def row(path):
    info = json.loads(subprocess.run(
        [FFPROBE, "-v", "error", "-show_entries", "format=duration", "-of", "json", str(path)],
        capture_output=True, text=True, check=True).stdout)
    length = float(info["format"]["duration"])
    strip = Image.new("RGB", (CELL * FRAMES, CELL + 16))
    draw = ImageDraw.Draw(strip)
    draw.text((4, 2), f"{path.name}  {length:.1f}s", fill="yellow")
    for i in range(FRAMES):
        at = length * (i + 0.5) / FRAMES
        data = subprocess.run(
            [FFMPEG, "-v", "error", "-ss", f"{at:.3f}", "-i", str(path), "-frames:v", "1",
             "-vf", f"scale={CELL}:{CELL}:force_original_aspect_ratio=decrease", "-f", "image2pipe",
             "-c:v", "png", "-"], capture_output=True, check=True).stdout
        if data:
            strip.paste(Image.open(io.BytesIO(data)), (i * CELL, 16))
            draw.text((i * CELL + 4, 20), f"{at:.1f}", fill="yellow")
    return strip


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    out = pathlib.Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    clips = [pathlib.Path(p) for p in sys.argv[2:] if not pathlib.Path(p).name.startswith("._")]
    for page, start in enumerate(range(0, len(clips), ROWS)):
        rows = [row(p) for p in clips[start:start + ROWS]]
        sheet = Image.new("RGB", (CELL * FRAMES, sum(r.height for r in rows)))
        for n, strip in enumerate(rows):
            sheet.paste(strip, (0, n * strip.height))
        name = out / f"sheet{page:02d}.jpg"
        sheet.save(name, quality=85)
        print(name)


if __name__ == "__main__":
    main()

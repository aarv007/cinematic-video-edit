---
name: cinematic-video-edit
description: Cinematic editing for travel, safari, hotel, fashion and brand films and reels - real moments, natural sound, warm natural colour, no text by default. Use when the user asks for a cinematic edit, reel or film, a travel, hotel or lifestyle film, or an edit "like this reference", and when they say "save it as cinematic" (append the lesson here).
---

# Cinematic video edit

The viewer should feel they are following someone through a real experience, with the place as the hero. It is not a generic travel montage or a pile of pretty shots.

Read [GUIDELINES.md](GUIDELINES.md) before starting. It holds the general commercial standards; this file holds the cinematic style. The user's brief overrides both.

## Ask first
Ask only about what changes the edit: length, format, where to edit, music. If the user sent a reference video, study it and follow it. For a major creative call, come with a recommendation.

## Setup
- Needs `ffmpeg` and `ffprobe`, and `uv` for the two scripts.
- Edit where the project lives: Final Cut Pro (FCPXML into a new event), Premiere Pro or Resolve (needs a connector), or render with ffmpeg if there is no editor.
- Link the original media, never proxies. Never overwrite footage, a project or a library: use a new version name.
- Deliver a full-quality export and a phone copy under 30 MB.

## Defaults
- 1080x1920, 25 fps. 16:9 when asked.
- 30-60 s.
- **No text**: no captions, titles or logos added to the picture unless asked.

## What good references do (five travel reels, measured)
| Mood | Length | Shots | Typical shot | First | Last |
|---|---|---|---|---|---|
| warm, natural (16:9 lodge film) | 62 s | 60 | 1.0 s | 2.3 s | 6.4 s |
| warm, backlit, close-ups | 35 s | 35 | 0.9 s | 0.1 s | 3.3 s |
| deep blue, dim | 29 s | 24 | 1.0 s | 2.2 s | 3.0 s |
| warm and teal | 13 s | 15 | 1.0 s | 2.3 s | 1.3 s |
| black and white portraits with colour | 67 s | 36 | 1.2 s, holds to 5 s | 4.9 s | 1.7 s |

- **Shots are short, about 1 s.** The calm comes from composition and slow motion, not from long takes.
- **Open on one strong image for 2-2.5 s.**
- **Close on the longest hold, 3 s or more**, on the best image.
- **Do not snap every cut to a beat.** Cut on action and movement, and put act changes and the hero reveal on a hit or phrase change you can hear.
- **A burst** of quick shots (0.2-0.5 s) may appear once, just before the peak.

## Story
| Position in film | Act | Footage |
|---|---|---|
| 0-10% | Hook | The strongest image of the place, or a reveal |
| 10-25% | Arrive | Wide establishing shots, travel, first look |
| 25-45% | The stay | Rooms, food, details, hosts |
| 45-75% | Out there | Vehicle, then wildlife or the activity |
| 75-90% | People and culture | Whole moments with their own sound |
| 90-100% | Golden hour | Sunset or fire, then one last held shot |

Keep days and times in order. Skip acts the footage does not have.

## Choosing shots
- Look at every clip before using it:
  `uv run --no-project --with pillow python -I "${CLAUDE_SKILL_DIR}/scripts/contact_sheet.py" <output-folder> <clips...>`
  Keep notes so nothing needs watching twice.
- Mix sizes: extreme wide, wide, medium, close-up, macro.
- Lean on close details (eyes, hands, feet, fabric), backlit silhouettes, reflections, shooting through foreground, and a view from above.
- Every shot moves: the subject or the camera.
- Match movement across a cut: walk to walk, vehicle to animal, pan to pan.
- Never repeat the hero shot or add filler to hit a length. Stabilise a shaky shot you keep.
- Check the first, middle and last frame of each used range for focus, exposure and half-cut logos.

## Speed
Slow movement (walking, animals, fabric, water) only as far as the frame rate allows: 50 fps on a 25 fps timeline is 50%. Real speed when someone talks or the sound matters. No speed ramps.

## Transitions
Straight cuts. Short fade in and out, and a dip to black between acts if needed. No whips, zooms, glitches or flashes. No gaps.

## Colour (the order matters)
1. **Convert each camera correctly**, once. Log footage needs its maker's LUT, unless the editor already converts it (Final Cut converts Apple Log itself). Rec.709 needs none.
2. **White balance on skin**, using the vectorscope skin line. Small moves.
3. **Exposure, placed before the LUT** in the effect order: highlights near 100 without going over, shadows down to 0 without going under.
4. **Saturation**: a small lift at most.
5. **A gentle S-curve.**
6. Compare neighbouring shots so exposure and white balance match.

**Look:** warm and natural. Earth tones, realistic greens, warm golden highlights, natural skin, detail in the shadows, soft highlights. Avoid orange-and-teal, crushed shadows and neon greens.

## Sound
- One track the user supplied or has a licence for. Never lift a reference's song unless the user says they have the right to use it.
- Keep real sound under the music (birds, wind, engine, footsteps) and lower the music for it. Never add wildlife sounds that were not there.

## Honesty
Only real footage: no stock and no AI footage without approval. Never suggest an experience or service that was not filmed. Show local communities respectfully, in whole moments, not as decoration.

## Workflow
1. Confirm length, format and where to edit. State other assumptions.
2. Review the footage with contact sheets.
3. Choose music and mark its hits and phrase changes.
4. Write a shot list (time, act, clip, in point, length, speed, sound).
5. Build as a new project or version, then colour.
6. Check the export (below), and say what you could not check.
7. Deliver.

## Check the export
```bash
uv run --no-project --with librosa --with numpy python -I "${CLAUDE_SKILL_DIR}/scripts/measure.py" <export.mp4>
```
| Measure | Warm target | Moody target |
|---|---|---|
| Typical shot | 0.8-1.4 s | same |
| First shot | 2 s or more | same |
| Last shot | 3 s or more | same |
| Black point | 5-12 | 0-5 |
| White point | 218-245 | about 190 |
| Average brightness | 85-110 | about 65 |
| Saturation | 0.36-0.46 | about 0.47 |
| Loudness | -14 LUFS, true peak -1 dBFS or lower | same |

These are guardrails, not a score. If a choice breaks one on purpose, say why.

## Save it as cinematic
When the user teaches a technique or gives feedback and says "save it as cinematic", add it below: date, source, technique, how to do it.

## Learned techniques

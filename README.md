# Cinematic Video Edit: a Claude Code skill

**Turn raw footage into cinematic reels that make a lifestyle brand look premium.** This skill teaches Claude Code to edit with a story, not just a montage: pacing measured from real reference videos, strict shot selection, warm natural colour, clean sound, and a quality check on every export.

## Install

For all your projects:

```bash
git clone https://github.com/YOUR-USERNAME/cinematic-video-edit.git ~/.claude/skills/cinematic-video-edit
```

For one project only, run this inside the project folder:

```bash
git clone https://github.com/YOUR-USERNAME/cinematic-video-edit.git .claude/skills/cinematic-video-edit
```

Or download the ZIP from GitHub, unzip it, and rename the folder to `cinematic-video-edit` inside `~/.claude/skills/`.

Then start a new Claude Code session.

## Requirements

- [Claude Code](https://claude.com/claude-code)
- ffmpeg and uv (on a Mac: `brew install ffmpeg uv`)
- Optional: Final Cut Pro, or a connector for Premiere Pro or DaVinci Resolve. The skill holds the editing method, not an editor connection.

## Use

Put your footage in a folder, open Claude Code there and ask, for example:

> Make a 40 second cinematic vertical reel from the clips in ./footage using ./music.mp3

Or call it directly with `/cinematic-video-edit`.

Give feedback and say "save it as cinematic" to teach it your own taste.

## What is inside

| File | What it does |
|---|---|
| `SKILL.md` | The cinematic style and workflow |
| `GUIDELINES.md` | Commercial editing standards, with sources |
| `scripts/contact_sheet.py` | Frame sheets for reviewing footage |
| `scripts/measure.py` | Shot length, colour levels, cut timing and loudness of a video |

No footage, music or LUTs are included. Bring your own and check you have the rights to them.

## Licence

MIT. Shot by Aarav.

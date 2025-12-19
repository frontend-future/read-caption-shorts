# "Read Caption" Shorts

Watch this loom first: https://www.loom.com/share/ed0b1d21e7914e72b0d36ebc5c12b5a2

Generates a vertical 9:16 (1080x1920) 7-second reel from `bRoll.mov` with on-screen captions.

## Prerequisites

- Python 3.9+ (3.10+ recommended)
- macOS or Linux (tested with macOS paths in the script)

Notes:
- The script uses `imageio-ffmpeg` to find an `ffmpeg` binary. If one is not available, the library may download it on first run.
- The caption font defaults to Inter if installed, otherwise it falls back to a system font.

## First-time setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python3 generate_reel.py
```

Output is written to a timestamped folder like:

```
output_YYYYMMDD_HHMMSS/reel.mp4
```

## Customize

- Edit the caption text and timing in `generate_reel.py` (look for `main_caption` and `subcaption`).
- Replace `bRoll.mov` with your own source clip (keep the filename or update `input_file`).

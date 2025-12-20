# "Read Caption" Shorts

Watch this loom first: https://www.loom.com/share/ed0b1d21e7914e72b0d36ebc5c12b5a2

Here is a good example clip: https://www.instagram.com/reel/DLoPE5uRUx2/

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

## Todo

- [x] Build a proof of concept in python
- [x] Generated video should be 7 seconds long
- [x] Generated video should use a random 7-second clip from the given b-roll video
- [x] "(Read caption)" subtext should appear at the 4 second mark
- [x] Convert the Python script to a Node script
- [x] Make the text generated in the videos use "Inter" font
- [ ] Add a trending sound to the repo & make the generated video use the trending segment of the audio
- [ ] Add a few more trending sounds to the project, and make the script randomly use one of the audios
- [ ] Update the README.md to reflect how to run the new node project


Eventually we'll want to:
- generate the video main title with an LLM api call
- generate the caption with an LLM api call
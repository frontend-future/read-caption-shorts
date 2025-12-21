# "Read Caption" Shorts

Watch this loom first: https://www.loom.com/share/ed0b1d21e7914e72b0d36ebc5c12b5a2

Here is a good example clip: https://www.instagram.com/reel/DLoPE5uRUx2/

Generates a vertical 9:16 (1080x1920) 7-second reel from `bRoll.mov` with on-screen captions.

## Prerequisites

- Node.js (v14+ recommended)
- FFmpeg installed and available in PATH

Notes:
- FFmpeg must be installed separately and accessible from the command line.
- The script uses the `Inter.ttf` font file located in the project root for all captions.

## First-time setup

```bash
npm install
```

## Run

```bash
node main.js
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
- [x] Add a trending sound to the repo & make the generated video use the trending segment of the audio
- [x] Add a few more trending sounds to the project, and make the script randomly use one of the audios
- [x] Update the README.md to reflect how to run the new node project


Eventually we'll want to:
- generate the video main title with an LLM api call
- generate the caption with an LLM api call
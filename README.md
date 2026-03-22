# Video Transcriber

Web app that transcribes videos and generates PowerPoint presentations using Whisper + Claude AI.

## Run Directly (same network access)

```bash
python app.py
```
Then open `http://localhost:5000` in a browser.
Other computers on the same Wi-Fi can access it at `http://YOUR_IP:5000`.

## Build a Standalone .EXE

To distribute to other computers as a self-contained app:

### Prerequisites
1. Python installed with PATH configured
2. [ffmpeg](https://www.gyan.dev/ffmpeg/builds/) — download `ffmpeg-release-essentials.zip`, extract `ffmpeg.exe` into this folder

### Build
```
build.bat
```
This installs all dependencies and creates `dist\VideoTranscriber\`.

### Distribute
Send the entire `dist\VideoTranscriber\` folder to the other computer.
They run `VideoTranscriber.exe` — it will ask for an Anthropic API key on first launch.

> **Note:** The build folder will be ~1-2 GB due to PyTorch (used by Whisper).
> The API key is saved in a `.env` file next to the exe after first entry.

## Requirements

| Dependency | Purpose |
|---|---|
| flask | Web server |
| yt-dlp | Download video audio |
| openai-whisper | Local speech transcription |
| python-pptx | Build PowerPoint files |
| anthropic | Claude AI summarization |
| ffmpeg | Audio conversion (external binary) |

## Environment

Set your Anthropic API key before running:
```bash
set ANTHROPIC_API_KEY=your-key-here   # Windows
export ANTHROPIC_API_KEY=your-key-here  # Mac/Linux
```
Or just run the exe — it will prompt you on first launch.

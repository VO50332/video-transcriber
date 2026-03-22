@echo off
echo ============================================
echo  Video Transcriber - Build EXE
echo ============================================
echo.

:: Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found. Install from https://python.org
    pause
    exit /b 1
)

:: Install/upgrade dependencies
echo [1/3] Installing dependencies...
python -m pip install --upgrade flask yt-dlp openai-whisper python-pptx anthropic pyinstaller
if errorlevel 1 (
    echo ERROR: Failed to install dependencies.
    pause
    exit /b 1
)

:: Download ffmpeg if not present
echo.
echo [2/3] Checking ffmpeg...
where ffmpeg >nul 2>&1
if errorlevel 1 (
    echo ffmpeg not found in PATH.
    echo Please download ffmpeg from https://www.gyan.dev/ffmpeg/builds/
    echo Extract ffmpeg.exe to this folder or add it to PATH, then re-run this script.
    echo.
    pause
    exit /b 1
) else (
    echo ffmpeg found OK.
)

:: Build exe
echo.
echo [3/3] Building EXE with PyInstaller (this takes 5-10 minutes)...
python -m PyInstaller video_transcriber.spec --clean --noconfirm
if errorlevel 1 (
    echo ERROR: Build failed.
    pause
    exit /b 1
)

echo.
echo ============================================
echo  BUILD COMPLETE!
echo  Your app is in: dist\VideoTranscriber\
echo  Send the entire VideoTranscriber folder.
echo  The other computer runs: VideoTranscriber.exe
echo ============================================
pause

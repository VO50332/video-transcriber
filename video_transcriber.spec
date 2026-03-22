# -*- mode: python ; coding: utf-8 -*-
# PyInstaller spec file for Video Transcriber

import sys
from pathlib import Path

block_cipher = None

# Collect all whisper assets (mel filters, multilingual.tiktoken, etc.)
from PyInstaller.utils.hooks import collect_data_files, collect_submodules

whisper_datas = collect_data_files('whisper')
yt_dlp_datas = collect_data_files('yt_dlp')

a = Analysis(
    ['launcher.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('templates', 'templates'),   # HTML templates
        *whisper_datas,
        *yt_dlp_datas,
    ],
    hiddenimports=[
        # Flask / Werkzeug
        'flask', 'werkzeug', 'werkzeug.utils', 'jinja2',
        # Whisper & torch
        'whisper', 'whisper.audio', 'whisper.model', 'whisper.transcribe',
        'whisper.tokenizer', 'whisper.utils',
        'torch', 'torch.nn', 'torch.nn.functional',
        'torchaudio',
        # yt-dlp
        'yt_dlp', 'yt_dlp.postprocessor',
        # Anthropic
        'anthropic', 'httpx', 'httpcore',
        # python-pptx
        'pptx', 'pptx.util', 'pptx.dml.color', 'pptx.enum.text',
        # stdlib extras
        'tkinter', 'tkinter.simpledialog', 'tkinter.messagebox',
        'email.mime.multipart', 'email.mime.text',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['matplotlib', 'PIL', 'cv2', 'sklearn', 'pandas', 'numpy.distutils'],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='VideoTranscriber',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True,   # show console so user can see progress/errors
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='VideoTranscriber',
)

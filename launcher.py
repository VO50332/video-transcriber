"""
Launcher entry point for the packaged .exe.
Opens the browser automatically and starts the Flask app.
"""
import sys
import os
import threading
import webbrowser
import time

# When running as a PyInstaller bundle, set the base path
if getattr(sys, 'frozen', False):
    BASE_DIR = sys._MEIPASS
    # Also set working dir so outputs/uploads are next to the exe
    os.chdir(os.path.dirname(sys.executable))
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Check for API key
if not os.environ.get("ANTHROPIC_API_KEY"):
    import tkinter as tk
    from tkinter import simpledialog, messagebox

    root = tk.Tk()
    root.withdraw()

    key = simpledialog.askstring(
        "API Key Required",
        "Enter your Anthropic API key:\n(Get one at https://console.anthropic.com)",
        show="*"
    )

    if not key or not key.strip():
        messagebox.showerror("Error", "No API key provided. Exiting.")
        sys.exit(1)

    os.environ["ANTHROPIC_API_KEY"] = key.strip()

    # Save key to .env file next to exe for future runs
    env_path = os.path.join(os.path.dirname(sys.executable if getattr(sys, 'frozen', False) else __file__), ".env")
    with open(env_path, "w") as f:
        f.write(f"ANTHROPIC_API_KEY={key.strip()}\n")

    root.destroy()
else:
    # Try loading from .env file if env var not set by shell
    env_path = os.path.join(os.path.dirname(sys.executable if getattr(sys, 'frozen', False) else __file__), ".env")
    if not os.environ.get("ANTHROPIC_API_KEY") and os.path.exists(env_path):
        with open(env_path) as f:
            for line in f:
                line = line.strip()
                if line.startswith("ANTHROPIC_API_KEY="):
                    os.environ["ANTHROPIC_API_KEY"] = line.split("=", 1)[1]
                    break


def open_browser():
    time.sleep(2)
    webbrowser.open("http://localhost:5000")


threading.Thread(target=open_browser, daemon=True).start()

# Import and run the Flask app
from app import app
app.run(debug=False, host="0.0.0.0", port=5000)

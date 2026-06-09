# 🔥 Digital Whip

A fun desktop overlay that turns your mouse cursor into a physics-based whip. The whip follows your cursor anywhere on screen, works on top of all your apps, and can crack to trigger keyboard actions.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## ✨ Features

- **Transparent overlay** - Works on top of ALL windows. Use it on any app, browser, or your desktop.
- **Realistic physics** - The whip follows your cursor with verlet rope physics (gravity, damping, momentum).
- **Crack to trigger Enter** - Quickly flick your mouse to crack the whip and fire an Enter key press.
- **Right-click beat** - Right click anywhere to make the whip lash out toward that point.
- **Detailed design** - Braided leather look, frayed cracker tip, wrapped handle, and a gold pommel.
- **Click-through** - The overlay never blocks your clicks. Keep using everything underneath.

## 📋 Requirements

- Windows
- Python 3.8 or higher

Python packages (see `requirements.txt`):
- `pygame`
- `pyautogui`
- `pywin32`

## 🚀 Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/sevxnvoid/digital-whip.git
   cd digital-whip
   ```

2. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## ▶️ Usage

Run the app directly:
```bash
python digital_whip.py
```

Or just double-click `run_whip.bat` (it installs dependencies and launches the whip).

## 🎮 Controls

| Action | What it does |
|--------|--------------|
| Move mouse | Control the whip |
| Quick flick | Crack the whip (triggers Enter key) |
| Right click | Beat / lash the whip toward the cursor |
| Ctrl + Q | Quit |

## 🛠️ How It Works

The whip is built from a chain of segments simulated with verlet integration. The first segment is locked to your mouse position while the rest follow with rope constraints, gravity, and damping. When the tip's velocity crosses a threshold (a "crack"), an Enter key press is sent using `pyautogui`. The window itself is a fullscreen, layered, click-through overlay created with `pywin32` so it floats above everything without blocking input.

## 👤 Author

**sevxn**
- GitHub: [@sevxnvoid](https://github.com/sevxnvoid)
- Repository: [digital-whip](https://github.com/sevxnvoid/digital-whip)

## 📄 License

This project is licensed under the MIT License - see below.

```
MIT License

Copyright (c) 2026 sevxn

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

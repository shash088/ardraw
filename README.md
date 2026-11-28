# ARDraw

A small Python project where you draw in the air with your index finger. It uses your webcam, OpenCV and MediaPipe for hand tracking.

![Python](https://img.shields.io/badge/python-3.9--3.11-blue)
![OpenCV](https://img.shields.io/badge/opencv-green)
![MediaPipe](https://img.shields.io/badge/mediapipe-orange)

## Features

- Draws with your index finger in real time
- Open palm stops the drawing
- Pinch thumb and index finger to change color (6 colors)
- Eraser mode
- Save the drawing as a PNG
- Camera is mirrored so it feels natural

## How to use

Hold up your hand in front of the webcam and point with your index finger. Whatever you trace in the air gets drawn on the screen. To stop drawing, open your whole hand (all four fingers up). To change color, touch your thumb and index finger together. Every pinch switches to the next color.

Keyboard shortcuts (click the video window first so it gets the keys):

- `C` clears the drawing
- `E` turns the eraser on or off
- `S` saves the drawing in the `drawings` folder
- `Q` quits the app

## Setup (Windows)

You need Python 3.9 to 3.11 and a webcam.

**1. Get the code**

Option A: clone with Git. This creates an `ardraw` folder in whatever folder your terminal is currently in.

```cmd
git clone https://github.com/shash088/ardraw.git
cd ardraw
```

Option B: download the ZIP from https://github.com/shash088/ardraw (Code > Download ZIP), extract it, then go to the extracted folder with `cd` and the full path. For example, if it's in Downloads:

```cmd
cd C:\Users\YourName\Downloads\ardraw-main
```

Replace `YourName` with your Windows username. The folder name may be `ardraw-main` after extracting.

Shortcut: open the extracted folder in File Explorer, click the address bar, type `cmd` and press Enter. The terminal opens in that folder, so you don't need `cd`.

Make sure the terminal is inside the folder that contains `app.py` before going further.

**2. Check Python**

```cmd
python --version
```

**3. Create and activate a virtual environment**

```cmd
python -m venv _venv
_venv\Scripts\activate
```

You should see `(_venv)` at the start of the line.

**4. Install the libraries**

```cmd
pip install opencv-python mediapipe numpy
```

**5. Run it**

```cmd
python app.py
```

Click on the video window after it opens, otherwise the keyboard keys won't work.

## Common errors

**`'python' is not recognized`**

Python isn't installed or isn't in PATH. Install it from python.org and tick "Add Python to PATH" in the installer. Then reopen CMD.

**`'pip' is not recognized`**

Use this instead:

```cmd
python -m pip install opencv-python mediapipe numpy
```

**`ModuleNotFoundError: No module named 'cv2'` (or mediapipe / numpy)**

Either the libraries aren't installed or the venv isn't activated. Activate it and install again:

```cmd
_venv\Scripts\activate
pip install opencv-python mediapipe numpy
```

**`python: can't open file 'app.py'`**

Your terminal is in the wrong folder. Use `cd` to go to the folder that contains `app.py`, then run it again.

**`module 'mediapipe' has no attribute 'solutions'`**

Your MediaPipe version is too new. Install an older one:

```cmd
pip install mediapipe==0.10.14
```

**`Could not find a version that satisfies the requirement mediapipe`**

Your Python version is probably too new (3.12 or 3.13). Install Python 3.11 and create the venv again.

**NumPy 2.x error (`A module compiled using NumPy 1.x cannot run in NumPy 2.x`)**

```cmd
pip install "numpy<2"
```

**`ERROR: Camera could not be opened`**

- Close Zoom, Teams, or anything else using the webcam
- Try camera index 1 in `app.py`:

```diff
- camera = cv2.VideoCapture(0)
+ camera = cv2.VideoCapture(1)
```

- Check Windows camera permissions in Settings > Privacy > Camera

**`Camera frame error.`**

The camera got disconnected or another app took it. Close everything, reconnect, run again.

**Keys don't work**

Click on the video window first. It needs focus.

**Hand not detected**

Use better lighting, keep your hand about 40 to 80 cm from the camera, and try a plain background.

**Drawing starts or stops by itself**

Keep your other fingers folded while drawing and don't pinch, since pinch changes the color.

**Laggy**

Lower the resolution in `app.py`:

```diff
- camera.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
- camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
+ camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
+ camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
```

Also change `DrawingBoard(1280, 720)` to `DrawingBoard(640, 480)`.

**Saved image has a black background**

In `drawing.py`, the save function drops the transparency. Change it to:

```diff
- bgr = cv2.cvtColor(self.layer, cv2.COLOR_BGRA2BGR)
- cv2.imwrite(filename, bgr)
+ cv2.imwrite(filename, self.layer)
```

**Eraser turns off after changing color**

Picking a color switches the eraser off. Press `E` again.

**PowerShell says "running scripts is disabled"**

Use CMD instead, or run this once in PowerShell:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

## Project structure

```
app.py            main file
hand_tracking.py  hand detection and gestures
drawing.py        drawing layer
ui.py             side panel and colors
drawings/         saved images
```

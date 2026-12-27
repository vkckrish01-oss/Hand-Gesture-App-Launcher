# Hand Gesture App Launcher

A Windows webcam demo that opens Calculator after a sustained two-finger gesture.

[View the starter example](launcher.py)

## Try it

```
py -3.11 -m venv .venv
.venv\Scripts\python -m pip install mediapipe==0.10.21 opencv-contrib-python==4.11.0.86
.venv\Scripts\python launcher.py
```

Windows with Python 3.11 and a webcam required. Hold your hand upright with index and middle fingers raised and the other two folded for 1.5 seconds. Calculator opens once per run. Press Q in the preview to stop. Frames are processed locally. The simple finger rule may misread tilted hands. Webcam operation has not been tested on Windows.

## Practice task

Add a visible countdown before launching Calculator.

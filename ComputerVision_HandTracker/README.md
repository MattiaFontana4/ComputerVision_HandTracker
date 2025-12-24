# ComputerVision_HandTracker

A Python application that uses MediaPipe Hand Landmarker and OpenCV to detect and visualize hand landmarks from a webcam stream.

## Features
- Detects up to two hands using MediaPipe Hand Landmarker in video mode.
- Draws green circles for each landmark and blue lines for key connections.
- Displays results in a resizable OpenCV window.

## Prerequisites
- Python 3.10+
- OpenCV (`opencv-python`)
- MediaPipe (`mediapipe`)
- A webcam
- MediaPipe Hand Landmarker model file at `C:/AI_Models/hand_landmarker.task`

## Installation
Download the MediaPipe Hand Landmarker model (`hand_landmarker.task`) from the official MediaPipe release and place it at:

## Usage
Run the script: python ComputerVision_HandTracker.py

Controls:
- Press `q` to quit.

## Configuration
- Model path is set via the `model_path` variable:
- Update the path if your model is stored elsewhere.

- The OpenCV window name is `"Hand Tracker"` and uses `cv.WINDOW_KEEPRATIO`.

## Implementation Notes
- MediaPipe is configured with:
  - `num_hands=2`
  - `RunningMode.VIDEO` with timestamps based on `time.time()`.
- Landmarks are drawn by mapping normalized coordinates to image pixels using the frame width and height.
- Landmark connections (`cables`) define a simple hand skeleton:

## Troubleshooting
- "Cannot open camera": Ensure your webcam is connected and accessible.
- "Can't receive frame (stream end?)": The capture stream ended; try restarting.
- No landmarks drawn: Verify the model file exists at the configured path and there is sufficient lighting.

## License
This project uses MediaPipe and OpenCV; consult their respective licenses when distributing applications that include these dependencies.





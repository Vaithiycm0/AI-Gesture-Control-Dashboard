# AI-Based Hand Gesture Computer Control System

## Abstract
This project implements a robust, real-time hand gesture recognition system designed to control various computer functions. Leveraging advanced computer vision and machine learning techniques via MediaPipe and OpenCV, the system translates specific hand landmarks and finger gestures into actionable system commands like mouse movement, clicking, scrolling, media control, and brightness/volume adjustments. The user interface is built with CustomTkinter, offering a modern, dark-themed dashboard to monitor system performance, active modes, and camera feed.

## Modules

### `main.py`
The primary entry point. Initializes the GUI and manages the main application loop, bridging the video feed, gesture analysis, and system control logic.

### `gui.py`
Provides a modern dashboard built with CustomTkinter. Features include a live webcam feed, real-time action status, FPS counter, and configurable confidence thresholds.

### `hand_tracking.py`
A wrapper around the MediaPipe Hands solution. Detects hands in the video frame, extracts 21 key landmarks, and provides utility functions to determine which fingers are up and calculate distances between specific points.

### `gesture_controller.py`
The core logic engine. Maps detected hand gestures to system actions using PyAutoGUI for mouse/keyboard simulation, `screen_brightness_control` for display adjustments, and `pycaw` for Windows audio control.

### `utils.py`
Contains mathematical and utility functions, including frame rate (FPS) calculation and Arduino-like value mapping.

## Installation

1. Clone or download this repository.
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   python main.py
   ```

## Controls / Gestures
- **Move Cursor**: Index finger up.
- **Left Click**: Index and middle fingers up and close to each other.
- **Right Click**: Index, middle, and ring fingers up.
- **Volume Control**: Thumb and index fingers up (adjust distance).
- **Brightness Control**: Thumb and middle fingers up (adjust distance).
- **Media Pause/Play**: Open palm.
- **Next Slide / Right Arrow**: Victory sign (index and middle up, apart).
- **Screenshot**: Four fingers up (index, middle, ring, pinky).
- **Exit Application**: Thumb and pinky up.

## Dependencies
- OpenCV
- MediaPipe
- PyAutoGUI
- CustomTkinter
- Screen Brightness Control
- Pycaw (Comtypes)
- NumPy

# ✋ Hand Gesture Controller

**Hand Gesture Controller** is a Python-based computer vision project that allows users to control their Windows computer using real-time hand gestures through a webcam.

Built with OpenCV and MediaPipe, this project detects hand landmarks and translates specific gestures into mouse and system volume controls.

## 🎯 Features

- **Real-time Hand Detection** — Detects hands using 21 hand landmarks with MediaPipe.
- **Mouse Control** — Moves the cursor using real-time hand movements.
- **Left Click** — Executes left-click actions using gesture selection and confirmation.
- **Right Click** — Executes right-click actions using gesture selection and confirmation.
- **Double Click** — Performs double-click actions using hand gestures.
- **Volume Control** — Adjusts Windows master volume based on the distance between the thumb and index finger.
- **Scroll Control** — Scrolls up and down using specific finger combinations.
- **Gesture Selection System** — Uses distinct gestures to select control modes and execute actions.
- **FPS Monitoring** — Displays real-time application performance.
- **Error Handling** — Handles unexpected errors during application execution.
- **Camera Cleanup** — Releases camera resources and closes OpenCV windows when the application exits.

## 📸 Screenshots

![Hand Detection](assets/cursor-control.png)

## 🛠️ Technologies

**Programming Language**
- Python 3.12+

**Libraries & Frameworks**
- OpenCV — Image processing and webcam handling.
- MediaPipe — Real-time hand detection and landmark tracking.
- NumPy — Numerical operations and distance calculations.
- PyAutoGUI — Mouse and keyboard automation.
- Autopy — Low-level mouse and screen interaction.
- pycaw — Windows system volume control.
- Comtypes — Windows COM interface support.

## 💻 Requirements

- Windows 10 or 11
- Python 3.12 or newer
- Webcam
- Working internet connection for initial dependency installation

## 📦 Installation

**1. Clone this repository:**

```bash
git clone https://github.com/rzzky18/hand-gesture-controller.git
cd hand-gesture-controller
```

**2. Create a virtual environment:**

```bash
python -m venv .venv
```

**3. Activate the virtual environment:**

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

For Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

**4. Install dependencies:**

```bash
python -m pip install -r requirements.txt
```

## ▶️ How to Run

Make sure your virtual environment is activated, then run:

```bash
python main.py
```

Make sure your webcam is connected and your hand is clearly visible to the camera.

**Controls:**
- Use hand gestures to control the mouse, scrolling, and system volume.
- Follow the gesture patterns documented in this README.
- Press **Q** to close the application.

## 🖐️ Gesture Controls

| Gesture | Action |
|---|---|
| Index finger | Scroll up |
| Index and middle fingers | Scroll down |
| Thumb and index finger | Volume control |
| Open hand | Cursor movement |
| Specific finger combinations | Select click mode |
| Confirmation gesture | Execute left or right click |
| Specific finger combination | Double click |
| Closed fist | Reset gesture selection |

**Gesture Interaction Flow:**

1. Make a fist to enable gesture selection.
2. Perform a specific finger combination to select a control mode.
3. Perform the required confirmation gesture for click actions.
4. Open your hand to return to cursor mode.
5. Make a fist again to select another control mode.

*Note: Gesture recognition depends on hand orientation, handedness detection, and camera positioning. Gesture combinations must match the implemented recognition logic.*

## ⚙️ Configuration

The camera and hand detection settings can be customized in `main.py`.

```python
CAMERA_INDEX = 0
CAMERA_WIDTH = 640
CAMERA_HEIGHT = 480

MAX_HANDS = 1
DETECTION_CONFIDENCE = 0.7
TRACKING_CONFIDENCE = 0.7
```

**Configuration options:**

| Parameter | Description |
|---|---|
| `CAMERA_INDEX` | Selects the webcam device |
| `CAMERA_WIDTH` | Sets the camera frame width |
| `CAMERA_HEIGHT` | Sets the camera frame height |
| `MAX_HANDS` | Maximum number of hands detected |
| `DETECTION_CONFIDENCE` | Minimum confidence for hand detection |
| `TRACKING_CONFIDENCE` | Minimum confidence for hand tracking |

## 🧪 Testing

Testing results and performance evaluation are documented in [TESTING.md](TESTING.md).

## 📄 License

This project is licensed under the [Apache License 2.0](LICENSE).

## 👨‍💻 Author

**Rizky**

- GitHub: [@rzzky18](https://github.com/rzzky18)

---

*Control your computer with just your hands!* ✋
# ✋ Hand Gesture Controller

**Hand Gesture Controller** is a Python-based computer vision project that allows users to control their Windows computer using real-time hand gestures through a webcam.

Built with OpenCV and MediaPipe, this project detects hand landmarks and translates specific gestures into mouse and system volume controls.

## 🎯 Features

- **Real-time Hand Detection** — Detects hands using 21 hand landmarks.
- **Mouse Control** — Move the cursor using hand movements.
- **Left Click** — Trigger left mouse clicks using hand gestures.
- **Right Click** — Trigger right mouse clicks using hand gestures.
- **Double Click** — Execute double-click actions.
- **Volume Control** — Adjust Windows master volume using the distance between the thumb and index finger.
- **Scroll Control** — Scroll up and down using specific finger gestures.
- **Camera Cleanup** — Releases camera resources and closes OpenCV windows when the application exits.

## 📸 Screenshots

![Hand Detection](assets/cursor-control.png)

## 🛠️ Technologies

- Python 3.12
- OpenCV
- MediaPipe
- NumPy
- PyAutoGUI
- Autopy
- PyCAW
- Comtypes

## 💻 Requirements

- Windows operating system
- Python 3.12
- Webcam
- Working internet connection for initial dependency installation

## 📦 Installation

Clone this repository:

```bash
git clone https://github.com/rzzky18/hand-gesture-controller.git
cd hand-gesture-controller
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## ▶️ How to Run

Run the application:

```bash
python main.py
```

Make sure your webcam is connected and that your hand is clearly visible.

Press **Q** to close the application.

## 🖐️ Gesture Controls

| Gesture                         | Action                                    |
| ------------------------------- | ----------------------------------------- |
| Index finger gesture            | Scroll up                                 |
| Index and middle finger gesture | Scroll down                               |
| Thumb and index finger          | Volume control                            |
| Open hand                       | Cursor movement                           |
| Specific finger combinations    | Left click, right click, and double click |

*Note: Gesture recognition depends on hand orientation and the camera's view.*

## ⚙️ Configuration

The camera resolution and hand detection settings can be adjusted in `main.py`.

```python
CAMERA_INDEX = 0
CAMERA_WIDTH = 640
CAMERA_HEIGHT = 480

MAX_HANDS = 1
DETECTION_CONFIDENCE = 0.7
TRACKING_CONFIDENCE = 0.7
```

## 📄 License

This project is licensed under the [Apache License 2.0](LICENSE).

## 👨‍💻 Author

**Rizky**

- GitHub: [@rzzky18](https://github.com/rzzky18)

---

*Control your computer with just your hands!* ✋

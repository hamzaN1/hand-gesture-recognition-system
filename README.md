# 🖐️ AI Hand Gesture Controller

Control your computer using hand gestures detected through your webcam — no extra hardware needed. Built with MediaPipe and OpenCV.

---

## ✨ Features

| Gesture | Action |
|---|---|
| ☝️ Index + Middle finger | 📸 Take a screenshot |
| ☝️ Index finger only | 🔊 Volume Up |
| 💍 Ring finger only | 🔉 Volume Down |

---

## 🛠️ Tech Stack

- **[MediaPipe](https://mediapipe.dev/)** — Real-time hand landmark detection
- **[OpenCV](https://opencv.org/)** — Webcam capture and frame rendering
- **[PyAutoGUI](https://pyautogui.readthedocs.io/)** — Keyboard and screenshot automation

---

## 📋 Requirements

- Python 3.8+
- A webcam

---

## 🚀 Getting Started

**1. Clone the repository**
```bash
git clone https://github.com/hamzaN1/hand-gesture-recognition-system.git
cd hand-gesture-recognition-system
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Run the app**
```bash
python main.py
```

Your webcam will open. Show gestures in front of the camera to trigger actions. Press **`Q`** to quit.

---

## 🤚 Gesture Guide

<table>
  <tr>
    <th>Gesture</th>
    <th>Fingers Up</th>
    <th>Action</th>
    <th>Cooldown</th>
  </tr>
  <tr>
    <td>✌️ Peace sign</td>
    <td>Index + Middle</td>
    <td>Screenshot saved as <code>screenshot_[timestamp].png</code></td>
    <td>2 seconds</td>
  </tr>
  <tr>
    <td>☝️ Point up</td>
    <td>Index only</td>
    <td>Volume Up</td>
    <td>0.4 seconds</td>
  </tr>
  <tr>
    <td>💍 Ring finger</td>
    <td>Ring only</td>
    <td>Volume Down</td>
    <td>0.4 seconds</td>
  </tr>
</table>

---

## 📁 Project Structure

```
.
├── main.py            # Main application
├── requirements.txt   # Python dependencies
└── README.md
```

---

## ⚙️ How It Works

1. The webcam captures a live video feed.
2. Each frame is processed by **MediaPipe** to detect hand landmarks (21 key points per hand).
3. Finger states (up/down) are determined by comparing landmark positions.
4. Matching a gesture pattern triggers a **PyAutoGUI** action (volume key press or screenshot).
5. The display is mirrored for a natural feel, while tracking happens on the original frame for accuracy.

---

## 🔧 Configuration

You can tweak these values at the top of `main.py`:

```python
screenshot_cooldown = 2    # Seconds between screenshots
volume_cooldown = 0.4      # Seconds between volume key presses

# MediaPipe confidence thresholds
min_detection_confidence = 0.7
min_tracking_confidence = 0.7
```

---

## 📦 Dependencies

See [`requirements.txt`](requirements.txt) for the full list. Key packages:

- `mediapipe==0.10.9`
- `opencv-python==4.13.0.92`
- `pyautogui==0.9.54`
- `numpy==2.2.6`

---

## 📝 License

This project is open source. Feel free to fork, modify, and build on it!

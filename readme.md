## Screen Distance for Windows

Screen Distance for Windows is a lightweight desktop app built with **Python** and **OpenCV** that brings the idea of Apple’s Screen Distance feature from iOS to Windows PCs.

Inspired by the feature introduced in iOS 17, this app helps you maintain a healthy distance from your screen by monitoring how close your face is to your webcam. If you sit too close for a sustained period, it triggers a fullscreen warning to remind you to move back.

---

## Why This Exists

Apple introduced Screen Distance on devices like the iPhone and iPad to help reduce digital eye strain and encourage healthier viewing habits.

Windows doesn’t have this feature built in.

Screen Distance for Windows brings a similar concept to laptops and desktops using your existing webcam, no special hardware required.

---

## Features

* Real-time face detection using your webcam
* Distance estimation based on detected face width
* Automatic fullscreen warning when you are too close

---

## How It Works

The app uses a Haar Cascade classifier from OpenCV to detect your face in real time.

It estimates the distance between your face and the camera using this formula:

```
Distance = (Real Face Width × Focal Length) / Detected Face Width
```

If the estimated distance drops below a defined threshold and stays there for a few seconds, a fullscreen white warning screen appears to encourage you to sit back.

---

## Requirements

* Python 3.x
* OpenCV
* NumPy
* A working webcam
* A `warning.png` image file in the same directory

Install dependencies:

```
pip install opencv-python numpy
```

---

## Usage

1. Download or clone this GitHub repository.
2. Make sure you have Python installed.
3. Install the required dependencies:

```
pip install opencv-python numpy
```

4. Run the script:

```
python main.py
```

That’s it. The app will start using your webcam to monitor screen distance.

---

## Configuration

You can adjust these values in the script:

* `REAL_FACE_WIDTH` → Estimated average face width (in cm)
* `FOCAL_LENGTH` → Camera focal length constant
* `ALERT_THRESHOLD` → Minimum allowed distance before triggering the alert

These values can be tuned depending on your webcam and preferred viewing distance.

---

### Custom Warning Design

If you would like to change the warning message or design, simply replace the `warning.png` file in the project folder with your own image.

You can customize it however you like — text, colors, icons, branding — just keep the filename as `warning.png` (or update the filename inside the script).

## Notes

* Distance estimation is approximate and depends on camera calibration.
* Lighting conditions can affect detection accuracy.
* This is just an experimental project.

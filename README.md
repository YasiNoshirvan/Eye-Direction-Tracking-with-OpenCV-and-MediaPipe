<div align="center">

# 👁️ Eye Direction Detection with OpenCV & MediaPipe

**Two small computer vision demos: pupil localization in a photo and approximate eye-direction detection in a video.**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-Image%20Processing-5C3EE8?logo=opencv&logoColor=white)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Face%20Mesh-0097A7)

</div>

## 📌 About the project

This educational project uses **OpenCV**, **cvzone**, and **MediaPipe Face Mesh** to locate the left-eye region and estimate the position of a dark pupil candidate using thresholding and contours.

It contains **two separate scripts with different input files**:

| Demo | Python file | Input data | What it shows |
| --- | --- | --- | --- |
| 📸 **image** | `eye_tracking_image.py` | `face_hd.jpg` | Detects the face and left-eye landmarks, then marks an estimated pupil position. |
| 🎬 **Video** | `eye_tracking_videos.py` | `eye_tracking.mp4` | Processes the video frame by frame and labels approximate eye direction as **Left**, **Center**, or **Right**. |

**The image file is only the input of the image script; the MP4 is only the input of the video script.** They are not interchangeable.


## ✨ Features

- 👤 Face detection with `cvzone`.
- 👁️ Left-eye landmark extraction using MediaPipe Face Mesh.
- 🔍 Eye region cropping and grayscale preprocessing.
- 🎯 Thresholding and contour-based pupil candidate localization.
- ↔️ Approximate **Left / Center / Right** labels in the video demo.
- 💾 Saving processed example frames for GitHub documentation.

## 🔎 How it works

```text
Image (face_hd.jpg) OR Video (eye_tracking.mp4)
                    ↓
         Face Detection + Face Mesh
                    ↓
            Left Eye Landmarks
                    ↓
             Eye Region (ROI)
                    ↓
       Grayscale + Binary Threshold
                    ↓
           Contour-Based Detection
                    ↓
      Pupil marker / Direction label
```

This uses basic image processing rather than a trained gaze-estimation model.

## 🚀 Installation & usage

**1. Clone the repository:**

```bash
git clone https://github.com/YasiNoshirvan/Eye-Direction-Detection-with-OpenCV-and-MediaPipe.git
cd Eye-Direction-Detection-with-OpenCV-and-MediaPipe
```

**2. Install dependencies** in your selected Python environment:

```bash
python -m pip install -r requirements.txt
```

**3. Run the still-image demo:**

```bash
python eye_tracking_image.py
```

The input is **`face_hd.jpg`**, and the window shows the processed photo. The script saves its displayed result to `examples/image_output.jpg`.

**4. Run the video demo:**

```bash
python eye_tracking_videos.py
```

The input is **`eye_tracking.mp4`**. During playback, press **S** to capture an annotated output frame or **Q** to quit.

> **VS Code tip:** Select the Python interpreter where OpenCV, `cvzone`, and MediaPipe are installed. Otherwise, `import cv2` may fail even when OpenCV is installed in another environment.

## ⚙️ Main settings

| Setting | Value | Purpose |
| --- | --- | --- |
| `LEFT_EYE` | 16 facial landmark indices | Selects the left eye |
| Grayscale threshold | `40` | Highlights darker pixels in the eye ROI |
| Direction offset | `5` pixels | Defines a small center region in the video demo |
| `maxFaces` | `1` | Processes up to one face |

These are experimental values; results can change with lighting, eye size and camera angle.

## ⚠️ Limitations

- The detector considers **only the left eye**.
- The largest dark contour is **not always the pupil**; eyelashes, shadows, and blinking may affect the result.
- The direction labels are **rough estimates relative to the cropped eye region**; they are not calibrated gaze measurements.
- No accuracy benchmark or person-independent evaluation is included.

## 🛠️ Tech stack

`Python` · `OpenCV` · `NumPy` · `cvzone` · `MediaPipe`

---

<div align="center"><sub>Created as a hands-on computer vision and image processing learning project.</sub></div>


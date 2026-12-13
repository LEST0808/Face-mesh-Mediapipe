# 🧑‍💻 Face Mesh Detection with MediaPipe
 
<p align="center">
<img src="resources/annotated_image.png" width="600">
</p>
<!-- TODO: replace with your annotated photo (the annotated_image.png output). Optional: add a GIF of the annotated video. -->
 
> **Computer Vision · MediaPipe · OpenCV · Python**
 
---
 
## 📌 Overview
 
A Python script that detects a face in an **image or a video** and draws the full face mesh, including the contours and irises, on top of it.
 
The script checks the input file automatically. If it contains a single frame, it is treated as an image. Otherwise, it is processed as a video, frame by frame.
 
---
 
## ✨ Features
 
- Automatic **image / video detection** from the frame count
- **Face mesh** tessellation, contours and iris landmarks drawn on every frame
- Iris refinement enabled (`refine_landmarks=True`)
- Frames resized to **70%** before processing to reduce the workload
- Saves the result as `annotated_image.png` or `annotated_video.avi`
- Press **`q`** to stop while a video is playing
 
---
 
## 🛠️ How It Works
 
1. **Open the input** with OpenCV and read the frame count to decide between image and video mode.
2. **Resize** each frame to 70% of its original size.
3. **Convert** the frame from BGR to RGB, as MediaPipe expects.
4. **Run MediaPipe Face Mesh** to get the face landmarks. Image mode uses `static_image_mode=True`, so detection runs on every image. Video mode uses tracking between frames.
5. **Draw** three layers on the frame: tessellation, contours, and irises.
6. **Display and save** the annotated frame. A video is written frame by frame to an `.avi` file.
 
### Main Settings
 
| Setting | Value |
|---|---|
| Max faces | 1 |
| Refine landmarks (iris) | On |
| Min detection confidence | 0.5 |
| Min tracking confidence | 0.5 |
| Frame scale | 70% |
 
---
 
## 📊 Results
 
<!-- TODO: run the script on your video with the timer added, then fill in the real numbers. Delete this section if you do not measure it. -->
 
| Item | Value |
|---|---|
| Test input | `<your video name and resolution>` |
| Hardware | `<your laptop CPU>` (CPU only) |
| Average processing speed | `<X>` FPS |
 
---
 
## 🚀 Usage
 
**Requirements:** Python 3.9 to 3.12
 
```bash
pip install -r requirements.txt
```
 
`requirements.txt` pins `mediapipe==0.10.21` and `numpy<2`. Newer MediaPipe versions removed the `mp.solutions` API this script uses, so please do not upgrade.
 
1. Put your image or video in the same folder as `face_mesh.py`.
2. Set `INPUT_FILE` at the top of `face_mesh.py`.
3. Run:
 
```bash
python face_mesh.py
```
 
The annotated result is saved next to the script.
 
---
 
## ⚠️ Limitations
 
- Detects **one face** at a time (`max_num_faces=1`)
- Uses MediaPipe's legacy `solutions` API, which is why the version is pinned
- Accuracy depends on lighting, face angle and image quality
 
---
 
## 🧰 Main Technologies
 
`Python` `MediaPipe` `OpenCV` `Computer Vision`
 
---
 
## 📁 Files
 
| File | Description |
|---|---|
| `face_mesh.py` | Main script |
| `requirements.txt` | Pinned dependencies |
| `resources/` | Example input and annotated output |
 
---
 
## 📝 Notes
 
This project uses MediaPipe's pre-trained Face Mesh model. My part was building the pipeline around it: input handling, preprocessing, drawing, and saving the output.
 

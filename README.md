# Object-Detection-and-Tracking-

# Object Detection and Tracking

A real-time object detection and tracking system that uses the YOLOv8 model to find objects in live webcam video, draw boxes around them, and track each object with its own ID number while it moves.

## Features

- Detects 80 object types (person, car, chair, mobile phone, book, bottle, and more)
- Draws a green bounding box around every detected object
- Shows a label with the object name and confidence, for example `ID 1 person 0.92`
- Every object keeps the same tracking ID while it moves in the video
- Works live on the webcam and also on video files
- Frame is resized to 640x480 for faster detection on a normal laptop CPU

## Tools Used

- Python
- OpenCV (reading images, video frames, and drawing boxes)
- Ultralytics YOLOv8 (pre-trained object detection model, nano size)

## How It Works

1. The webcam gives video frames one by one.
2. Each frame is resized to 640x480 for speed.
3. The YOLOv8 model looks at the frame and finds all objects in it.
4. The tracker matches objects between frames, so the same object keeps the same ID.
5. A green box and label are drawn on every object, and the frame is shown live.

## How to Run

1. Install the needed libraries:

```
pip install -r requirements.txt
```

2. Run the project:

```
python main.py
```

3. The webcam window opens with live detection and tracking. Press `q` to quit.

Note: The model file `yolov8n.pt` downloads automatically on the first run, so internet is needed the first time.

## Result

Detection result on a test image — people, car, and chairs found with boxes and labels:

![Detected objects](test_detected.jpg)

## Files in This Project

- `main.py` — the final live webcam detection and tracking app
- `day15_opencv_basics.py` — OpenCV basics: image and webcam
- `day16_yolo_image.py` — YOLO detection on one image
- `day17_boxes.py` — drawing bounding boxes and labels on an image
- `day18_video_detection.py` — detection on a video file, frame by frame
- `day19_tracking.py` — tracking IDs on video
- `test.jpg` — test image
- `test_detected.jpg` — detection result image
- `video.mp4` — test video
- `requirements.txt` — the libraries needed to run the project

## What I Learned

- What computer vision is: an image is a grid of numbers, and a video is frames shown fast
- Why pre-trained models are used instead of training from zero
- How bounding boxes work: top-left corner (x1, y1) and bottom-right corner (x2, y2)
- The difference between detection (no memory) and tracking (same ID on the same object)
- How to make real-time detection faster on CPU by resizing frames

---

CodeAlpha Artificial Intelligence Internship — Task 4: Object Detection and Tracking

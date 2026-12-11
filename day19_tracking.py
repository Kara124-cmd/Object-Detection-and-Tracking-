
import cv2
from ultralytics import YOLO

model = YOLO("yolov8n.pt")
cap = cv2.VideoCapture("video.mp4")

while True:
    success, frame = cap.read()
    if not success:
        break
    results = model.track(frame, persist=True, verbose=False)
    for result in results:
        for box in result.boxes:
            if box.id is None:
                continue
            track_id = int(box.id[0])
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            class_id = int(box.cls[0])
            class_name = result.names[class_id]
            confidence = float(box.conf[0])
            label = f"ID {track_id} {class_name} {confidence:.2f}"
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
    cv2.imshow("Tracking - press q to quit", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# closing part
cap.release()
cv2.destroyAllWindows()

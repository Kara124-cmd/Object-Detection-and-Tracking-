
from ultralytics import YOLO

model = YOLO("yolov8n.pt")
results = model("test.jpg")

for result in results:
    for box in result.boxes:
        class_id = int(box.cls[0])
        class_name = result.names[class_id]
        confidence = float(box.conf[0])
        print(class_name, round(confidence, 2))
from ultralytics import YOLO
from config import TRAFFIC_MODEL

model = YOLO(TRAFFIC_MODEL)

def detect_ambulance(frame):
    results = model(frame)
    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            label = model.names[cls]
            if label in ["truck", "car"]:
                return True
    return False
from ultralytics import YOLO
import cv2
import time
import os
from datetime import datetime
from config import HELMET_MODEL
from services.database_service import insert_violation

model = YOLO(HELMET_MODEL)

SAVE_FOLDER = "static/images"

if not os.path.exists(SAVE_FOLDER):
    os.makedirs(SAVE_FOLDER)

# Instead of single time, track last saved time per bounding box
last_saved_times = {}
cooldown = 5

def detect_helmet(frame):
    global last_saved_times
    results = model(frame)

    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            conf = float(box.conf[0])

            if cls == 1 and conf > 0.6:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 2)
                cv2.putText(frame, "NO HELMET", (x1, y1-10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

                # Unique key for each box
                box_key = f"{x1}_{y1}_{x2}_{y2}"
                now = time.time()

                # Save if cooldown passed for this box
                if box_key not in last_saved_times or now - last_saved_times[box_key] > cooldown:
                    name = f"violation_{datetime.now().strftime('%Y%m%d_%H%M%S_%f')}.jpg"
                    cv2.imwrite(os.path.join(SAVE_FOLDER, name), frame)
                    insert_violation(name)
                    last_saved_times[box_key] = now

    return frame
import cv2
import numpy as np
import sounddevice as sd

from detection.ambulance_detector import detect_ambulance
from detection.siren_detector import detect_siren
from detection.helmet_detector import detect_helmet
from services.signal_service import SignalService
from config import *

# ---------------- INITIALIZATION ----------------

cap = cv2.VideoCapture(0)
signal = SignalService()

print("SMART TRAFFIC + HELMET SYSTEM STARTED...")

# Signal positions (4 roads)
positions = {
    0: (250, 180),
    1: (750, 180),
    2: (250, 450),
    3: (750, 450)
}

# ---------------- MAIN LOOP ----------------

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # ---------------- HELMET DETECTION ----------------
    frame = detect_helmet(frame)

    # ---------------- AMBULANCE VEHICLE DETECTION ----------------
    ambulance_detected = detect_ambulance(frame)

    # ---------------- SIREN DETECTION (MIC CONTROLLED) ----------------
    siren_detected = False
    mic_status = "MIC OFF"

    if ambulance_detected:
        mic_status = "MIC ON"

        audio = sd.rec(int(DURATION * SAMPLE_RATE),
                       samplerate=SAMPLE_RATE,
                       channels=1,
                       dtype='float32')
        sd.wait()

        siren_detected = detect_siren(audio.flatten(), SAMPLE_RATE)

    # Emergency only if both detected
    emergency = ambulance_detected and siren_detected

    # ---------------- SIGNAL CONTROL ----------------
    if emergency:
        signal.activate_emergency()
    else:
        signal.deactivate_emergency()

    remaining_time = signal.update()

    # ---------------- CREATE DISPLAY WINDOW ----------------
    display = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)
    display[:] = (30, 30, 30)

    # ---------------- DRAW 4 SIGNALS ----------------
    for i in range(4):
        x, y = positions[i]
        is_green = (i == signal.current_green)

        # Signal background
        cv2.rectangle(display, (x-60, y-110), (x+60, y+110), (50,50,50), -1)

        red_color = (0,0,255) if not is_green else (0,0,80)
        green_color = (0,255,0) if is_green else (0,80,0)

        # Red & Green lights
        cv2.circle(display, (x, y-40), 30, red_color, -1)
        cv2.circle(display, (x, y+40), 30, green_color, -1)

        # Road label
        cv2.putText(display, f"Road {i+1}",
                    (x-60, y-130),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (255,255,255), 2)

        # Timer on green signal
        if is_green:
            cv2.putText(display, f"{remaining_time}s",
                        (x-20, y+5),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.8,
                        (255,255,255), 2)

    # ---------------- STATUS TEXT ----------------
    if signal.ambulance_active:
        cv2.putText(display, "AMBULANCE PRIORITY ACTIVE",
                    (250, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0,255,0), 2)

    if ambulance_detected:
        cv2.putText(display, "AMBULANCE VEHICLE DETECTED",
                    (280, 90),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0,255,255), 2)

    if siren_detected:
        cv2.putText(display, "SIREN DETECTED",
                    (350, 120),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (255,0,0), 2)

    # ---------------- MIC STATUS ----------------
    mic_color = (0,255,0) if mic_status == "MIC ON" else (0,0,255)

    cv2.putText(display, mic_status,
                (430, 150),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                mic_color, 2)

    # ---------------- CAMERA PREVIEW ----------------
    small = cv2.resize(frame, (250, 180))
    display[450:630, 375:625] = small

    cv2.putText(display, "Camera View",
                (420, 445),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255,255,255), 2)

    # ---------------- SHOW WINDOW ----------------
    cv2.imshow("SMART TRAFFIC SYSTEM", display)

    if cv2.waitKey(1) & 0xFF == 27:
        break

# ---------------- CLEANUP ----------------
cap.release()
cv2.destroyAllWindows()
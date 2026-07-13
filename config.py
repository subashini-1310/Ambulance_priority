# ---------------- AUDIO ----------------
SAMPLE_RATE = 44100
DURATION = 1
SIREN_MIN_FREQ = 600
SIREN_MAX_FREQ = 1800
THRESHOLD = 0.3

# ---------------- TRAFFIC ----------------
WIDTH = 1000
HEIGHT = 650
GREEN_DURATION = 15

# ---------------- DATABASE ----------------
MONGO_URI = "mongodb://localhost:27017/"
DB_NAME = "smart_system_db"
COLLECTION_NAME = "helmet_violations"

# ---------------- MODELS ----------------
TRAFFIC_MODEL = "yolov8n.pt"
HELMET_MODEL = "yolov8n.pt"
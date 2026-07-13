from pymongo import MongoClient
from config import *
from datetime import datetime

client = MongoClient(MONGO_URI)
db = client[DB_NAME]
collection = db[COLLECTION_NAME]

def insert_violation(image_name):
    data = {
        "image_path": image_name,
        "timestamp": datetime.now()
    }
    collection.insert_one(data)
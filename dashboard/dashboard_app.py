from flask import Flask, render_template, redirect, url_for
from pymongo import MongoClient
from bson.objectid import ObjectId
from config import *
import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))


TEMPLATE_DIR = os.path.join(BASE_DIR, "dashboard", "templates")
STATIC_DIR = os.path.join(BASE_DIR, "static")

app = Flask(
    __name__,
    template_folder=TEMPLATE_DIR,
    static_folder=STATIC_DIR
)

client = MongoClient(MONGO_URI)
db = client[DB_NAME]
collection = db[COLLECTION_NAME]


@app.route("/")
def dashboard():
    violations = list(collection.find().sort("timestamp", -1))
    return render_template("dashboard.html", violations=violations)


@app.route("/delete/<id>")
def delete_violation(id):
    collection.delete_one({"_id": ObjectId(id)})
    return redirect(url_for("dashboard"))


if __name__ == "__main__":
    app.run(debug=True, port=5001)
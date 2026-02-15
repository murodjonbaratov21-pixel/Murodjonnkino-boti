import json
import os

DB_FILE = "db.json"

def load_db():
    if not os.path.exists(DB_FILE):
        return {"movies": {}, "orders": []}
    with open(DB_FILE, "r") as f:
        return json.load(f)

def save_db(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f)

def add_movie(code, file_id):
    db = load_db()
    db["movies"][code] = file_id
    save_db(db)

def get_movie(code):
    db = load_db()
    return db["movies"].get(code)

def add_order(user, text):
    db = load_db()
    db["orders"].append({"user": user, "text": text})
    save_db(db)
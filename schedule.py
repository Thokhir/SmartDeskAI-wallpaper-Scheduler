import json
import os

def load_schedule(path):
    if not os.path.exists(path):
        return []
    with open(path, "r") as f:
        return json.load(f)

def save_schedule(path, data):
    with open(path, "w") as f:
        json.dump(data, f, indent=2)

def complete_task(path, idx):
    data = load_schedule(path)
    if 0 <= idx < len(data):
        data[idx]["Status"] = "Completed"
    save_schedule(path, data)

def delete_task(path, idx):
    data = load_schedule(path)
    if 0 <= idx < len(data):
        data.pop(idx)
    save_schedule(path, data)

def delete_all_tasks(path):
    save_schedule(path, [])

import random
import re
from datetime import datetime, timedelta

def generate_task_suggestion(schedule):
    suggestions = ["Take a short walk", "Check emails", "Drink water", "Plan tomorrow"]
    now = datetime.now().strftime("%I:%M %p")
    return {"Time": now, "Task": random.choice(suggestions), "Status": "Pending"}

def parse_natural_task(text):
    match = re.match(r"(.+?) at ([0-9:apm ]+)", text)
    if match:
        task, time = match.groups()
        return task.strip().capitalize(), time.strip()
    return None, None

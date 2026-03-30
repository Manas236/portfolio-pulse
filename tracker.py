import json
import os
import datetime
from pathlib import Path

DATA_FILE = Path.home() / ".portfolio_pulse.json"

def load_data():
    if not DATA_FILE.exists():
        return {"active": None, "entries": []}
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def start_timer(project_name):
    data = load_data()
    if data["active"]:
        print(f"Error: Timer already running for project '{data['active']['project']}'. Stop it first.")
        return

    data["active"] = {
        "project": project_name,
        "start_time": datetime.datetime.now().isoformat()
    }
    save_data(data)
    print(f"Started timer for: {project_name}")

def stop_timer():
    data = load_data()
    if not data["active"]:
        print("No active timer found.")
        return

    start_time = datetime.datetime.fromisoformat(data["active"]["start_time"])
    end_time = datetime.datetime.now()
    duration = (end_time - start_time).total_seconds() / 3600

    data["entries"].append({
        "project": data["active"]["project"],
        "start": data["active"]["start_time"],
        "end": end_time.isoformat(),
        "duration_hours": round(duration, 4)
    })
    
    data["active"] = None
    save_data(data)
    print(f"Stopped timer for {data['entries'][-1]['project']}. Duration: {round(duration, 2)} hours.")

def generate_report(days=7):
    data = load_data()
    now = datetime.datetime.now()
    delta = datetime.timedelta(days=days)
    limit = now - delta

    summaries = {}
    for entry in data["entries"]:
        start = datetime.datetime.fromisoformat(entry["start"])
        if start >= limit:
            project = entry["project"]
            summaries[project] = summaries.get(project, 0) + entry["duration_hours"]

    print(f"\n--- Summary Report (Last {days} days) ---")
    if not summaries:
        print("No data found for this period.")
    for project, hours in summaries.items():
        print(f"{project:20} : {hours:.2f} hours")
    print("-" * 35)

def get_status():
    data = load_data()
    if data["active"]:
        elapsed = datetime.datetime.now() - datetime.datetime.fromisoformat(data["active"]["start_time"])
        print(f"Active project: {data['active']['project']} (Elapsed: {str(elapsed).split('.')[0]})")
    else:
        print("No active timer.")
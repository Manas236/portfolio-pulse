import argparse
import json
import os
import sys
from datetime import datetime, timedelta

DATA_FILE = os.path.expanduser("~/.portfolio_pulse.json")

def load_data():
    if not os.path.exists(DATA_FILE):
        return {"active": None, "entries": []}
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def start(project):
    data = load_data()
    if data["active"]:
        print(f"Error: Already tracking '{data['active']['project']}'. Stop it first.")
        return
    data["active"] = {"project": project, "start_time": datetime.now().isoformat()}
    save_data(data)
    print(f"Started tracking: {project}")

def stop():
    data = load_data()
    if not data["active"]:
        print("No active timer found.")
        return
    
    start_time = datetime.fromisoformat(data["active"]["start_time"])
    end_time = datetime.now()
    duration = (end_time - start_time).total_seconds() / 3600
    
    entry = {
        "project": data["active"]["project"],
        "start": start_time.isoformat(),
        "end": end_time.isoformat(),
        "hours": round(duration, 2)
    }
    data["entries"].append(entry)
    data["active"] = None
    save_data(data)
    print(f"Stopped {entry['project']}. Worked {entry['hours']:.2f} hours.")

def report(days):
    data = load_data()
    limit = datetime.now() - timedelta(days=days)
    summary = {}
    
    for entry in data["entries"]:
        if datetime.fromisoformat(entry["start"]) >= limit:
            summary[entry["project"]] = summary.get(entry["project"], 0) + entry["hours"]
            
    print(f"\n--- Report (Last {days} days) ---")
    for project, hours in summary.items():
        print(f"{project:20} : {hours:.2f} hours")

def main():
    parser = argparse.ArgumentParser(description="PortFolio-Pulse: CLI Time Tracker")
    subparsers = parser.add_subparsers(dest="command")

    start_cmd = subparsers.add_parser("start")
    start_cmd.add_argument("project")
    
    subparsers.add_parser("stop")
    
    report_cmd = subparsers.add_parser("report")
    report_cmd.add_argument("--days", type=int, default=7)

    args = parser.parse_args()

    if args.command == "start":
        start(args.project)
    elif args.command == "stop":
        stop()
    elif args.command == "report":
        report(args.days)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
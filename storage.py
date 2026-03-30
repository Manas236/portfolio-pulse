import json
import os
from datetime import datetime
from typing import List, Dict, Any, Optional

DATA_FILE = os.path.expanduser("~/.portfolio_pulse.json")

def _load_data() -> Dict[str, List[Dict[str, Any]]]:
    if not os.path.exists(DATA_FILE):
        return {"entries": []}
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return {"entries": []}

def _save_data(data: Dict[str, List[Dict[str, Any]]]) -> None:
    try:
        with open(DATA_FILE, "w") as f:
            json.dump(data, f, indent=4)
    except IOError as e:
        print(f"Error saving data: {e}")

def add_entry(project: str, start_time: str, end_time: str, duration_seconds: float) -> None:
    data = _load_data()
    entry = {
        "project": project,
        "start": start_time,
        "end": end_time,
        "duration": duration_seconds,
        "timestamp": datetime.now().isoformat()
    }
    data["entries"].append(entry)
    _save_data(data)

def get_all_entries() -> List[Dict[str, Any]]:
    return _load_data().get("entries", [])

def get_entries_by_range(start_date: datetime, end_date: datetime) -> List[Dict[str, Any]]:
    entries = get_all_entries()
    filtered = []
    for entry in entries:
        entry_date = datetime.fromisoformat(entry["timestamp"])
        if start_date <= entry_date <= end_date:
            filtered.append(entry)
    return filtered

def clear_data() -> None:
    if os.path.exists(DATA_FILE):
        os.remove(DATA_FILE)
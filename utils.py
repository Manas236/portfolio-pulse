import json
import os
from datetime import datetime, timedelta
from typing import List, Dict

DATA_FILE = "portfolio_pulse_data.json"

def load_data() -> List[Dict]:
    """Loads all time entries from the JSON file."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []

def save_data(data: List[Dict]) -> None:
    """Persists time entries to the JSON file."""
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=4)

def format_duration(seconds: float) -> str:
    """Converts seconds into a human-readable HH:MM:SS format."""
    hours, remainder = divmod(int(seconds), 3600)
    minutes, seconds = divmod(remainder, 60)
    return f"{hours:02}:{minutes:02}:{seconds:02}"

def get_report(days: int = 7) -> Dict[str, float]:
    """
    Calculates total seconds per project for a given lookback period.
    Returns a dictionary mapping project names to total seconds.
    """
    data = load_data()
    cutoff_date = datetime.now() - timedelta(days=days)
    report = {}

    for entry in data:
        start_time = datetime.fromisoformat(entry['start_time'])
        if start_time >= cutoff_date:
            duration = entry.get('duration', 0)
            project = entry['project']
            report[project] = report.get(project, 0) + duration
            
    return report

def validate_project_name(name: str) -> str:
    """Sanitizes project names."""
    return name.strip().lower().replace(" ", "_")

def log_entry(project: str, start_time: datetime, end_time: datetime) -> None:
    """Appends a new entry to the data store."""
    data = load_data()
    duration = (end_time - start_time).total_seconds()
    
    new_entry = {
        "project": validate_project_name(project),
        "start_time": start_time.isoformat(),
        "end_time": end_time.isoformat(),
        "duration": duration
    }
    
    data.append(new_entry)
    save_data(data)
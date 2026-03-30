import json
from datetime import datetime, timedelta
from collections import defaultdict
from pathlib import Path

def get_report(data_file: str, period: str = "week") -> str:
    """
    Generates a human-readable summary of hours worked per project.
    
    Args:
        data_file: Path to the JSON file containing timer entries.
        period: "week" or "month" to filter logs.
        
    Returns:
        A formatted string report.
    """
    file_path = Path(data_file)
    if not file_path.exists():
        return "No data found. Start a timer to begin tracking."

    with open(file_path, 'r') as f:
        try:
            entries = json.load(f)
        except json.JSONDecodeError:
            return "Error: Data file is corrupted."

    now = datetime.now()
    if period == "week":
        start_date = now - timedelta(days=now.weekday())
    else:
        start_date = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)

    summary = defaultdict(float)
    total_hours = 0.0

    for entry in entries:
        # Expected format: {"project": "name", "start": "isoformat", "end": "isoformat"}
        if not entry.get("end"):
            continue
            
        end_time = datetime.fromisoformat(entry["end"])
        
        if end_time >= start_date:
            duration = (datetime.fromisoformat(entry["end"]) - 
                        datetime.fromisoformat(entry["start"])).total_seconds() / 3600
            summary[entry["project"]] += duration
            total_hours += duration

    if not summary:
        return f"No tracked data found for the current {period}."

    report_lines = [
        f"--- PortFolio-Pulse Report ({period.capitalize()}) ---",
        f"{'Project':<20} | {'Hours':>8}",
        "-" * 31
    ]
    
    for project, hours in sorted(summary.items(), key=lambda x: x[1], reverse=True):
        report_lines.append(f"{project:<20} | {hours:>8.2f}")
    
    report_lines.append("-" * 31)
    report_lines.append(f"{'Total':<20} | {total_hours:>8.2f}")
    
    return "\n".join(report_lines)
import json
from datetime import datetime
from pathlib import Path

DB_FILE = Path("applications.json")

def load_data():
    if DB_FILE.exists():
        return json.loads(DB_FILE.read_text())
    return []

def save_data(data):
    DB_FILE.write_text(json.dumps(data, indent=2))

def add_application(company, role):
    data = load_data()
    data.append({
        "company": company,
        "role": role,
        "applied_on": datetime.now().strftime("%Y-%m-%d"),
        "status": "Applied"
    })
    save_data(data)

def update_status(company, status):
    data = load_data()
    for app in data:
        if app["company"].lower() == company.lower():
            app["status"] = status
            break
    save_data(data)

def list_applications():
    return load_data()

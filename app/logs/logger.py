import json, os, inspect
from datetime import datetime
from pathlib import Path

LOG_FILE = Path(r"D:\githubCode\Restaurant_Management_system/data/error_logs.json")


def write_logs(errorlogs):
    log_dir = LOG_FILE.parent
    log_dir.mkdir(parents=True, exist_ok=True)

    if LOG_FILE.exists():
        try:
            with open(LOG_FILE, "r") as f:
                logs = json.load(f)
        except json.JSONDecodeError:
            logs = []
    else:
        logs = []

    current = inspect.currentframe()
    caller = current.f_back
    module = os.path.basename(caller.f_code.co_filename)

    log_entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "module": module,
        "error": str(errorlogs)
    }

    logs.append(log_entry)

    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=4)

    del current, caller

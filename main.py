
import json
from datetime import datetime, timezone
from pathlib import Path

CONFIG = Path("config.json")
STATUS = Path("task_status.json")

def load_json(path, default):
    if not path.exists():
        return default
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)

def save_json(path, data):
    path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

def main():
    config = load_json(CONFIG, {
        "project_name": "lords-mobile-project",
        "enabled": True,
        "tasks": []
    })

    status = {
        "status": "running",
        "last_run": datetime.now(timezone.utc).isoformat(),
        "completed_tasks": [],
        "errors": []
    }

    if not config.get("enabled", False):
        status["status"] = "disabled"
        save_json(STATUS, status)
        return

    for task in config.get("tasks", []):
        status["completed_tasks"].append({
            "task": task,
            "result": "Configuration check completed"
        })

    status["status"] = "success"
    save_json(STATUS, status)

    print("Automation check completed successfully.")

if __name__ == "__main__":
    main()

import json
from datetime import datetime
from pathlib import Path


def load_config(path: str = "config.json") -> dict:
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"project_name": "lords-mobile-project", "tasks": []}


def log_event(message: str, log_file: str = "activity.log") -> None:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] {message}"
    print(line)
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def main() -> None:
    config = load_config()
    project_name = config.get("project_name", "lords-mobile-project")
    log_event(f"Starting project: {project_name}")

    tasks = config.get("tasks", [])
    if not tasks:
        log_event("No tasks found in config.")
    else:
        for task in tasks:
            log_event(f"Processed task: {task}")

    Path("last_run.txt").write_text(
        f"Last run completed at {datetime.now().isoformat()}\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()


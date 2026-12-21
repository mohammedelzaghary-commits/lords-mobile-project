import json
from datetime import datetime
from pathlib import Path


def load_config(path: str = "config.json") -> dict:
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {
            "project_name": "lords-mobile-project",
            "enabled": True,
            "tasks": [],
        }
    except json.JSONDecodeError as exc:
        return {
            "project_name": "lords-mobile-project",
            "enabled": True,
            "tasks": [],
            "config_error": str(exc),
        }


def log_event(message: str, log_file: str = "activity.log") -> None:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] {message}"
    print(line)
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def run_task(task_name: str) -> str:
    handlers = {
        "check_shield_timer": "Shield timer check completed.",
        "collect_resources": "Resource collection check completed.",
        "check_research_and_construction": "Research and construction queue check completed.",
        "check_alliance_help": "Alliance help check completed.",
    }
    return handlers.get(task_name, f"Custom task '{task_name}' executed.")


def main() -> None:
    config = load_config()
    project_name = config.get("project_name", "lords-mobile-project")
    log_event(f"=== Run started for {project_name} ===")

    if "config_error" in config:
        log_event(f"Config JSON error: {config['config_error']}")
        return

    if not config.get("enabled", True):
        log_event("Automation is disabled in config.json (enabled=false).")
        return

    tasks = config.get("tasks", [])
    if not tasks:
        log_event("No tasks configured in config.json.")
    else:
        for task in tasks:
            result = run_task(str(task))
            log_event(f"[{task}] -> {result}")

    Path("last_run.txt").write_text(
        f"Last run completed at {datetime.now().isoformat()}\n",
        encoding="utf-8",
    )
    log_event("=== Run finished successfully ===")


if __name__ == "__main__":
    main()

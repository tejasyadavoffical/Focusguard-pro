
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parent.parent

LOG = ROOT / "logs" / "activity.log"


def record_session(minutes):
    LOG.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    with LOG.open("a", encoding="utf-8") as file:
        file.write(
            f"{timestamp} | "
            f"Completed focus session: "
            f"{minutes} minutes\n"
        )


def show_history():
    if not LOG.exists():
        print("No activity recorded yet.")
        return

    print("\n===== FOCUS HISTORY =====")

    print(
        LOG.read_text(encoding="utf-8")
    )

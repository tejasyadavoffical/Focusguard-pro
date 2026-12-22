
import configparser
import time
from pathlib import Path

from core.blocker import apply_blocks
from core.tracker import record_session, show_history


ROOT = Path(__file__).resolve().parent
SETTINGS = ROOT / "settings.ini"


def load_settings():
    config = configparser.ConfigParser()
    config.read(SETTINGS, encoding="utf-8")

    blocking = config.getboolean(
        "FOCUSGUARD",
        "blocking",
        fallback=False
    )

    minutes = config.getint(
        "FOCUSGUARD",
        "focus_minutes",
        fallback=45
    )

    websites = []

    if config.has_section("WEBSITES"):
        for domain, value in config.items("WEBSITES"):
            if value.strip().upper() == "ON":
                websites.append(domain.strip())

    return blocking, minutes, websites


def apply_settings():
    blocking, _, websites = load_settings()

    print("\nReading settings.ini...")

    if blocking:
        print("Selected websites:", websites)

        confirm = input(
            "Apply website blocks? Type YES: "
        )

        if confirm == "YES":
            apply_blocks(websites)
        else:
            print("Cancelled.")

    else:
        confirm = input(
            "Remove FocusGuard website blocks? Type YES: "
        )

        if confirm == "YES":
            apply_blocks([])
        else:
            print("Cancelled.")


def focus_timer():
    _, minutes, _ = load_settings()

    if not 1 <= minutes <= 240:
        print("Timer must be between 1 and 240 minutes.")
        return

    print(f"\nFocus session: {minutes} minutes")
    print("Press Ctrl+C to stop.")

    try:
        remaining = minutes * 60

        while remaining > 0:
            mins, secs = divmod(remaining, 60)

            print(
                f"\rTime remaining: {mins:02d}:{secs:02d}",
                end="",
                flush=True
            )

            time.sleep(1)
            remaining -= 1

        print("\nFocus session completed!")

        record_session(minutes)
        print("Session saved to activity history.")

    except KeyboardInterrupt:
        print("\nFocus session interrupted.")
        print("Incomplete session was not recorded.")


def main():
    while True:
        print("\n========== FOCUSGUARD PRO ==========")
        print("       DAILY PC USAGE TRACKER")
        print("===================================")
        print("1. Start Focus Session")
        print("2. Apply Website Blocking")
        print("3. View Activity History")
        print("4. Exit")
        print("===================================")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            focus_timer()

        elif choice == "2":
            apply_settings()

        elif choice == "3":
            show_history()

        elif choice == "4":
            print("Exiting FocusGuard Pro. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1-4.")


if __name__ == "__main__":
    main()

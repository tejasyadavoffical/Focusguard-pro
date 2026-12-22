
import ctypes
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

HOSTS = Path(
    r"C:\Windows\System32\drivers\etc\hosts"
)

BACKUP = ROOT / "backups" / "hosts_backup.txt"

START = "# FOCUSGUARD PRO START"
END = "# FOCUSGUARD PRO END"


def is_admin():
    return bool(
        ctypes.windll.shell32.IsUserAnAdmin()
    )


def valid_domain(domain):
    pattern = (
        r"^(?=.{1,253}$)"
        r"[a-zA-Z0-9]"
        r"[a-zA-Z0-9.-]*"
        r"[a-zA-Z0-9]$"
    )

    return bool(re.fullmatch(pattern, domain))


def apply_blocks(domains):
    if not is_admin():
        print("Administrator permission required.")
        return

    content = HOSTS.read_text(
        encoding="utf-8-sig"
    )

    if content.count(START) != content.count(END):
        print("FocusGuard markers are damaged.")
        print("No changes made.")
        return

    if content.count(START) > 1:
        print("Multiple FocusGuard sections found.")
        return

    if not BACKUP.exists():
        BACKUP.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        BACKUP.write_text(
            content,
            encoding="utf-8"
        )

    if START in content:
        before, remaining = content.split(START, 1)
        _, after = remaining.split(END, 1)
        content = before + after

    clean_domains = sorted({
        d.strip().lower()
        for d in domains
        if valid_domain(d.strip())
    })

    if clean_domains:
        rules = "\n".join(
            f"0.0.0.0 {domain}"
            for domain in clean_domains
        )

        content += (
            f"\n{START}\n"
            f"{rules}\n"
            f"{END}\n"
        )

    HOSTS.write_text(
        content,
        encoding="utf-8"
    )

    subprocess.run(
        ["ipconfig", "/flushdns"],
        capture_output=True
    )

    print("FocusGuard settings applied!")


def remove_blocks():
    apply_blocks([])

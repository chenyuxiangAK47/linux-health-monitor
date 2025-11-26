import os
import psutil
from datetime import datetime

CPU_THRESHOLD = 80.0  # %
MEM_THRESHOLD = 80.0  # %
LOG_FILE = "health_log.csv"


def init_log():
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w", encoding="utf-8") as f:
            f.write("timestamp,cpu_percent,mem_percent,alert\n")


def check_health():
    cpu = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory().percent
    alert = ""

    if cpu > CPU_THRESHOLD or mem > MEM_THRESHOLD:
        alert = "ALERT"
        print(f"[ALERT] High usage - CPU: {cpu:.1f}%, MEM: {mem:.1f}%")
    else:
        print(f"[OK] CPU: {cpu:.1f}%, MEM: {mem:.1f}%")

    ts = datetime.now().isoformat(timespec="seconds")
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{ts},{cpu:.1f},{mem:.1f},{alert}\n")


if __name__ == "__main__":
    init_log()
    check_health()

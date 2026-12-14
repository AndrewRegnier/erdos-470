"""Lightweight Colab guest diagnostics for the Mac watchdog."""
import fcntl
import json
import os
from pathlib import Path
import shutil
import time

content = Path("/content")
lock = (content / ".fang-health.lock").open("a")
try:
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
except BlockingIOError:
    raise SystemExit(0)

while True:
    sample = {"utc_epoch": int(time.time()), "disk_free_bytes": shutil.disk_usage(content).free}
    for name, path in {
        "memory": "/proc/meminfo", "memory_pressure": "/proc/pressure/memory",
        "io_pressure": "/proc/pressure/io", "cgroup_limit": "/sys/fs/cgroup/memory.max",
        "cgroup_events": "/sys/fs/cgroup/memory.events", "vmstat": "/proc/vmstat",
        "boot_id": "/proc/sys/kernel/random/boot_id",
    }.items():
        file = Path(path)
        if file.is_file():
            lines = file.read_text().splitlines()
            if name == "memory":
                lines = [v for v in lines if v.startswith(("MemAvailable:", "SwapFree:"))]
            if name == "vmstat":
                lines = [v for v in lines if v.startswith(("pswpin ", "pswpout ", "oom_kill "))]
            sample[name] = lines
    for process in ("lean", "lake"):
        sample[process] = []
    for entry in Path("/proc").glob("[0-9]*/comm"):
        try:
            name = entry.read_text().strip()
            if name in ("lean", "lake"):
                sample[name].append(int(entry.parent.name))
        except (OSError, ValueError):
            continue
    tmp = content / ".fang-health.tmp"
    tmp.write_text(json.dumps(sample))
    os.replace(tmp, content / "fang-health.json")
    time.sleep(30)

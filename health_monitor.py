import psutil
import datetime
import time
import os

# -----------------------------------------
#  THRESHOLDS - alert if usage exceeds these
# -----------------------------------------
CPU_THRESHOLD    = 80   # percent
MEMORY_THRESHOLD = 80   # percent
DISK_THRESHOLD   = 85   # percent

LOG_FILE = "health_log.txt"

# -----------------------------------------
#  HELPER: write to both screen and log file
# -----------------------------------------
def log(message):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    full_message = f"[{timestamp}] {message}"
    print(full_message)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(full_message + "\n")

def log_plain(message):
    print(message)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(message + "\n")

# -----------------------------------------
#  1. CHECK CPU
# -----------------------------------------
def check_cpu():
    cpu_percent = psutil.cpu_percent(interval=1)
    log(f"CPU Usage       : {cpu_percent}%")
    if cpu_percent > CPU_THRESHOLD:
        log(f"  [ALERT] CPU usage is HIGH ({cpu_percent}% > {CPU_THRESHOLD}%)")
    else:
        log(f"  [OK] CPU usage is normal.")
    return cpu_percent

# -----------------------------------------
#  2. CHECK MEMORY (RAM)
# -----------------------------------------
def check_memory():
    mem = psutil.virtual_memory()
    mem_percent = mem.percent
    mem_used_gb = round(mem.used / (1024 ** 3), 2)
    mem_total_gb = round(mem.total / (1024 ** 3), 2)
    log(f"Memory Usage    : {mem_percent}%  ({mem_used_gb} GB used / {mem_total_gb} GB total)")
    if mem_percent > MEMORY_THRESHOLD:
        log(f"  [ALERT] Memory usage is HIGH ({mem_percent}% > {MEMORY_THRESHOLD}%)")
    else:
        log(f"  [OK] Memory usage is normal.")
    return mem_percent

# -----------------------------------------
#  3. CHECK DISK
# -----------------------------------------
def check_disk():
    disk = psutil.disk_usage('/')
    disk_percent = disk.percent
    disk_used_gb = round(disk.used / (1024 ** 3), 2)
    disk_total_gb = round(disk.total / (1024 ** 3), 2)
    log(f"Disk Usage      : {disk_percent}%  ({disk_used_gb} GB used / {disk_total_gb} GB total)")
    if disk_percent > DISK_THRESHOLD:
        log(f"  [ALERT] Disk usage is HIGH ({disk_percent}% > {DISK_THRESHOLD}%)")
    else:
        log(f"  [OK] Disk usage is normal.")
    return disk_percent

# -----------------------------------------
#  4. CHECK TOP 5 PROCESSES (by CPU usage)
# -----------------------------------------
def check_processes():
    log("Top 5 Processes (by CPU):")
    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
        try:
            processes.append(proc.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

    top5 = sorted(processes, key=lambda x: x['cpu_percent'], reverse=True)[:5]
    for p in top5:
        log(f"  PID {p['pid']:>6} | {p['name']:<30} | CPU: {p['cpu_percent']:>5}% | MEM: {round(p['memory_percent'],2):>5}%")

# -----------------------------------------
#  MAIN: Run checks in a loop
# -----------------------------------------
def run_check():
    log_plain("=" * 60)
    log("       SYSTEM HEALTH MONITOR - CHECK STARTED")
    log_plain("=" * 60)

    check_cpu()
    log_plain("")
    check_memory()
    log_plain("")
    check_disk()
    log_plain("")
    check_processes()

    log_plain("=" * 60)
    log("       CHECK COMPLETE. See health_log.txt for history.")
    log_plain("=" * 60)

if __name__ == "__main__":
    print("\nSystem Health Monitor")
    print("Press Ctrl+C to stop.\n")

    try:
        while True:
            run_check()
            print("\nNext check in 30 seconds... (Press Ctrl+C to stop)\n")
            time.sleep(30)
    except KeyboardInterrupt:
        print("\n[DONE] Monitor stopped. Check health_log.txt for your full log history.")

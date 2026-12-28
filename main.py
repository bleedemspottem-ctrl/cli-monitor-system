
import os
import time
import platform
import psutil
from datetime import timedelta

REFRESH_INTERVAL = 3

def get_system_info():
    memory = psutil.virtual_memory()
    uptime = int(time.time() - psutil.boot_time())

    print("=" * 40)
    print("           SYSTEM MONITOR")
    print("=" * 40)
    print(f"Operating System : {platform.system()} {platform.release()}")
    print(f"Processor        : {platform.processor() or 'Unknown'}")
    print(f"CPU Usage        : {psutil.cpu_percent()}%")
    print(f"RAM Usage        : {memory.percent}%")
    print(f"RAM Total        : {memory.total / (1024**3):.2f} GB")
    print(f"RAM Available    : {memory.available / (1024**3):.2f} GB")
    print(f"System Uptime    : {timedelta(seconds=uptime)}")
    print("=" * 40)
    print("Press CTRL+C to exit.")

def main():
    try:
        while True:
            os.system("cls" if os.name == "nt" else "clear")
            get_system_info()
            time.sleep(REFRESH_INTERVAL)
    except KeyboardInterrupt:
        print("\nSystem Monitor stopped.")

if __name__ == "__main__":
    main()

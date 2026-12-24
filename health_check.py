import platform
import shutil
import socket
from datetime import datetime


def get_system_info():
    version = platform.mac_ver()[0] or platform.release()
    return [
        f"Computer name: {socket.gethostname()}",
        f"System: {platform.system()} {version}",
    ]


def check_disk():
    disk = shutil.disk_usage("/")
    percent_free = disk.free / disk.total * 100
    status = "OK" if percent_free >= 15 else "WARNING"
    return f"[{status}] Disk space: {percent_free:.1f}% free"

def can_connect():
    try:
        socket.create_connection(("1.1.1.1", 443), timeout=3).close()
        return True
    except OSError:
        return False


def can_resolve():
    try:
        socket.gethostbyname("example.com")
        return True
    except OSError:
        return False

def check_network():
    if not can_connect():
        return "[WARNING] Network: no internet connection"
    if not can_resolve():
        return "[WARNING] Network: connected, but DNS is failing"
    return "[OK] Network: internet and DNS are working"
def main():
    now = datetime.now()
    lines = [f"Health check: {now:%Y-%m-%d %H:%M}"]
    lines += get_system_info()
    lines.append(check_disk())
    lines.append(check_network())
    report = "\n".join(lines)
    print(report)

    filename = f"report_{now:%Y-%m-%d_%H%M%S}.txt"
    with open(filename, "w") as file:
        file.write(report + "\n")
    print(f"\nSaved to {filename}")


if __name__ == "__main__":
    main()


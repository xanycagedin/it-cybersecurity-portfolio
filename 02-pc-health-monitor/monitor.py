import json, platform, socket
from pathlib import Path
from datetime import datetime, timezone
import psutil

def gb(n): return round(n / (1024**3), 2)

def main():
    mem = psutil.virtual_memory()
    disk = psutil.disk_usage(str(Path.home().anchor or "/"))
    processes = []
    for p in psutil.process_iter(["pid","name","memory_info"]):
        try:
            d = p.info
            processes.append({"pid":d["pid"],"name":d["name"],
                              "memory_mb":round(d["memory_info"].rss/1048576,1)})
        except (psutil.NoSuchProcess,psutil.AccessDenied,psutil.ZombieProcess,AttributeError):
            pass
    processes.sort(key=lambda x:x["memory_mb"], reverse=True)
    report = {
      "generated_at":datetime.now(timezone.utc).isoformat(),
      "hostname":socket.gethostname(),"os":platform.platform(),
      "cpu_logical_cores":psutil.cpu_count(),"cpu_usage_percent":psutil.cpu_percent(interval=1),
      "memory":{"total_gb":gb(mem.total),"used_gb":gb(mem.used),"available_gb":gb(mem.available),"usage_percent":mem.percent},
      "disk":{"total_gb":gb(disk.total),"used_gb":gb(disk.used),"free_gb":gb(disk.free),"usage_percent":disk.percent},
      "top_processes":processes[:10]
    }
    print("PC HEALTH REPORT")
    print(report["hostname"], "|", report["os"])
    print("CPU:",report["cpu_usage_percent"],"%")
    print("RAM:",report["memory"])
    print("Disk:",report["disk"])
    print("Top processes:",report["top_processes"])
    out=Path(__file__).with_name("pc_health_report.json")
    out.write_text(json.dumps(report,indent=2),encoding="utf-8")
    print("Saved",out)

if __name__=="__main__": main()

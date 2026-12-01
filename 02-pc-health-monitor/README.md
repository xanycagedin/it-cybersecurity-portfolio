# PC Health Monitor
Install: `python -m pip install -r requirements.txt`
Run: `python monitor.py`
Creates `pc_health_report.json` with OS, CPU, RAM, disk and top-process information.
Interview: distinguish RAM from storage, explain process permissions, and discuss why the tool catches processes that exit or deny access during collection. Some process details may require elevated permissions; the app does not terminate processes.

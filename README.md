# IT & Cybersecurity Portfolio
Python projects for Windows and macOS.

## Projects
1. HelpDesk Pro — Flask + SQLite ticket tracker.
2. PC Health Monitor — CPU, memory, disk and process report.
3. Password Guardian — local password-strength feedback; does not save input.
4. Network Watch — limited reachability discovery on your own private LAN.
5. SOC Log Analyzer — detects repeated failed SSH logins in authorized logs.

## Setup
Install Python 3.10+ and Git. In each project folder:

Windows PowerShell:
```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

See each folder's README for its run command.

## GitHub
Create a GitHub repo named `it-cybersecurity-portfolio`, then run:
```bash
git init
git add .
git commit -m "Add five IT and cybersecurity portfolio projects"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/it-cybersecurity-portfolio.git
git push -u origin main
```
Replace YOUR-USERNAME. Never commit real passwords, private logs, API keys, personal data, or virtual environments.

## Ethics and limitations
Only scan networks you own or have explicit permission to assess. Network Watch restricts itself to private IPv4 ranges no larger than /24. Use fictional passwords and demo logs. These are learning projects, not production security products.

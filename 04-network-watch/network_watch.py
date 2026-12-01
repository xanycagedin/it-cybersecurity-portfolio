import argparse, ipaddress, platform, subprocess, socket, json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone

def ping(ip, timeout):
    sys=platform.system().lower()
    if sys=="windows": cmd=["ping","-n","1","-w",str(int(timeout*1000)),str(ip)]
    elif sys=="darwin": cmd=["ping","-c","1","-W",str(max(1,int(timeout*1000))),str(ip)]
    else: cmd=["ping","-c","1","-W",str(max(1,int(timeout))),str(ip)]
    try: return subprocess.run(cmd,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=timeout+2).returncode==0
    except (OSError,subprocess.TimeoutExpired): return False

def main():
    parser=argparse.ArgumentParser(description="Discover reachable devices on your own private LAN.")
    parser.add_argument("cidr",help="Private subnet, e.g. 192.168.1.0/24")
    parser.add_argument("--timeout",type=float,default=1.0)
    args=parser.parse_args()
    try:
        net=ipaddress.ip_network(args.cidr,strict=False)
        if net.version!=4 or not net.is_private: parser.error("Only private IPv4 networks are permitted.")
        if net.num_addresses>256: parser.error("Subnet exceeds /24 size; use a narrower subnet.")
        if not 0.2<=args.timeout<=5: parser.error("Timeout must be between 0.2 and 5 seconds.")
    except ValueError as e: parser.error(str(e))
    print("Only scan networks you own or have explicit permission to assess.")
    found=[]
    with ThreadPoolExecutor(max_workers=24) as pool:
        jobs={pool.submit(ping,str(ip),args.timeout):str(ip) for ip in net.hosts()}
        for job in as_completed(jobs):
            ip=jobs[job]
            if job.result():
                try: host=socket.gethostbyaddr(ip)[0]
                except OSError: host="Unknown"
                found.append({"ip":ip,"hostname":host,"status":"reachable"})
    found.sort(key=lambda x:ipaddress.ip_address(x["ip"]))
    print("Reachable devices:",len(found))
    for d in found: print(f'{d["ip"]:16} {d["hostname"]}')
    report={"generated_at":datetime.now(timezone.utc).isoformat(),"network":args.cidr,"devices":found}
    out=Path(__file__).with_name("network_report.json")
    out.write_text(json.dumps(report,indent=2),encoding="utf-8")
    print("Saved",out)

if __name__=="__main__": main()

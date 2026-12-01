# Network Watch
Find your subnet with `ipconfig` on Windows or System Settings → Network → Details → TCP/IP on macOS. Example only: `192.168.1.0/24`.
Run: `python network_watch.py 192.168.1.0/24`
Only private IPv4 networks up to /24 are accepted. Some devices block ping, so missing results do not prove a device is offline. This is not a vulnerability scanner.
Interview: explain private IP ranges, CIDR, ICMP/ping, reverse DNS, and authorization. Scan only networks you own or have explicit permission to assess.

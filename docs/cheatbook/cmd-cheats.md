# CMD Cheat‑Book (Squillive)

Essentials
- ipconfig /all
  - View IP configuration and adapters.
- netstat -ano
  - List sockets and owning process IDs.
- tasklist /v
  - Verbose process list.
- taskkill /PID <pid> /F
  - Kill a process (use carefully).

File & disk
- chkdsk C:
  - Disk check utility.
- fsutil fsinfo drives
  - List available drives.

System info
- systeminfo
  - Comprehensive system information.
- ver
  - OS version.

Networking tools
- nslookup host
  - DNS lookup.
- ping -n 5 host
  - Send ICMP echo requests.

Safety notes
- CMD commands are powerful; use in authorized environments only. Prefer PowerShell for advanced admin workflows.

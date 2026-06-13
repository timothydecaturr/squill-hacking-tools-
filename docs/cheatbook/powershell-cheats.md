# PowerShell Cheat‑Book (Squillive)

Purpose: Common administrative and defensive PowerShell commands for Windows administrators and security professionals. Focused on inspection, logging, and benign tasks.

Running PowerShell (as admin)
- Start-Process powershell -Verb runAs
  - Launch elevated PowerShell.

System info
- Get-ComputerInfo
  - General system information.
- Get-CimInstance -ClassName Win32_OperatingSystem
  - OS details via CIM.

Processes & Services
- Get-Process | Sort-Object -Property CPU -Descending | Select-Object -First 10
  - Top CPU consuming processes.
- Get-Service | Where-Object {$_.Status -eq 'Running'}
  - Running services.

Event logs (defensive)
- Get-WinEvent -FilterHashtable @{LogName='Security'; StartTime=(Get-Date).AddDays(-1)} -MaxEvents 100
  - Recent security events (read‑only analysis).

File hashing
- Get-FileHash -Path C:\path\to\file -Algorithm SHA256
  - Compute file SHA256 hash.

Network info
- Get-NetIPAddress
  - IP addresses.
- Get-NetTCPConnection | Where-Object {$_.State -eq 'Listen'}
  - Listening TCP sockets.

Active Directory (defensive/read‑only)
- Get-ADComputer -Filter * -Properties OperatingSystem | Select-Object Name,OperatingSystem
  - List AD computers (requires RSAT/AD module).

Remoting (careful, authorized use only)
- Enter-PSSession -ComputerName HOST -Credential (Get-Credential)
  - Interactive remote session (authorized admin use only).

Safety notes
- Use isolated lab or VMs for testing. Do not perform intrusive actions on systems you do not own or have explicit permission to test.

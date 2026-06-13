# Bash Cheat‑Book (Squillive)

Purpose: Helpful, non‑offensive commands and patterns for system administration, forensics, and safe reconnaissance in authorized labs. Each command includes a short explanation. This is not an exploit manual.

Basics
- ls -la
  - List files with permissions, owners, and sizes.
- file <path>
  - Identify file type and encoding.
- stat <file>
  - Get timestamps and inode information.

System info
- uname -a
  - Kernel and OS summary.
- lsb_release -a  # on Debian/Ubuntu
  - Distribution release info.
- cat /etc/os-release
  - OS identification on many Linux distros.

Networking (benign)
- ip addr show
  - Show interfaces and IP addresses.
- ss -tunlp
  - List listening sockets and the processes that own them.
- ip route show
  - View routing table.
- traceroute -m 30 <host>
  - Trace network path to host (use only in allowed networks).

File integrity & hashing
- sha256sum file > file.sha256
  - Create a SHA256 checksum.
- sha256sum -c file.sha256
  - Verify a checksum.

Package management (examples)
- Debian/Ubuntu
  - sudo apt update && sudo apt install -y <package>
- RHEL/CentOS
  - sudo yum install -y <package>

Forensics & logs (read‑only)
- sudo ausearch -m AVC -ts today
  - See SELinux denials for today (read‑only analysis).
- sudo journalctl -k --since "1 hour ago"
  - View kernel messages in last hour.
- sudo journalctl -u sshd --no-pager | tail -n 200
  - Recent SSHD logs.

Searching and parsing
- grep -RIn "pattern" /path
  - Case‑insensitive recursive search with line numbers.
- rg "pattern" /path  # ripgrep (faster)

Archiving & compression
- tar -czvf archive.tgz /path/to/dir
  - Create gzipped tar archive.

Safety notes
- Avoid running commands that modify system state unless you control the environment.
- Use snapshots or VM images for forensic work.

This cheat‑book is intentionally focused on lawful admin, inspection, and lab workflows. For offensive techniques, we link to legal CTFs and learning platforms in docs/labs.md.

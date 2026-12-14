# Experiment 11 — Network Analysis Command-Line Tools

## Aim
Use command-line tools (ping, traceroute/tracert, netstat, etc.) to analyze target networks.

## Tools
`ping`, `traceroute`/`tracert`, `netstat`/`ss`, `nslookup`/`dig`, `arp`, `ifconfig`/`ipconfig`.

## Steps (Linux / Kali)
```bash
ifconfig                  # or: ip addr    -> local IPs & interfaces
ip route                  # routing table / default gateway

ping -c 4 example.com     # 4 echo requests - test reachability & latency
traceroute example.com    # path to the host, hop by hop

ss -tuln                  # listening TCP/UDP ports
netstat -tulpn            # same, with process (needs sudo)

nslookup example.com
dig example.com +short
arp -a                    # MAC <-> IP table
```

## Windows (Command Prompt)
```bat
ipconfig /all             :: full network config
ping example.com
tracert example.com       :: Windows traceroute
netstat -ano              :: connections + owning PID
nslookup example.com
arp -a
getmac
```

> **WSL note:** `ping`, `dig`, `traceroute` reach the internet fine, but `ifconfig`/`arp` show WSL's virtual adapter — run those in **Windows PowerShell** (`ipconfig /all`, `arp -a`) for your real network. `traceroute` may need `sudo apt install traceroute`.

## What the commands do
- `ping -c 4 <host>` — sends 4 echo requests (`-c 4`) to test reachability/latency.
- `traceroute <host>` — shows each router hop along the path.
- `ss -tuln` — lists listening ports (`-t` TCP, `-u` UDP, `-l` listening, `-n` numeric).
- `arp -a` — shows the ARP cache (MAC-to-IP mappings).

## Reading the output
- `ping`: `time=12ms` = latency; `0% packet loss` = healthy.
- `tracert`: each line = one router hop; `* * *` = no reply.
- `netstat`: `LISTENING` = open port; `ESTABLISHED` = active session.

## Expected output
Reachability & latency results, a hop-by-hop route to the target, a list of open/active ports, resolved IPs, and the local ARP table.

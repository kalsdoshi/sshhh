# Digital Forensics & Ethical Hacking — Lab Practical

Detailed, simple steps with commands for each experiment.

> **Environment:** These were done in **Kali Linux running on WSL** (Windows Subsystem for Linux). Most commands work the same on any Kali/Linux. WSL-specific notes are called out where they matter.

## One-time setup (install all tools)

```bash
sudo apt update

# One tool per line so a missing package (e.g. on ARM/WSL) never blocks the rest
for p in whois dnsutils theharvester sublist3r testdisk \
         foremost scalpel ghex hexedit vim-common john \
         hashcat hashid sleuthkit autopsy burpsuite \
         docker.io wordlists; do
  sudo apt install -y "$p"
done

# Unzip the rockyou wordlist (needed for cracking experiments)
sudo gunzip -k /usr/share/wordlists/rockyou.txt.gz
```

## Experiment index

| # | Experiment | Main tool |
|---|-----------|-----------|
| 1 | Footprinting & Reconnaissance | whois, dig, theHarvester |
| 2 | File Carving | PhotoRec, Foremost, Scalpel |
| 3 | Hex Editor — Signatures & Byte Editing | xxd, ghex |
| 4 | Password Recovery | John the Ripper |
| 5 | File-Type Validation via Signatures | xxd, file |
| 6 | Static Data Acquisition | FTK Imager (Windows) |
| 8 | Password Cracking from Hashes (John) | John the Ripper |
| 9 | Password Cracking from Hashes (Hashcat) | Hashcat |
| 10 | Forensic Examination | Autopsy / Sleuth Kit |
| 11 | Network Analysis Commands | ping, traceroute, netstat |
| 12 | Cracking MD5/SHA-256 + Report | John, Hashcat |
| 13 | Web Security Testing | Burp Suite |

> ⚠️ Perform all of these only in your own lab/VM environment, against your own sample files and local practice apps.

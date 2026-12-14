# Experiment 12 — Cracking MD5/SHA-256 Hashes + Forensic Report

## Aim
Crack hashed passwords (MD5, SHA-256, etc.) using John the Ripper and Hashcat, then document the findings in a forensic report.

## Tools
John the Ripper, Hashcat, `hashid`.

## Steps

**1. Generate sample hashes:**
```bash
echo -n 'password' | md5sum                      # 5f4dcc3b5aa765d61d8327deb882cf99
echo -n 'admin'    | sha256sum                   # 8c6976e5...a918
echo '5f4dcc3b5aa765d61d8327deb882cf99' > md5.txt
echo '8c6976e5b5410415bde908bd4dee15dfb167a9c873fc4bb8a81f6f2ab448a918' > sha256.txt
```

**2. Identify the algorithms:**
```bash
hashid -m 5f4dcc3b5aa765d61d8327deb882cf99
```

**3. Crack with John:**
```bash
john --format=raw-md5    --wordlist=/usr/share/wordlists/rockyou.txt md5.txt
john --format=raw-sha256 --wordlist=/usr/share/wordlists/rockyou.txt sha256.txt
john --show --format=raw-md5 md5.txt
```

**4. Crack with Hashcat** (for comparison):
```bash
hashcat -m 0    -a 0 md5.txt    /usr/share/wordlists/rockyou.txt --force
hashcat -m 1400 -a 0 sha256.txt /usr/share/wordlists/rockyou.txt --force
```

**5. Write the forensic report** (template):
```
FORENSIC PASSWORD RECOVERY REPORT
---------------------------------
Case No.       :
Examiner       :
Date / Time    :
Hash value     : 5f4dcc3b...cf99
Algorithm      : MD5 (confirmed via hashid)
Tool & version : John 1.9 / Hashcat 6.x
Attack method  : Dictionary (rockyou.txt)
Result         : CRACKED -> "password"
Time taken     : < 1 second
Conclusion     : Weak password; recommend policy change
```

## What the commands do
- `echo -n '<text>' | md5sum` — hashes the text with MD5; `-n` drops the newline so the hash is correct.
- `hashid -m <hash>` — identifies the hash and shows its hashcat mode.
- `john --format=raw-sha256 ...` — cracks assuming SHA-256.

## Expected output
Cracked plaintexts for the MD5 and SHA-256 samples from both tools, a note on the speed difference (SHA-256 is slower by design), and a completed forensic report.

# Experiment 4 — Password Recovery (John the Ripper)

## Aim
Perform password recovery using a password-cracking tool like John the Ripper.

## Tools
John the Ripper, rockyou.txt wordlist.

## Steps

**1. Create a test account with a weak password** (so it cracks fast for the demo):
```bash
sudo useradd -m labuser
echo 'labuser:password123' | sudo chpasswd
```

**2. Combine passwd + shadow into a file John can read:**
```bash
sudo unshadow /etc/passwd /etc/shadow > ~/crack.txt
```

**3. Unzip the wordlist** (first time only):
```bash
sudo gunzip -k /usr/share/wordlists/rockyou.txt.gz
```

**4. Run the dictionary attack:**
```bash
john --wordlist=/usr/share/wordlists/rockyou.txt ~/crack.txt
```

**5. Show the cracked passwords:**
```bash
john --show ~/crack.txt
```

> **Note:** Modern Linux hashes use **yescrypt** (very slow to crack by design). Use a weak password that's in rockyou (like `password123`) so the demo finishes in seconds. Press any key while John runs to see live progress.

## What the commands do
- `unshadow /etc/passwd /etc/shadow` — merges account info and hashes into one John-readable file.
- `john --wordlist=<list> <file>` — tries each word in the list against the hashes.
- `john --show <file>` — displays the passwords already cracked.

## Expected output
John prints the recovered password (e.g. `labuser:password123`), and `--show` lists all cracked accounts.

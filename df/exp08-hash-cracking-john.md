# Experiment 8 — Password Cracking from Hashes (John the Ripper)

## Aim
Use a password-cracking tool to recover the original passwords from hashes.

## Tools
John the Ripper, `hashid`, rockyou.txt.

## Steps

**1. Put the hash in a file:**
```bash
echo '5f4dcc3b5aa765d61d8327deb882cf99' > hashes.txt
```

**2. Identify the hash type:**
```bash
hashid '5f4dcc3b5aa765d61d8327deb882cf99'
# -> MD5 is the most likely match
```

**3. Crack it** (let John auto-detect, or force the format):
```bash
john --wordlist=/usr/share/wordlists/rockyou.txt hashes.txt
# or force MD5:
john --format=raw-md5 --wordlist=/usr/share/wordlists/rockyou.txt hashes.txt
```

**4. Show the result:**
```bash
john --show --format=raw-md5 hashes.txt
```

## How to tell which hash it is
`hashid` lists many matches because they share the same length (32 hex = 128-bit). To decide:
- **Length:** 32 = MD5, 40 = SHA-1, 64 = SHA-256, 128 = SHA-512.
- **Most common match** for 32-hex is MD5.
- **Confirm by cracking** — if MD5 cracks it, it was MD5.

## What the commands do
- `hashid '<hash>'` — guesses the algorithm from the hash's shape.
- `john --format=raw-md5 --wordlist=<list> <file>` — forces raw-MD5 and runs a dictionary attack.
- `john --show` — prints the cracked plaintext.

## Expected output
The hash `5f4dcc3b5aa765d61d8327deb882cf99` cracks to **`password`**.

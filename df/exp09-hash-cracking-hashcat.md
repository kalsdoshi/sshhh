# Experiment 9 — Password Cracking from Hashes (Hashcat)

## Aim
Use a password-cracking tool (Hashcat) to recover the original passwords from hashes.

## Tools
Hashcat, `hashid`, rockyou.txt.

## Hash modes (-m)
| Mode | Algorithm |
|------|-----------|
| 0 | MD5 |
| 100 | SHA-1 |
| 1400 | SHA-256 |
| 1700 | SHA-512 |
| 1000 | NTLM |
| 3200 | bcrypt |

## Steps

**1. Put the hash in a file:**
```bash
echo '5f4dcc3b5aa765d61d8327deb882cf99' > hashes.txt
```

**2. Dictionary attack** (`-m 0` = MD5, `-a 0` = wordlist):
```bash
hashcat -m 0 -a 0 hashes.txt /usr/share/wordlists/rockyou.txt --force
```

**3. Brute-force / mask attack** (`-a 3`):
```bash
# ?l=lower ?u=upper ?d=digit ?s=symbol  (this mask = 4 letters + 2 digits)
hashcat -m 0 -a 3 hashes.txt ?l?l?l?l?d?d --force
```

**4. Show cracked results:**
```bash
hashcat -m 0 hashes.txt --show
```

> **WSL note:** there's no GPU in WSL, so add **`--force`** to run on the CPU. On a real GPU, Hashcat is far faster.

## What the commands do
- `-m 0` = MD5, `-m 1400` = SHA-256 (the algorithm).
- `-a 0` = dictionary attack, `-a 3` = brute-force/mask attack.
- `--show` = print everything cracked so far (from the potfile).
- `--force` = run on CPU when no GPU is available.

## Expected output
Cracked passwords printed as `hash:plaintext`, with a status line showing speed and recovered/total counts.

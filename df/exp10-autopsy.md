# Experiment 10 — Forensic Examination (Autopsy)

## Aim
Use Autopsy to conduct a forensic examination — file analysis, timeline analysis, keyword search — then document findings in a forensic report.

## Tools
Autopsy, The Sleuth Kit, a disk image.

> **Note:** In Kali/WSL the `autopsy` package is the classic **Autopsy Forensic Browser** (web-based). A reliable Sleuth Kit command-line method is included at the end.

## Step 1 — Make a practice image (with a deleted file)
```bash
dd if=/dev/zero of=~/case.dd bs=1M count=20
mkfs.vfat ~/case.dd
mkdir -p ~/mnt
sudo mount -o loop ~/case.dd ~/mnt
echo "This is confidential evidence." | sudo tee ~/mnt/secret.txt
echo "shopping list: milk, eggs" | sudo tee ~/mnt/notes.txt
sudo rm ~/mnt/secret.txt
sudo umount ~/mnt
```

## Step 2 — Launch Autopsy
```bash
sudo autopsy
```
It prints a URL like `http://localhost:9999/autopsy`. Open that in a browser (WSL forwards localhost to Windows). Leave the terminal running.

## Step 3 — In the Autopsy browser
1. **New Case** → name + investigator → **Add Host** → **Add Image** (`~/case.dd`).
2. **File Analysis** → `secret.txt` shows as *deleted*; recover it.
3. **Keyword Search** → search `confidential` → finds the hit.
4. **Timeline** → see when files were created/changed/deleted.
5. **Report** → add notes and generate a report.

## Reliable alternative — Sleuth Kit CLI
```bash
# File analysis: list files, deleted ones marked with *
fls -r case.dd

# Recover a deleted file by its inode number (from fls output, e.g. 5)
icat case.dd 5 > recovered_secret.txt
cat recovered_secret.txt

# Keyword search across the raw image
strings case.dd | grep -i "confidential"

# Timeline analysis
fls -r -m / case.dd > body.txt
mactime -b body.txt > timeline.txt
head timeline.txt
```

## What the commands do
- `fls -r <image>` — lists files recursively, including deleted ones (marked `*`).
- `icat <image> <inode>` — extracts the file at that inode.
- `mactime -b body.txt` — builds a readable activity timeline.

## Expected output
A forensic report covering recovered/deleted files, a timeline of activity, and keyword hits.

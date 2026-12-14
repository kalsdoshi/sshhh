# Experiment 2 — File Carving

## Aim
Use file-carving tools on storage media (USB drives, memory cards) to recover deleted or corrupted files.

## Tools
PhotoRec, Foremost, Scalpel, `dd`.

## Steps

**1. Make a practice image** (in WSL you can't read a raw USB, so carve from an image file):
```bash
# Create a small image, add files, delete one, then carve it back
dd if=/dev/zero of=~/usb.dd bs=1M count=20
mkfs.vfat ~/usb.dd
mkdir -p ~/mnt
sudo mount -o loop ~/usb.dd ~/mnt
sudo cp /usr/share/pixmaps/*.png ~/mnt/ 2>/dev/null
echo "recover me" | sudo tee ~/mnt/secret.txt
sudo rm ~/mnt/secret.txt
sudo umount ~/mnt
```
> On real Kali (not WSL) you would instead image the USB directly:
> `sudo dd if=/dev/sdb of=~/usb.dd bs=4M status=progress`

**2. Carve with PhotoRec** (interactive):
```bash
sudo photorec ~/usb.dd
# Select the image -> file types (optional) -> destination folder -> press C to start
```

**3. Carve with Foremost**:
```bash
foremost -t jpg,png,pdf,txt -i ~/usb.dd -o ~/foremost_out -v
cat ~/foremost_out/audit.txt     # summary of recovered files
```

**4. Carve with Scalpel**:
```bash
sudo nano /etc/scalpel/scalpel.conf   # uncomment the file types you want
scalpel ~/usb.dd -o ~/scalpel_out
```

**5. Compare** how many files each tool recovered.

## What the commands do
- `dd if=<src> of=<out> bs=4M status=progress` — bit-for-bit copy; shows progress.
- `foremost -t <types> -i <image> -o <dir>` — carves chosen file types into an output folder.
- `scalpel <image> -o <dir>` — carves files whose signatures are enabled in scalpel.conf.

## Expected output
Recovered files sorted into per-type folders, plus an audit summary showing how many files each tool carved.

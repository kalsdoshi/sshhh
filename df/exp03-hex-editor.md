# Experiment 3 — Hex Editor: Signatures & Byte Editing

## Aim
Open a file in a hex editor, identify its file signature, and manually edit bytes to observe the impact on the file structure.

## Tools
`xxd`, `ghex` / `hexedit` (Kali), HxD (Windows), Hex Fiend (macOS).

## Background — common signatures (magic numbers)
| Type | Hex signature | ASCII |
|------|--------------|-------|
| JPEG | `FF D8 FF` | ÿØÿ |
| PNG  | `89 50 4E 47` | .PNG |
| PDF  | `25 50 44 46` | %PDF |
| ZIP/DOCX | `50 4B 03 04` | PK.. |

## Steps

**1. Pick a sample file** (copy one so the original is safe):
```bash
cp /mnt/c/Users/Hitansh/Pictures/some.jpg ~/sample.jpg
```

**2. View the signature:**
```bash
xxd sample.jpg | head -n 2     # should start with ffd8 ffe0
file sample.jpg                # confirms: JPEG image data
```

**3. Corrupt the header** (break the signature on a copy):
```bash
cp sample.jpg broken.jpg
printf '\x00' | dd of=broken.jpg bs=1 seek=0 count=1 conv=notrunc
file broken.jpg                # now shows "data" — no longer a JPEG
```

**4. Restore the byte:**
```bash
printf '\xff' | dd of=broken.jpg bs=1 seek=0 count=1 conv=notrunc
file broken.jpg                # JPEG image data again
```

> GUI option: open the file in `ghex`, click a byte, type a new value, **Save**.

## What the commands do
- `xxd file | head -n 2` — shows the first 32 bytes as hex + ASCII.
- `printf '\x00' | dd of=... bs=1 seek=0 count=1 conv=notrunc` — overwrites exactly 1 byte at offset 0; `conv=notrunc` keeps the file size.

## Expected output
Changing the signature byte makes the file fail to open (shows as raw "data"); restoring it makes the file valid again — proving the role of magic numbers.

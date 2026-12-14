# Experiment 5 — File-Type Validation via Signatures

## Aim
Identify file signatures using a hex editor, then use them to validate file types and recover files without relying on file extensions.

## Tools
`xxd`, `hexdump`, `file`.

## Steps

**1. Gather files** with wrong or missing extensions into a folder.

**2. Read each file's header:**
```bash
for f in *; do echo "== $f =="; xxd "$f" | head -n 1; done
```

**3. Match the bytes to the signature table:**
| Hex | ASCII | Type |
|-----|-------|------|
| `89 50 4E 47` | .PNG | PNG |
| `25 50 44 46` | %PDF | PDF |
| `50 4B 03 04` | PK.. | ZIP/DOCX/XLSX |
| `FF D8 FF` | ÿØÿ | JPEG |
| `4D 5A` | MZ | EXE |

**4. Validate with `file`** (reads content, ignores the extension):
```bash
file *
```

**5. Check just the first bytes of one file:**
```bash
xxd -l 8 unknown_file
```

**6. Rename files** back to their correct extension based on the true type.

## What the commands do
- `for f in *; do ... done` — loops over every file and prints its first hex line.
- `file *` — reports the real type of every file from its content.
- `xxd -l 8 <file>` — shows only the first 8 bytes (enough to read the magic number).

## Expected output
A mapping of each unknown file to its true type (from its signature), with files renamed to the correct extension — including detecting mismatches (e.g. an `.exe` disguised as `.jpg`).

# Experiment 6 — Static Data Acquisition (FTK Imager)

## Aim
Perform static (dead-box) data acquisition from a Windows OS.

## Tools
FTK Imager (Windows app), write blocker, MD5/SHA-1 hashing.

> **Note:** FTK Imager is Windows-only — do this experiment on a Windows PC, not in WSL/Kali. A Linux equivalent using `dcfldd` is given at the end.

## Steps (FTK Imager on Windows)

**1.** Attach the source drive through a **write blocker** (so the evidence can't be changed).

**2.** Open FTK Imager → **File → Create Disk Image**.

**3.** Choose the source type:
- **Physical Drive** = whole disk
- **Logical Drive** = one partition

**4.** Choose image format: **E01** (Expert Witness — supports metadata + compression).

**5.** Fill in evidence info: case number, examiner, description.

**6.** Set the destination folder and tick **"Verify images after they are created."**

**7.** Click **Start.** FTK images the drive and computes hashes.

**8.** Add the resulting `.E01` as an evidence item to browse the files.

## Expected result
```
MD5  checksum : d41d8cd9... : verified
SHA1 checksum : da39a3ee... : verified
Image Verification Results: MATCH (source == image)
```
A verified forensic image with matching source/image hashes — proving an unaltered acquisition.

## Linux equivalent (reference)
```bash
sudo dcfldd if=/dev/sdb of=~/case.dd hash=md5,sha256 \
     hashlog=~/case_hashes.txt bs=4M
```
This images the drive while computing and logging MD5 + SHA-256, the same integrity idea FTK Imager uses.

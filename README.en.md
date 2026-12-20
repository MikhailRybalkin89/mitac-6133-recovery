# MiTAC 6133 · BIOS R1.16

[Русский](README.md) · **English** · [Version history](VERSIONS.md)

The laptop stopped at Starting MIFLASH. We used the floppy recovery loader to read the BIOS and repair one sector. After V18 the machine passed POST, reported a 633 MHz Celeron, 32 MiB RAM and 4 MiB VRAM, and entered Setup with F2 after the keyboard was connected. OS installation was outside this test.

## Downloads

* [Repaired BIOS, 512 KiB](bios/MiTAC-6133-repaired-512K.bin) — complete chip image. One bit differs from the original V10 read at file offset 0x681A7 (0x0B → 0x09). File CRC32 is 381F830F. [SHA-256 checksums](SHA256SUMS.txt).
* [V10](tools/V10.zip) — dump utility. FULL512.BIN inside this ZIP is a marker template. **Never flash the template.**
* [V20R](tools/V20R.zip) — ten reads with checksums and seven sample bytes. If readings vary, stop before writing and check the chip independently.

## Floppy workflow

These programs run under the MiTAC 6133 emergency loader. Do not run them in DOS or Windows. Only the board described here was tested. Keep independent backups before modifying the flash. Use one version per floppy.

1. For V10 use a dedicated empty, tested, writable 1.44 MB FAT12 floppy. Copy MIFLASH.COM first, then FULL512.BIN from V10 as a contiguous file, both in the root directory. The tool writes raw floppy sectors.
2. Start the laptop in recovery mode with the floppy inserted. Wait for DONE 1024/1024 VERIFIED. Treat any failed run as incomplete.
3. Save the resulting FULL512.BIN on another computer under a new name. Prepare a fresh template for another read and compare the copies byte for byte. R diagnostics only require the corresponding MIFLASH.COM.

## Warning • V18 writes flash automatically

[V18 write archive](tools/V18-WRITE.zip) was built to resume our interrupted repair on a SyncMOS F29C51004T with ID 4003. It writes without prompting once checks pass. It embeds one 1024-byte sector at 0x68000–0x683FF and expects at least 26 matching leading bytes followed by erased FF bytes, or a completed sector. It performs no erase and cannot flash a complete image. Do not erase a sector to run V18. A failed operation can leave the board unbootable.

The second chip produced inconsistent reads. Recovery remains unconfirmed. Other board revisions are untested. Original firmware rights remain with their respective holders.

## Offline verification

In a Python 3.11 virtual environment run `python -m pip install keystone-engine==0.9.2` followed by `python verify.py`. This assembles [src](src) in memory, compares the results with the archives and verifies SHA-256 checksums. No hardware access is required.

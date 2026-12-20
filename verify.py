"""Reassemble in memory and compare every shipped byte. No hardware access."""
from pathlib import Path
import struct
import zipfile
import hashlib
from keystone import Ks, KS_ARCH_X86, KS_MODE_16

root = Path(__file__).resolve().parent
ks = Ks(KS_ARCH_X86, KS_MODE_16)
for source in sorted((root / "src").glob("*.asm")):
    code, data = source.read_text(encoding="utf-8").split("; DATA")
    buf = bytearray(ks.asm(code)[0])
    # Patch two 16-bit far jump offsets relative to the 0100h load address.
    for marker in (0x91, 0x92):
        pos = buf.index(bytes([0xEA, marker, marker]))
        struct.pack_into("<H", buf, pos + 1, 0x100 + pos + 5)
    buf.extend(ks.asm(data)[0])
    with zipfile.ZipFile(root / "tools" / (source.stem + ".zip")) as package:
        if buf != package.read("MIFLASH.COM"):
            raise ValueError(source.name)
        if source.stem == "V10":
            template = b"".join(struct.pack("<I", 0x521DF9CE ^ i)*128 for i in range(1024))
            if template != package.read("FULL512.BIN"):
                raise ValueError("Invalid V10 template")
    print(source.stem, len(buf), "OK")
for line in (root / "SHA256SUMS.txt").read_text().splitlines():
    digest, filename = line.split("  ", 1)
    if hashlib.sha256((root / filename).read_bytes()).hexdigest() != digest:
        raise ValueError(filename)
print("SHA256 OK")

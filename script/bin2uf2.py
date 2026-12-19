# SPDX-License-Identifier: BSD-3-Clause
"""Wrap a raw firmware image in UF2 blocks (format: github.com/microsoft/uf2)."""
import struct, sys

MAGIC0, MAGIC1, MAGIC_END = 0x0A324655, 0x9E5D5157, 0x0AB16F30
FLAG_FAMILY = 0x00002000
FAMILY_NRF52840 = 0xADA52840
CHUNK = 256

def convert(data: bytes, base: int) -> bytes:
    data += b"\xff" * (-len(data) % CHUNK)
    n = len(data) // CHUNK
    out = bytearray()
    for i in range(n):
        hdr = struct.pack("<8I", MAGIC0, MAGIC1, FLAG_FAMILY, base + i * CHUNK,
                          CHUNK, i, n, FAMILY_NRF52840)
        payload = data[i * CHUNK:(i + 1) * CHUNK].ljust(476, b"\x00")
        out += hdr + payload + struct.pack("<I", MAGIC_END)
    return bytes(out)

if __name__ == "__main__":
    src, base, dst = sys.argv[1], int(sys.argv[2], 0), sys.argv[3]
    blob = convert(open(src, "rb").read(), base)
    open(dst, "wb").write(blob)
    print(f"{dst}: {len(blob) // 512} blocks, 0x{base:x}-0x{base + len(blob) // 512 * CHUNK:x}")

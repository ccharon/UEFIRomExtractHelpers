#!/usr/bin/env python3

def extract_efi_images(data: bytes) -> list[tuple[int, int]]:
    """
    Search the given bytes for EFI images and return a list of (offset, size) tuples.

    Looks for the ROM header `0x55 0xAA`, reads the 2-byte length at +2 (little-endian,
    multiplied by 0x200) and checks the 4-byte identifier at +4 as a little-endian value
    equal to 0x0EF1.

    :returns: List of tuples containing (offset, size) of each found EFI image.
    """
    results = []
    position = 0
    while True:
        offset = data.find(b'\x55\xAA', position)
        if offset == -1:
            break

        # need at least length (2) + signature (4) bytes
        if offset + 8 > len(data):
            break

        size_le = data[offset + 2: offset + 4]
        if len(size_le) < 2:
            break

        size = int.from_bytes(size_le, 'little') * 0x200

        # read 4-byte identifier at +4 and compare to hex literal 0x0EF1
        identifier = int.from_bytes(data[offset + 4: offset + 8], 'little')
        if identifier == 0x0EF1:
            size = min(size, len(data) - offset)
            results.append((offset, size))
            position = offset + max(size, 1)

        else:
            position = offset + 1

    return results


def main(argv) -> int:
    from pathlib import Path

    if len(argv) != 1:
        print("Usage: `extract_efi.py` `file.rom`")
        return 1

    path = Path(argv[0])
    if not path.is_file():
        print(f"File ` {path} ` not found")
        return 2

    data = path.read_bytes()
    found = extract_efi_images(data)
    if not found:
        print("No EFI image found")
        return 0

    for idx, (offset, size) in enumerate(found, start=1):
        out = Path(f"{path.stem}{idx}.efi")
        out.write_bytes(data[offset:offset+size])
        print(f"Wrote {out} (offset 0x{offset:X}, size {size} bytes)")

    return 0

if __name__ == "__main__":
    import sys
    sys.exit(main(sys.argv[1:]))

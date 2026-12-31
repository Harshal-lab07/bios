#!/usr/bin/env python3
"""UEFI Variable extractor for BIOS ROM images.

Extracts and dumps UEFI NVRAM variables from BIOS firmware images.
Useful for analyzing BIOS settings, passwords, and boot configurations.
"""

import struct
import json
import sys
from pathlib import Path


def extract_variables(rom_path: Path, output_path: Path = None) -> dict:
    """Extract UEFI variables from a BIOS ROM image."""
    with open(rom_path, "rb") as f:
        data = f.read()

    variables = []
    offset = 0

    while offset < len(data) - 20:
        try:
            # UEFI Variable Header format:
            # +0: Guid (16 bytes)
            # +16: Attributes (4 bytes)
            # +20: DataSize (4 bytes)
            # +24: NameSize (4 bytes)
            # +28: VariableName (variable length, null-terminated)

            if offset + 28 > len(data):
                break

            guid = data[offset:offset + 16]
            attributes = struct.unpack("<I", data[offset + 16:offset + 20])[0]
            data_size = struct.unpack("<I", data[offset + 20:offset + 24])[0]
            name_size = struct.unpack("<I", data[offset + 24:offset + 28])[0]

            # Sanity checks
            if data_size > 10_000_000 or name_size > 1000:
                offset += 1  # Skip byte and try next
                continue

            # Read variable name (null-terminated)
            name_start = offset + 28
            name_end = name_start
            while name_end < len(data) and data[name_end:name_end + 1] != b"\x00" and (name_end - name_start) < name_size + 10:
                name_end += 1

            var_name = data[name_start:name_end].split(b"\x00")[0].decode("utf-16-le", errors="ignore")
            # Clean up the name
            var_name = var_name.replace("\x00", "").strip()

            # Read variable data if data_size > 0
            var_data = None
            if data_size > 0 and offset + 28 + name_size + 4 <= len(data):
                var_data_start = offset + 28 + name_size + 4
                var_data_end = var_data_start + data_size
                if var_data_end <= len(data):
                    var_data = data[var_data_start:var_data_end].hex()

            variables.append({
                "offset": offset,
                "guid": guid.hex(),
                "attributes": attributes,
                "data_size": data_size,
                "name_size": name_size,
                "name": var_name,
                "data": var_data,
            })

            # Move past this variable (header + name + data alignment)
            name_padded = (name_size + 1 + 3) & ~3  # pad to 4-byte boundary
            offset = offset + 28 + name_size + 4 + data_size + name_padded

        except (struct.error, IndexError):
            offset += 1
            continue

    # Sort by offset
    variables.sort(key=lambda v: v["offset"])

    result = {
        "total_variables": len(variables),
        "variables": variables,
    }

    if output_path:
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2, default=str)

    return result


def format_variable_for_display(var: dict) -> str:
    """Format a variable for human-readable display."""
    lines = [
        f"  Variable: {var['name']}",
        f"    GUID: {var['guid']}",
        f"    Attributes: 0x{var['attributes']:08X}",
        f"    Offset: 0x{var['offset']:X}",
        f"    DataSize: {var['data_size']} bytes",
    ]

    if var["data"]:
        lines.append(f"    Data({var['data_size']} bytes): {var['data'][:100]}{'...' if len(var['data']) > 100 else ''}")

    if var["attributes"] & 0x01:
        lines.append("    --- RT (Runtime) ---")
    if var["attributes"] & 0x02:
        lines.append("    --- NV (Non-volatile) ---")
    if var["attributes"] & 0x04:
        lines.append("    --- BOOT_SERVICE_ACCESS ---")
    if var["attributes"] & 0x08:
        lines.append("    ---2 (SMM) ---")

    return "\n".join(lines)


def main():
    if len(sys.argv) < 2:
        print("Usage: python extract_variables.py <path_to_bios.rom> [output.json]")
        sys.exit(1)

    rom_path = Path(sys.argv[1])
    output_path = Path(sys.argv[2]) if len(sys.argv) > 2 else None

    if not rom_path.exists():
        print(f"Error: File not found: {rom_path}")
        sys.exit(1)

    print(f"=== UEFI Variable Extraction: {rom_path.name} ===\n")

    result = extract_variables(rom_path, output_path)

    print(f"[+] Found {result['total_variables']} UEFI variables\n")

    for i, var in enumerate(result["variables"][:20], 1):  # Show first 20
        print(f"[{i}] {format_variable_for_display(var)}")
        print()

    if len(result["variables"]) > 20:
        print(f"... and {len(result['variables']) - 20} more variables")
        print(f"  Full output saved to: {output_path}")

    print("\n=== Extraction Complete ===")


if __name__ == "__main__":
    main()
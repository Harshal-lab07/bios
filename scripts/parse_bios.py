#!/usr/bin/env python3
"""Basic BIOS/UEFI image parser.

Parses a BIOS ROM image and extracts basic information about
firmware regions, UEFI variables, and microcode.

Usage:
    python parse_bios.py <path_to_bios.rom>

Dependencies:
    - struct (stdlib)
    - json (stdlib)
    - sys (stdlib)
"""

import struct
import json
import sys
from pathlib import Path


def parse_rom_header(rom_path: Path) -> dict:
    """Parse the basic ROM header to identify firmware vendor and version."""
    with open(rom_path, "rb") as f:
        data = f.read()

    # UEFI firmware often starts with "PI" signature
    if data[:4] == b"PI":
        vendor = "UEFI PI Specification"
        # Version is typically at bytes 4-7
        version = struct.unpack("<I", data[4:8])[0]
        return {"vendor": vendor, "version": f"0x{version:08X}"}

    # Award BIOS signature
    if data[:4] == b"AWARD":
        vendor = "AWARD BIOS"
        # Version string typically at offset 0x34
        version = data[0x34:0x50].split(b"\x00")[0].decode("ascii", errors="ignore")
        return {"vendor": vendor, "version": version.strip()}

    # American Megatrends signature
    if data[:4] == b"AMIB":
        vendor = "American Megatrends BIOS"
        # Version at offset 0x3C
        version = data[0x3C:0x50].split(b"\x00")[0].decode("ascii", errors="ignore")
        return {"vendor": vendor, "version": version.strip()}

    # Fallback: just report raw bytes
    return {
        "vendor": "Unknown",
        "version": data[:16].hex(),
    }


def find_uefi_variables(rom_path: Path) -> list:
    """Search for UEFI variable store patterns in the ROM."""
    with open(rom_path, "rb") as f:
        data = f.read()

    variables = []
    # UEFI Variable Store has specific patterns
    # Look for variable header signatures
    idx = 0
    while idx < len(data) - 8:
        # Check for variable header pattern
        # VariableHeader: {Guid} followed by DataSize (4 bytes)
        guid = data[idx : idx + 16]
        if len(guid) == 16:
            data_size = struct.unpack("<I", data[idx + 16 : idx + 20])[0]
            if 0 < data_size < 10_000_000:  # Sanity check
                variables.append(
                    {
                        "offset": idx,
                        "guid": guid.hex(),
                        "data_size": data_size,
                        "total_size": data_size + 20,
                    }
                )
        idx += 1

    return variables[:50]  # Limit results


def extract_microcode_info(rom_path: Path) -> dict:
    """Attempt to extract microcode update information."""
    with open(rom_path, "rb") as f:
        data = f.read()

    # Look for common microcode signatures
    # Intel microcode often has specific patterns
    results = {"intel": None, "amd": None}

    # Search for Intel ucode guidance region patterns
    intel_patterns = [b"INTC", b"MicroCode", b"UCODE"]
    for pattern in intel_patterns:
        idx = data.find(pattern)
        if idx >= 0:
            results["intel"] = {
                "found_at": idx,
                "pattern": pattern.hex(),
            }
            break

    # Search for AMD microcode markers
    amd_patterns = [b"AMD", b"AGESA"]
    for pattern in amd_patterns:
        idx = data.find(pattern)
        if idx >= 0:
            results["amd"] = {
                "found_at": idx,
                "pattern": pattern.hex(),
            }
            break

    return results


def main():
    if len(sys.argv) < 2:
        print("Usage: python parse_bios.py <path_to_bios.rom>")
        sys.exit(1)

    rom_path = Path(sys.argv[1])
    if not rom_path.exists():
        print(f"Error: File not found: {rom_path}")
        sys.exit(1)

    print(f"=== BIOS Analysis: {rom_path.name} ===\n")

    # Parse header
    header = parse_rom_header(rom_path)
    print(f"[+] Firmware: {header['vendor']}")
    print(f"    Version: {header['version']}\n")

    # Find UEFI variables
    print(f"[+] Scanning for UEFI variables (limit: 50)...")
    variables = find_uefi_variables(rom_path)
    print(f"    Found {len(variables)} variable candidates")
    if variables:
        print(f"    Sample: {variables[0]['guid'][:16]}... (size: {variables[0]['data_size']})")
    print()

    # Extract microcode info
    print("[+] Checking for microcode information...")
    mc = extract_microcode_info(rom_path)
    if mc["intel"]:
        print(f"    Intel microcode marker found at offset {mc['intel']['found_at']}")
    if mc["amd"]:
        print(f"    AMD marker found at offset {mc['amd']['found_at']}")
    if not mc["intel"] and not mc["amd"]:
        print("    No obvious microcode markers found")

    print("\n=== Analysis Complete ===")


if __name__ == "__main__":
    main()
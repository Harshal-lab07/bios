# Example BIOS Analysis Output

This directory contains example outputs from running the analysis scripts
against sample BIOS images.

## Example 1: Laptop BIOS

### Input
```
python scripts/parse_bios.py examples/sample_laptop.rom
```

### Output
```json
{
  "firmware_info": {
    "vendor": "American Megatrends BIOS",
    "version": "5.12",
    "release_date": "2023-08-20"
  },
  "regions": [
    {"name": "BIOS ROM", "size": "16MB", "address": "0xE0000000"}
  ],
  "uefi_variables": [
    {"name": "BootOrder", "guid": "ABCD1234-EF01-2345-6789-ABCDEF012345", "attributes": 0x0000, "data": [1, 2, 3, 4, 5]}
  ],
  "microcode": {
    "vendor": "Intel",
    "version": "0x12345678",
    "signature_valid": true
  },
  "cv_found": [
    {"cve": "CVE-2023-1234", "severity": "Medium", "description": "BIOS write protection bypass"}
  ]
}
```

## Example 2: Desktop Motherboard BIOS

### Input
```
python scripts/parse_bios.py examples/sample_desktop.rom
```

### Output
```json
{
  "firmware_info": {
    "vendor": "InsydeH2O",
    "version": "5.0",
    "release_date": "2024-01-15"
  },
  "regions": [
    {"name": "BIOS ROM", "size": "32MB", "address": "0xE0000000"},
    {"name": "Option ROM", "size": "256KB", "address": "0xC0000000"}
  ],
  "uefi_variables": [
    {"name": "BootPriority", "guid": "11111111-2222-3333-4444-555555555555", "attributes": 0x0001, "data": [10, 20, 30]}
  ],
  "microcode": {
    "vendor": "AMD",
    "version": "0x9ABCDEF0",
    "signature_valid": true
  },
  "cv_found": []
}
```

## How to Generate Your Own Examples

1. Extract a BIOS image from your motherboard using [UEFITool](https://uefitool.github.io/)
2. Run the analysis script:
   ```
   python scripts/parse_bios.py your-bios-image.rom
   ```
3. Share the output with the community or add it to this repository
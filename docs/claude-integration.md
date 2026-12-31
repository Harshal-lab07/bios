# Claude Code Integration Guide

This repository is designed to work seamlessly with Claude Code for automated BIOS/UEFI firmware analysis. Here's how to get the most out of it:

## Getting Started with Claude Code

1. **Add the repository to Claude Code's context**:
   - Share the repository directory with Claude Code
   - Or reference specific files using file paths

2. **Available prompts and workflows**:

### BIOS Parsing Prompt
```
/analyze_bios /path/to/bios.rom
```
This prompts Claude to:
- Parse the BIOS/UEFI image structure
- Identify firmware regions (BIOS, EC, Option ROMs)
- Extract UEFI variables and descriptors
- List installed drivers and option ROMs

### UEFI Variable Analysis Prompt
```
/extract_variables /path/to/bios.rom
```
This prompts Claude to:
- Dump all UEFI NVRAM variables
- Parse variable names, GUIDs, and data
- Identify locked vs. writable variables
- Look for suspicious or unusual variable configurations

### Microcode Analysis Prompt
```
/analyze_microcode /path/to/bios.rom
```
This prompts Claude to:
- Extract Intel/AMD microcode version
- Check for signature validness
- Identify microcode update regions
- Compare against latest available microcode

### CVE Cross-Reference Prompt
```
/check_cves /path/to/bios.rom
```
This prompts Claude to:
- Search known BIOS/UEFI CVEs related to findings
- Flag vulnerable code paths or configurations
- Recommend mitigations and patches

## Custom Workflows

Create custom workflows by combining these prompts:

```
/workflow full-analysis /path/to/bios.rom
```
Runs: BIOS parsing → Variable extraction → Microcode analysis → CVE check

## Expected Output Format

When working with Claude Code, expect and provide output in this structured format:

```json
{
  "firmware_info": {
    "vendor": "Intel/AMI/etc.",
    "version": "1.2.3",
    "release_date": "2024-01-15"
  },
  "regions": [
    {"name": "BIOS ROM", "size": "16MB", "address": "0xE0000000"}
  ],
  "uefi_variables": [
    {"name": "BootOrder", "guid": "...", "attributes": 0x0000, "data": [...]}
  ],
  "microcode": {
    "vendor": "Intel",
    "version": "0x12345678",
    "signature_valid": true
  },
  "cv_found": [
    {"cve": "CVE-2024-XXXX", "severity": "High", "description": "..."}
  ]
}
```

## Tips for Best Results

- **Provide context**: Include BIOS version, motherboard model, and any known issues
- **Share outputs**: Post Claude's analysis back to the repository for future reference
- **Iterate**: Use Claude's feedback to refine scripts and improve extraction
- **Batch processing**: For multiple BIOS images, use the workflow prompts
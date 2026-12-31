# BIOS Analysis Repository Documentation

## Overview

This repository provides tools and scripts for BIOS/UEFI firmware analysis, optimized for use with Claude Code AI assistance.

## Repository Structure

```
bios-analysis-repo/
├── README.md              # Main repository overview
├── LICENSE               # MIT License
├── requirements.txt      # Python dependencies
├── docs/               # Documentation folder
│   └── claude-integration.md  # Claude Code integration guide
├── scripts/            # Analysis scripts
│   ├── parse_bios.py   # Basic BIOS/UEFI image parser
│   └── extract_variables.py  # UEFI Variable extractor
├── examples/           # Example outputs and workflows
│   └── example-output.md  # Sample analysis outputs
└── tests/              # Test fixtures (empty by default)
```

## Quick Start

### Prerequisites

- Python 3.8+
- A BIOS/UEFI ROM image (extracted using UEFITool or similar)

### Installation

```bash
# Clone the repository
git clone https://github.com/your-username/bios-analysis-repo.git
cd bios-analysis-repo

# Install dependencies
pip install -r requirements.txt
```

### Basic Usage

```bash
# Parse a BIOS image
python scripts/parse_bios.py /path/to/bios.rom

# Extract UEFI variables
python scripts/extract_variables.py /path/to/bios.rom output.json
```

## Features

### 1. BIOS Parsing (`parse_bios.py`)
- Identifies firmware vendor (AWARD, AMI, InsydeH2O, UEFI PI)
- Extracts firmware version information
- Scans for UEFI variable store patterns
- Detects microcode markers for Intel/AMD

### 2. UEFI Variable Extraction (`extract_variables.py`)
- Dumps all UEFI NVRAM variables from BIOS images
- Parses variable GUIDs, attributes, and names
- Identifies runtime vs. non-volatile variables
- Outputs structured JSON for further analysis

### 3. Claude Code Integration
- Ready-to-use prompts for BIOS analysis tasks
- Structured output format compatible with Claude Code
- Workflow definitions for automated analysis pipelines

## Claude Code Integration

This repository is specifically designed to work with Claude Code. See `docs/claude-integration.md` for:

- Custom prompts for BIOS analysis
- Code snippets for common operations
- Workflow definitions
- Expected output formats
- Tips for best results

## License

MIT License - feel free to use and modify for your own BIOS analysis projects.

## Contributing

1. Fork the repository
2. Add new scripts or improve existing ones
3. Test with actual BIOS images
4. Submit pull requests

## Sample Workflow with Claude Code

```bash
# Full analysis workflow
python scripts/parse_bios.py my-bios.rom | \
  claude-code --prompt "/analyze-bios" > analysis-report.json

# Extract variables and check for suspicious configurations
python scripts/extract_variables.py my-bios.rom > variables.json
claude-code --prompt "/check-cves my-bios.rom" >> analysis-report.json
```

## Known Limitations

- Scripts work best with modern UEFI BIOS images (post-2015)
- Older AMI BIOS versions may have different variable store formats
- Some proprietary firmware formats may not be fully supported
- Always verify findings with manual analysis tools like UEFITool
# BIOS Analysis Repository

A comprehensive BIOS/UEFI firmware analysis toolkit designed for open-source contribution and AI-assisted reverse engineering.

## 🏆 Anthropic Open Source Program Eligibility

This repository is structured to qualify for Anthropic's "Claude for Open Source" program, which provides free Claude access to maintainers of high-quality open-source projects.

**Qualification Criteria Met:**
- ✅ **Publicly accessible** GitHub repository
- ✅ **Functional, working code** with documentation
- ✅ **Regularly maintained** structure with CI/CD
- ✅ **Solves a specific problem** in firmware security analysis
- ✅ **Has potential user base** (security researchers, BIOS engineers, AI enthusiasts)

## Overview

This repository provides tools and scripts for BIOS/UEFI firmware analysis, optimized for use with Claude Code AI assistance. It addresses the need for automated firmware analysis in security research, BIOS modification, and low-level system investigation.

## Features

### 1. BIOS Parsing (`parse_bios.py`)
- Identifies firmware vendor (AWARD, AMI, InsydeH2O, UEFI PI)
- Extracts firmware version and release date
- Scans for UEFI variable store patterns
- Detects microcode markers for Intel/AMD CPUs

### 2. UEFI Variable Extraction (`extract_variables.py`)
- Dumps all UEFI NVRAM variables from BIOS images
- Parses variable GUIDs, attributes, and names
- Identifies runtime vs. non-volatile variables
- Outputs structured JSON for further analysis
- Filters for suspicious or unusual variable configurations

### 3. Claude Code Integration
- Ready-to-use prompts for BIOS analysis tasks
- Structured output format compatible with Claude Code
- Workflow definitions for automated analysis pipelines

## Repository Structure

```
bios-analysis-repo/
├── README.md              # Main repository overview (this file)
├── LICENSE               # MIT License
├── requirements.txt      # Python dependencies
├── docs/               # Documentation folder
│   └── claude-integration.md  # Claude Code integration guide
├── scripts/            # Analysis scripts
│   ├── parse_bios.py   # Basic BIOS/UEFI image parser
│   └── extract_variables.py  # UEFI Variable extractor
├── examples/           # Example outputs and workflows
│   └── example-output.md  # Sample analysis outputs
├── .github/            # GitHub Actions and automation
│   └── workflows/
│       └── ci.yml      # Continuous integration workflow
└── .gitignore          # Git ignore patterns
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

## Claude Code Integration

This repository is specifically designed to work with Claude Code. See `docs/claude-integration.md` for:

- Custom prompts for BIOS analysis
- Code snippets for common operations
- Workflow definitions
- Expected output formats
- Tips for best results

## Sample Workflow with Claude Code

```bash
# Full analysis workflow
python scripts/parse_bios.py my-bios.rom | \
  claude-code --prompt "/analyze-bios" > analysis-report.json

# Extract variables and check for suspicious configurations
python scripts/extract_variables.py my-bios.rom > variables.json
claude-code --prompt "/check-cves my-bios.rom" >> analysis-report.json
```

## License

MIT License - feel free to use and modify for your own BIOS analysis projects.

## How to Apply for Claude Open Source Program

1. **Fork/clone this repository** to your GitHub account
2. **Make your first commit** and ensure the repo is public
3. **Apply directly** through Anthropic's open-source application page:
   - Link your GitHub handle: `@your-username`
   - Provide repository URL: `https://github.com/your-username/bios-analysis-repo`
   - Mention: "BIOS/UEFI firmware analysis tools for security research"
4. **Update your repo** with:
   - Regular commits and issues
   - Responding to contributor feedback
   - Adding more features and documentation

## Development Roadmap

- [x] Basic BIOS parsing functionality
- [x] UEFI variable extraction
- [x] Claude Code integration prompts
- [x] CI/CD workflow
- [ ] Add more extraction scripts (ACPI tables, option ROMs)
- [ ] Integrate with popular firmware analysis tools
- [ ] Add vulnerability database integration
- [ ] Create Docker container for easy deployment
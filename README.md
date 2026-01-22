cat > README.md <<'EOF'
# Receipt Extractor (A1220 Lab 1)

## Overview
This command-line application processes a directory of receipt images. For each receipt, it calls a language model to extract:
- receipt date
- total amount
- vendor name
- category (from a predefined list)

The output is printed as a JSON dictionary mapping each receipt filename to the extracted fields.

## Setup
Create and activate a virtual environment:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip

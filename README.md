# A05-Scanner

OWASP A05 Security Misconfiguration Testing Tool

## Features
- Security Headers Analysis
- Directory & File Enumeration
- Information Disclosure Detection
- HTML/JSON Reports

## Installation
```bash
# Clone repository
git clone https://github.com/ATHULSAYAND/a05-scanner.git
cd a05-scanner

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Usage
```bash
# Activate virtual environment first!
source venv/bin/activate

# Basic scan
python3 a05scan.py -u https://example.com

# Full scan
python3 a05scan.py -u https://example.com --full

# Specific modules
python3 a05scan.py -u https://example.com --headers --dirs

# Generate HTML report
python3 a05scan.py -u https://example.com --full -o html
```

## Legal
Only test systems you own or have permission to test.

## License
MIT License

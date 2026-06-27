# XML Patent Parser - Tutorial

## Description
This project serves as a foundational tutorial for parsing XML files using Python's built-in `xml.etree.ElementTree` module. The script reads a sample patent XML file containing two patents and extracts bibliographic metadata and claim data into a structured CSV file.

## Requirements
- Python 3
- xml.etree.ElementTree library (built-in)
- csv library (built-in)

## Installation
No installation required. Both `xml.etree.ElementTree` and `csv` are built into Python 3. No pip installs needed.

## Setup
1. Place `xml_practice.py` and `patents.xml` in the same directory
2. Run the script from that directory

## How to Run
After setup, navigate to the project folder and run the command below.

## Commands
```bash
python3 xml_practice.py
```

## Output
Generates `patent_output.csv` with the following fields:
- publication_id
- title
- filing_date
- applicant
- inventor
- claim_number
- claim_type
- claim_text

## Current Limitations
- Handles single inventor per patent only
- Designed for flat, predictable XML structure
- Sample data only, not production-ready

## Future Improvements
- Add support for multiple inventors
- Add error handling for missing fields
- Extend to read from multiple XML files

## Acknowledgements
- Built with guidance and assistance from Claude AI.
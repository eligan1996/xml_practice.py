import xml.etree.ElementTree as ET
import csv

# Load and parse the XML file from disk
tree = ET.parse("patents.xml")
root = tree.getroot()

# Open output CSV and write header row
with open("patent_output.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["publication_id", "title", "filing_date", "applicant", "inventor", "claim_number", "claim_type", "claim_text"])

    # Loop through each patent in the collection
    for patent in root.findall("patent"):
        
        # Extract bibliographic metadata
        publication_id = patent.find("bibliographic_data/publication_id").text
        title = patent.find("bibliographic_data/title").text
        filing_date = patent.find("bibliographic_data/filing_date").text
        applicant = patent.find("parties/applicant").text
        inventor = patent.find("parties/inventor").text
        
        # Write one row per claim, repeating patent-level fields
        for claim in patent.findall("claims/claim"):
            writer.writerow([
                publication_id,
                title,
                filing_date,
                applicant,
                inventor,
                claim.get("number"),
                claim.get("type"),
                claim.text
            ])

print("Done! Check patent_output.csv")
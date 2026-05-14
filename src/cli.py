import argparse
import json
from .incident_extractor import extract_incident_data


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract incident data from raw OCR text.")
    parser.add_argument("input", help="Path to OCR text file or '-' to read from stdin")
    args = parser.parse_args()

    if args.input == "-":
        ocr_text = "".join(line for line in __import__("sys").stdin)
    else:
        with open(args.input, "r", encoding="utf-8") as input_file:
            ocr_text = input_file.read()

    incident_data = extract_incident_data(ocr_text)
    print(json.dumps({
        "incident_details": {
            "incident_id": incident_data.incident_id,
            "date": incident_data.date,
            "time": incident_data.time,
            "location": incident_data.location,
            "incident_type": incident_data.incident_type,
            "description": incident_data.description,
            "persons_involved": incident_data.persons_involved,
            "equipment_involved": incident_data.equipment_involved,
            "severity_level": incident_data.severity_level,
        },
        "why_why_analysis": incident_data.why_why_analysis,
        "root_cause": incident_data.root_cause,
        "actions": {
            "immediate_action": incident_data.immediate_action,
            "preventive_action": incident_data.preventive_action,
            "responsible_department": incident_data.responsible_department,
        },
    }, indent=2))


if __name__ == "__main__":
    main()

from src.incident_extractor import extract_incident_data


def test_extracts_sample_ocr_text():
    ocr_text = (
        "Incident Report ID: IR-2024-091\n"
        "Date: 12/06/2024\n"
        "Time: 14:35\n"
        "Location: Boiler Unit-2, Thermal Plant\n"
        "Incident Type: Fire\n\n"
        "Description: Minor fire observed near insulation due to oil leakage.\n"
        "Operator Ravi Kumar noticed smoke and activated alarm.\n\n"
        "Persons Involved: Ravi Kumar\n"
        "Equipment Involved: Boiler insulation, oil pipeline\n"
        "Severity: Medium\n\n"
        "Action Taken: Fire extinguished using CO2 extinguisher.\n"
        "Maintenance team informed.\n"
    )

    result = extract_incident_data(ocr_text)

    assert result.incident_id == "IR-2024-091"
    assert result.date == "12/06/2024"
    assert result.time == "14:35"
    assert result.location == "Boiler Unit-2, Thermal Plant"
    assert result.incident_type == "Fire"
    assert result.description.startswith("Minor fire observed near insulation due to oil leakage")
    assert result.persons_involved == "Ravi Kumar"
    assert result.equipment_involved == "Boiler insulation, oil pipeline"
    assert result.severity_level == "Medium"
    assert result.root_cause == "oil leakage"
    assert result.immediate_action == "Fire extinguished using CO2 extinguisher."

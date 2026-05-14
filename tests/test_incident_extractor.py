import pytest
from src.incident_extractor import extract_incident_data


def test_extract_incident_data_returns_default_values():
    ocr_text = ""
    result = extract_incident_data(ocr_text)

    assert result.incident_id == "NULL"
    assert result.date == "NULL"
    assert result.why_why_analysis["why_1"] == "NULL"


def test_extract_incident_data_from_partial_text():
    ocr_text = "Incident ID: ABC123\nLocation: Unit A\nSeverity: High"
    result = extract_incident_data(ocr_text)

    assert result.incident_id == "ABC123"
    assert result.location == "Unit A"
    assert result.severity_level == "High"
    assert result.incident_type == "NULL"

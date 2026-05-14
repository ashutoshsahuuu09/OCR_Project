import json
from web.app import app


def test_extract_endpoint_returns_structured_data():
    client = app.test_client()
    response = client.post(
        "/extract",
        data=json.dumps({"ocr_text": "Incident Report ID: IR-2024-091\nDate: 12/06/2024\nTime: 14:35\nLocation: Boiler Unit-2, Thermal Plant\nIncident Type: Fire\nDescription: Minor fire observed near insulation due to oil leakage.\nPersons Involved: Ravi Kumar\nEquipment Involved: Boiler insulation, oil pipeline\nSeverity: Medium\nAction Taken: Fire extinguished using CO2 extinguisher."}),
        content_type="application/json",
    )

    assert response.status_code == 200
    data = response.get_json()

    assert data["incident_details"]["incident_id"] == "IR-2024-091"
    assert data["incident_details"]["severity_level"] == "Medium"
    assert data["root_cause"] == "oil leakage"

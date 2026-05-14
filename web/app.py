import os
import sys
from flask import Flask, request, render_template, jsonify

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.incident_extractor import extract_incident_data
from src.ocr_reader import extract_text_from_bytes, is_allowed_file

app = Flask(__name__, template_folder="templates", static_folder="static")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/extract", methods=["POST"])
def extract():
    payload = request.get_json(silent=True)
    if not payload or "ocr_text" not in payload:
        return jsonify({"error": "Missing ocr_text payload"}), 400

    try:
        incident_data = extract_incident_data(payload["ocr_text"])
    except Exception as exc:
        return jsonify({"error": f"Extraction failed: {exc}"}), 500
    return jsonify({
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
    })


@app.route("/upload", methods=["POST"])
def upload():
    if "file" not in request.files:
        return jsonify({"error": "Missing file upload"}), 400

    file = request.files["file"]
    if not file or file.filename == "":
        return jsonify({"error": "No file selected"}), 400

    if not is_allowed_file(file.filename):
        return jsonify({"error": "Unsupported file type"}), 400

    try:
        file_bytes = file.read()
        ocr_text = extract_text_from_bytes(file_bytes, file.filename)
    except Exception as exc:
        return jsonify({"error": f"OCR extraction failed: {exc}"}), 500

    incident_data = extract_incident_data(ocr_text)
    return jsonify({
        "ocr_text": ocr_text,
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
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)

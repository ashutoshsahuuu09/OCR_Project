import json
import subprocess


class IncidentData:
    def __init__(self, data):
        self.incident_id = data["incident_details"].get("incident_id", "NULL")
        self.date = data["incident_details"].get("date", "NULL")
        self.time = data["incident_details"].get("time", "NULL")
        self.location = data["incident_details"].get("location", "NULL")
        self.incident_type = data["incident_details"].get("incident_type", "NULL")
        self.description = data["incident_details"].get("description", "NULL")
        self.persons_involved = data["incident_details"].get("persons_involved", "NULL")
        self.equipment_involved = data["incident_details"].get("equipment_involved", "NULL")
        self.severity_level = data["incident_details"].get("severity_level", "NULL")

        self.why_why_analysis = data.get("why_why_analysis", {})
        self.root_cause = data.get("root_cause", "NULL")

        self.immediate_action = data["actions"].get("immediate_action", "NULL")
        self.preventive_action = data["actions"].get("preventive_action", "NULL")
        self.responsible_department = data["actions"].get("responsible_department", "NULL")


def extract_incident_data(ocr_text):
    prompt = f"""
You are an Industrial Safety Expert.

STRICT RULES:
- Do NOT assume missing values
- If missing → return "NULL"
- Output ONLY valid JSON

TEXT:
{ocr_text}

OUTPUT FORMAT:
{{
  "incident_details": {{
    "incident_id": "",
    "date": "",
    "time": "",
    "location": "",
    "incident_type": "",
    "description": "",
    "persons_involved": "",
    "equipment_involved": "",
    "severity_level": ""
  }},
  "why_why_analysis": {{
    "why_1": "",
    "why_2": "",
    "why_3": "",
    "why_4": "",
    "why_5": ""
  }},
  "root_cause": "",
  "actions": {{
    "immediate_action": "",
    "preventive_action": "",
    "responsible_department": ""
  }}
}}
"""

    try:
        import urllib.request
        import urllib.error

        url = "http://localhost:11434/api/generate"
        payload = {
            "model": "llama3.2",
            "prompt": prompt,
            "stream": False
        }
        data = json.dumps(payload).encode('utf-8')
        req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'})
        
        print("Sending request to local Ollama model (this will take 1-2 minutes)...")
        with urllib.request.urlopen(req, timeout=300) as response:
            result_json = json.loads(response.read().decode('utf-8'))
            output = result_json.get("response", "")
        print("Received response from Ollama model!")

        # Extract JSON safely
        start = output.find("{")
        end = output.rfind("}") + 1
        json_str = output[start:end]

        data = json.loads(json_str)

        return IncidentData(data)

    except Exception as e:
        raise Exception(f"LLM extraction failed: {str(e)}")
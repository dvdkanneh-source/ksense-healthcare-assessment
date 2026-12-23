import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
BASE_URL = os.getenv("BASE_URL")

HEADERS = {
    "x-api-key": API_KEY
}

print("API key loaded:", bool(API_KEY))
print("Base URL:", BASE_URL)


all_patients = []
page = 1
retries = 0

while True:
    response = requests.get(
        f"{BASE_URL}/patients",
        headers=HEADERS,
        params={"page": page, "limit": 20},
        timeout=30
    )
    if response.status_code in (429, 500, 502, 503, 504):     
        retries += 1    
        if retries >= 5:
            response.raise_for_status()
        time.sleep(2 ** retries)
        continue
    response.raise_for_status()
    retries = 0
    result = response.json()
    print(page, response.status_code, result.keys())
    all_patients.extend(result.get("data", result.get("patients")))

    if "pagination" in result:
        has_next = result["pagination"]["hasNext"]
    else:
       has_next = len(all_patients) < result["total_records"]
    if not has_next:
        break
    page += 1

print("Total patients collected:", len(all_patients))
print(all_patients[0].keys())
print("Unique patients:", len(set(p["patient_id"] for p in all_patients)))

import json
from scoring import generate_alerts

alerts = generate_alerts(all_patients)

print("\nASSESSMENT RESULTS")
print(json.dumps(alerts, indent=4))

print("\nSUMMARY")
for category, patients in alerts.items():
    print(f"{category}: {len(patients)}")
confirmation = input("\nSubmit assessment? (yes/no): ")

if confirmation.lower() == "yes":
    response = requests.post(
        f"{BASE_URL}/submit-assessment",
        headers=HEADERS,
        json=alerts,
        timeout=30
    )

    print("Submission status:", response.status_code)
    print(json.dumps(response.json(), indent=4))
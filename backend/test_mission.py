import requests
import time
import json

BASE_URL = "http://localhost:8000/api/v1"
AUTH_TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3NzkzMDkwNjksInN1YiI6IjEifQ.0zUTH6NozxmB99ubzyXOOEUoexijaY-tVWwowyvZgTA"

def run_test():
    headers = {"Authorization": f"Bearer {AUTH_TOKEN}"}
    
    # 1. Start a Trivy Scan for nginx
    payload = {
        "target": "nginx:latest",
        "scan_type": "trivy"
    }
    
    print(f"🚀 Launching Trivy Scan for {payload['target']}...")
    response = requests.post(f"{BASE_URL}/scans/", json=payload, headers=headers)
    if response.status_code != 200:
        print(f"❌ Failed to launch scan: {response.text}")
        return
    
    scan_id = response.json()["id"]
    print(f"✅ Scan Launched! ID: {scan_id}")
    
    # 2. Poll for results
    print("⏳ Waiting for mission completion...")
    for _ in range(60):
        status_res = requests.get(f"{BASE_URL}/scans/{scan_id}", headers=headers)
        scan_data = status_res.json()
        status = scan_data["status"]
        print(f"   Status: {status}...")
        
        if status == "completed":
            print("\n🏆 Mission Accomplished!")
            print("--- AI Remediation Guide ---")
            print(scan_data.get("remediation_guide", "No guide generated."))
            return
        
        if status == "failed":
            print("❌ Mission Failed.")
            return
            
        time.sleep(5)
    
    print("⏰ Timeout reached.")

if __name__ == "__main__":
    run_test()

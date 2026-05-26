import requests
import time
import json

BASE_URL = "http://localhost:8000/api/v1"
AUTH_TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3NzkzMDkwNjksInN1YiI6IjEifQ.0zUTH6NozxmB99ubzyXOOEUoexijaY-tVWwowyvZgTA"

def run_deep_eye_test():
    headers = {"Authorization": f"Bearer {AUTH_TOKEN}"}
    
    # Target can be any public site or local IP
    payload = {
        "target": "google.com",
        "scan_type": "deep-eye"
    }
    
    print(f"🕵️‍♂️ Launching ELITE Deep Eye Scan for {payload['target']} on Kubernetes...")
    response = requests.post(f"{BASE_URL}/scans/", json=payload, headers=headers)
    
    if response.status_code != 200:
        print(f"❌ Failed to launch scan: {response.text}")
        return
    
    scan_id = response.json()["id"]
    print(f"✅ Mission #24 Launched! Cluster is orchestrating Deep Eye...")
    
    # Poll for results
    print("⏳ Watching Cluster logs... (This may take a few minutes for a deep scan)")
    for _ in range(120): # Increased timeout for Deep Eye
        try:
            status_res = requests.get(f"{BASE_URL}/scans/{scan_id}", headers=headers)
            scan_data = status_res.json()
            status = scan_data["status"]
            progress = scan_data.get("progress", 0)
            
            print(f"   [Progress: {progress}%] Status: {status}...")
            
            if status == "completed":
                print("\n🏆 DEEP EYE MISSION ACCOMPLISHED!")
                print("--- AI Consensus Intelligence Report ---")
                print(scan_data.get("remediation_guide", "No intelligence extracted."))
                return
            
            if status == "failed":
                print("\n❌ Deep Eye Mission Failed. Check cluster logs.")
                # Try to get raw results if any
                print(f"Error details: {scan_data.get('raw_results')}")
                return
        except Exception as e:
            print(f"   [!] Connection flickering: {e}")
            
        time.sleep(10)
    
    print("⏰ Mission Timeout. Deep Eye is still analyzing in the background.")

if __name__ == "__main__":
    run_deep_eye_test()

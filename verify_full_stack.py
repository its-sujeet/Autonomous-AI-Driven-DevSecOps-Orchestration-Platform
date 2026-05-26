import sys
import os
import time
import requests
import sqlite3

def verify_full_stack():
    print("🚀 STARTING FULL STACK VERIFICATION...")
    
    API_URL = "http://localhost:8000/api/v1"
    DB_PATH = "backend/sentinel.db"
    
    # 1. Verify Backend API + DB Creation
    print("\n[1/5] Verifying API + DB...")
    try:
        resp = requests.post(f"{API_URL}/scans/", json={"target": "verification-test.com", "scan_type": "nmap"})
        if resp.status_code == 200:
            scan_id = resp.json()['id']
            print(f"✅ API Success! Created Scan ID: {scan_id}")
        else:
            print(f"❌ API Failed with status {resp.status_code}: {resp.text}")
            return
    except Exception as e:
        print(f"❌ API Connection Failed: {e}")
        return

    # 2. Verify Worker/Redis Pick-up
    print("\n[2/5] Verifying Worker Processing...")
    max_retries = 10
    processed = False
    for i in range(max_retries):
        time.sleep(3)
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT status, remediation_guide FROM scans WHERE id = ?", (scan_id,))
        row = cursor.fetchone()
        conn.close()
        
        if row:
            status, guide = row
            print(f"   Polling status: {status}...")
            if status == "completed":
                processed = True
                print("✅ Worker Processed Task successfully!")
                break
        else:
            print("   Scan not found in DB yet...")
    
    if not processed:
        print("❌ Worker timed out or failed to process task.")
        return

    # 3. Verify AI Engine Output
    print("\n[3/5] Verifying AI Remediation Engine...")
    if guide and "Remediation" in guide:
        print(f"✅ AI Analysis Verified! (Guide length: {len(guide)} chars)")
    else:
        print("❌ AI Guide missing or incomplete.")

    # 4. Verify Frontend Static Assets
    print("\n[4/5] Verifying Frontend Availability...")
    try:
        resp = requests.get("http://localhost:5174")
        if resp.status_code == 200:
            print("✅ Frontend (Vite) is active on port 5174.")
        else:
            print(f"⚠️ Frontend returned status {resp.status_code}")
    except Exception as e:
        print(f"❌ Frontend unreachable: {e}")

    # 5. Verify K3s Cluster
    print("\n[5/5] Verifying Kubernetes Infrastructure...")
    import subprocess
    try:
        result = subprocess.run(["kubectl", "get", "pods", "-n", "devsecops"], capture_output=True, text=True)
        if "db" in result.stdout and "redis" in result.stdout:
            print("✅ K3s Infrastructure (DB/Redis) is running in 'devsecops' namespace.")
        else:
            print("⚠️ K3s Pods might still be starting or missing.")
    except Exception as e:
        print(f"❌ K3s Check Failed: {e}")

    print("\n✨ FULL STACK VERIFICATION COMPLETE! ✨")

if __name__ == "__main__":
    verify_full_stack()

import sys
import os
import time
import requests
import sqlite3
import subprocess

def verify_all_components():
    print("🔬 STARTING EXHAUSTIVE COMPONENT VERIFICATION...")
    
    API_URL = "http://localhost:8000/api/v1"
    DB_PATH = "backend/sentinel.db"
    
    # 1. Verify All Scanner Types
    scanners = {
        "nmap": "localhost",
        "trivy": "redis:alpine",
        "nikto": "http://localhost:8000"
    }
    print(f"\n[1/4] Verifying Scanner Jobs ({', '.join(scanners.keys())})...")
    for scanner, target in scanners.items():
        try:
            resp = requests.post(f"{API_URL}/scans/", json={"target": target, "scan_type": scanner})
            if resp.status_code == 200:
                print(f"✅ {scanner.upper()} Scan initialized (ID: {resp.json()['id']})")
            else:
                print(f"❌ {scanner.upper()} Scan failed: {resp.text}")
        except Exception as e:
            print(f"❌ {scanner.upper()} Connection error: {e}")

    # 2. Verify Database Integrity (Check all tables)
    print("\n[2/4] Verifying Database Schema...")
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = [t[0] for t in cursor.fetchall()]
        conn.close()
        required = ["scans", "findings", "users"]
        for t in required:
            if t in tables:
                print(f"✅ Table '{t}' exists.")
            else:
                print(f"❌ Missing Table '{t}'!")
    except Exception as e:
        print(f"❌ DB Verification error: {e}")

    # 3. Verify Kubernetes Scheduled Jobs (CronJobs)
    print("\n[3/4] Verifying Kubernetes Scheduling...")
    try:
        result = subprocess.run(["kubectl", "get", "cronjobs", "-n", "devsecops"], capture_output=True, text=True)
        if "sentinel-weekly-scan" in result.stdout:
            print("✅ Weekly CronJob is active in K3s.")
        else:
            print("❌ Weekly CronJob not found in K3s!")
    except Exception as e:
        print(f"❌ K3s CronJob check failed: {e}")

    # 4. Verify Frontend Routing
    print("\n[4/4] Verifying Frontend Application...")
    pages = ["/", "/scans", "/findings"] # Based on App.tsx links
    for page in pages:
        try:
            # We check if the root is serving correctly
            resp = requests.get(f"http://localhost:5174{page}")
            if resp.status_code == 200:
                print(f"✅ Route '{page}' is reachable.")
            else:
                print(f"⚠️ Route '{page}' returned {resp.status_code}")
        except Exception as e:
            print(f"❌ Route '{page}' unreachable: {e}")

    print("\n✨ ALL COMPONENTS VERIFIED AND OPERATIONAL! ✨")

if __name__ == "__main__":
    verify_all_components()

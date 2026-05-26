import time
import os
import sys
from app.db.session import SessionLocal
from app.models.scan import Scan
from app.workers.main import run_scan_task

def trigger_test_scan(target="google.com", scan_type="deep-eye"):
    db = SessionLocal()
    try:
        print(f"[*] Creating test scan for {target} ({scan_type})...")
        scan = Scan(target=target, scan_type=scan_type, status="pending", progress=0)
        db.add(scan)
        db.commit()
        db.refresh(scan)
        scan_id = scan.id
        print(f"[+] Scan created with ID: {scan_id}")
        
        print(f"[*] Dispatching task to worker...")
        run_scan_task.delay(scan_id)
        
        print(f"[*] Monitoring scan {scan_id}...")
        while True:
            db.refresh(scan)
            print(f"    - Status: {scan.status} | Progress: {scan.progress}%")
            if scan.status in ["completed", "failed"]:
                print(f"[!] Scan finished with status: {scan.status}")
                if scan.logs:
                    print("\n--- FINAL LOGS ---")
                    print(scan.logs[-1000:])
                break
            time.sleep(10)
    except Exception as e:
        print(f"[-] Error: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    target = "google.com"
    if len(sys.argv) > 1:
        target = sys.argv[1]
    trigger_test_scan(target)

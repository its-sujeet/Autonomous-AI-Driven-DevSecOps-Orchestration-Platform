import sys
import os
sys.path.append(os.path.join(os.getcwd(), 'backend'))

import asyncio
from app.services.ai.consensus import consensus_service
from dotenv import load_dotenv

load_dotenv()

async def analyze_theeducode():
    print("Running Sentinel AI Analysis for theeducode.com...")
    
    with open("scan_theeducode.xml", "r") as f:
        xml_data = f.read()
    
    try:
        result = await consensus_service.analyze_nmap_results(xml_data)
        print("\n=== SENTINEL SECURITY REPORT: THEEDUCODE.COM ===")
        print(result)
        print("================================================")
        
        # Write to a file as well
        with open("REMEDIATION_theeducode.md", "w") as f:
            f.write(result)
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(analyze_theeducode())

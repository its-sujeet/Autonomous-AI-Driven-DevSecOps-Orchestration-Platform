import sys
import os
sys.path.append(os.path.join(os.getcwd(), 'backend'))

import asyncio
from app.services.ai.consensus import consensus_service
from dotenv import load_dotenv

# Load .env to get the keys
load_dotenv()

async def test_ai():
    print("Testing AI Consensus Service...")
    sample_data = """
    Nmap scan report for 192.168.1.1
    PORT   STATE SERVICE VERSION
    22/tcp open  ssh     OpenSSH 8.2p1 Ubuntu 4ubuntu0.5 (Ubuntu Linux; protocol 2.0)
    80/tcp open  http    nginx 1.18.0
    """
    
    try:
        result = await consensus_service.analyze_nmap_results(sample_data)
        print("\n--- AI Analysis Result ---")
        print(result)
        print("--------------------------")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(test_ai())

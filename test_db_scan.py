import sys
import os
sys.path.append(os.path.join(os.getcwd(), 'backend'))

import asyncio
from app.db.session import SessionLocal, engine
from app.models.scan import Base, Scan
from app.services.ai.consensus import consensus_service
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Setup SQLite for local testing
TEST_DB_URL = "sqlite:///./test.db"
test_engine = create_engine(TEST_DB_URL)
TestSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)

async def test_db_scan():
    print("Testing DB + AI Integration...")
    
    # Create tables
    Base.metadata.create_all(bind=test_engine)
    
    db = TestSessionLocal()
    try:
        # 1. Create Scan
        new_scan = Scan(target="127.0.0.1", scan_type="nmap", status="running")
        db.add(new_scan)
        db.commit()
        db.refresh(new_scan)
        print(f"Created Scan ID: {new_scan.id}")
        
        # 2. Simulate Scan Results
        raw_output = "Nmap results: Port 22 open, Port 80 open."
        
        # 3. Analyze with AI
        print("Analyzing with AI...")
        remediation = await consensus_service.analyze_nmap_results(raw_output)
        
        # 4. Update Scan
        new_scan.status = "completed"
        new_scan.raw_results = {"output": raw_output}
        new_scan.remediation_guide = remediation
        db.commit()
        
        print(f"Scan {new_scan.id} updated successfully!")
        print(f"Status: {new_scan.status}")
        print(f"Remediation snippet: {remediation[:100]}...")
        
    finally:
        db.close()

if __name__ == "__main__":
    asyncio.run(test_db_scan())

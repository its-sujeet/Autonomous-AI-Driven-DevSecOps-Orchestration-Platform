from pydantic import BaseModel
from typing import Optional, List, Any
from datetime import datetime

class ScanBase(BaseModel):
    target: str
    scan_type: str

class ScanCreate(ScanBase):
    pass

class FindingResponse(BaseModel):
    id: int
    title: str
    severity: str
    description: Optional[str]
    cve_id: Optional[str]

    class Config:
        from_attributes = True

class ScanResponse(ScanBase):
    id: int
    status: str
    progress: int
    created_at: datetime
    completed_at: Optional[datetime]
    remediation_guide: Optional[str]
    raw_results: Optional[Any]
    logs: Optional[str]
    
    class Config:
        from_attributes = True

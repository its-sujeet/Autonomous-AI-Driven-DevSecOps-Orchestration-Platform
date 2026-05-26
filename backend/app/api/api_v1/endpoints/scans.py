from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.api import deps
from app.models.scan import Scan, Finding
from app.models.user import User
from app.schemas.scan import ScanCreate, ScanResponse
from app.workers.main import run_scan_task

router = APIRouter()

# Protect all routes in this router
@router.get("/statistics")
def get_stats(
    db: Session = Depends(deps.get_db), 
    current_user: User = Depends(deps.get_current_user)
):
    total_scans = db.query(Scan).count()
    critical_findings = db.query(Finding).filter(Finding.severity.in_(["high", "critical"])).count()
    active_jobs = db.query(Scan).filter(Scan.status == "running").count()
    return {
        "total_scans": total_scans,
        "critical_issues": critical_findings,
        "active_jobs": active_jobs,
        "uptime": "99.9%"
    }

@router.post("/", response_model=ScanResponse)
def create_scan(
    scan_in: ScanCreate, 
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user)
):
    db_scan = Scan(target=scan_in.target, scan_type=scan_in.scan_type)
    db.add(db_scan)
    db.commit()
    db.refresh(db_scan)
    run_scan_task.delay(db_scan.id)
    return db_scan

@router.get("/{scan_id}", response_model=ScanResponse)
def get_scan(
    scan_id: int, 
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user)
):
    scan = db.query(Scan).filter(Scan.id == scan_id).first()
    if not scan:
        raise HTTPException(status_code=404, detail="Scan not found")
    return scan

@router.get("/", response_model=List[ScanResponse])
def list_scans(
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user)
):
    return db.query(Scan).order_by(Scan.id.desc()).all()

@router.delete("/{scan_id}")
def delete_scan(
    scan_id: int, 
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user)
):
    scan = db.query(Scan).filter(Scan.id == scan_id).first()
    if not scan:
        raise HTTPException(status_code=404, detail="Scan not found")
    db.delete(scan)
    db.commit()
    return {"message": "Scan deleted"}

@router.delete("/")
def delete_all_scans(
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user)
):
    db.query(Finding).delete()
    db.query(Scan).delete()
    db.commit()
    return {"message": "All scans purged"}

@router.get("/findings/all")
def list_all_findings(
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user)
):
    findings = db.query(Finding).all()
    return findings

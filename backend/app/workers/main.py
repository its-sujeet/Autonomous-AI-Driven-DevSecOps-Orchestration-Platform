import logging
import asyncio
import json
from celery import Celery
from app.core.config import settings
from app.services.kubernetes_service import KubernetesService
from app.services.ai.consensus import ConsensusService
from app.services.notification_service import NotificationService
from app.services.pentest_engine import PentestEngine
from app.db.session import SessionLocal
from app.models.scan import Scan, Finding
from datetime import datetime

logger = logging.getLogger(__name__)
celery_app = Celery("sentinel", broker=settings.REDIS_URL, backend=settings.REDIS_URL)

@celery_app.task(name="app.workers.main.run_scan_task")
def run_scan_task(scan_id: int):
    db = SessionLocal()
    try:
        scan = db.query(Scan).filter(Scan.id == scan_id).first()
        if not scan:
            logger.error(f"Scan {scan_id} not found")
            return
        
        # 10% - Initialized
        scan.status = "running"
        scan.progress = 10
        db.commit()

        results = []
        
        if scan.scan_type == "pentest":
            # 30% - Starting Pentest
            scan.progress = 30
            db.commit()
            
            engine = PentestEngine(ai_service=ConsensusService())
            results = asyncio.run(engine.run(scan.target))
            
            # 70% - Pentest Complete
            scan.progress = 70
            db.commit()
        else:
            # 30% - Starting K8s Job
            scan.progress = 30
            db.commit()
            
            k8s = KubernetesService()
            
            if scan.scan_type == "deep-eye":
                # Phase 1: Neural Recon (Single Pod to find all URLs)
                logger.info(f"Initiating Neural Recon for scan {scan_id}...")
                extra_env_recon = {
                    "SENTINEL_ENABLED_CHECKS": "none", # Only crawl and recon
                    "SENTINEL_TARGET_URL": scan.target,
                    "PHASE": "RECON"
                }
                
                def log_callback(line):
                    db_refresh = SessionLocal()
                    try:
                        s = db_refresh.query(Scan).filter(Scan.id == scan_id).first()
                        if s:
                            s.logs = (s.logs or "") + f"[RECON] {line}"
                            db_refresh.commit()
                    finally:
                        db_refresh.close()

                job_id_recon = k8s.create_scan_job(scan.scan_type, scan.target, extra_env=extra_env_recon)
                recon_results_raw = k8s.wait_for_job_and_get_results(job_id_recon, log_callback=log_callback)
                
                # Extract URLs from recon logs or results
                # In deep_eye.py, results['discovered_urls'] is present in the JSON exfiltration
                discovered_urls = []
                # We need to find the SENTINEL_RESULTS in recon_results_raw if it's there
                # Wait, wait_for_job_and_get_results returns a list of findings, but we need the raw results too.
                # I'll check the raw field in findings.
                
                for f in recon_results_raw:
                    if "discovered_urls" in f.get("raw", ""):
                        try:
                            raw_json = json.loads(f["raw"])
                            discovered_urls = raw_json.get("discovered_urls", [])
                            break
                        except: pass
                
                if not discovered_urls:
                    discovered_urls = [scan.target]
                
                logger.info(f"Recon complete. Found {len(discovered_urls)} URLs. Starting Parallel Strikes...")
                scan.progress = 50
                db.commit()

                # Phase 2: Distributed Neural Strike Logic
                strike_groups = {
                    "Injection": "sql_injection,command_injection,xxe,ssrf,xml_injection,ldap_injection,ssti",
                    "Access": "authentication_bypass,broken_authentication,jwt_vulnerabilities,api_vulnerabilities,graphql_vulnerabilities",
                    "Frontend": "xss,csrf,open_redirect,cors_misconfiguration,crlf_injection,host_header_injection",
                    "System": "path_traversal,lfi,rfi,security_misconfiguration,information_disclosure,sensitive_data_exposure,api_security,business_logic,file_upload,websocket,anomaly_detector"
                }
                
                all_job_ids = []
                urls_str = ",".join(discovered_urls)
                for group_name, checks in strike_groups.items():
                    extra_env = {
                        "SENTINEL_ENABLED_CHECKS": checks,
                        "SENTINEL_TARGET_URL": scan.target,
                        "SENTINEL_URLS": urls_str,
                        "STRIKE_GROUP": group_name,
                        "PHASE": "STRIKE"
                    }
                    job_id = k8s.create_scan_job(scan.scan_type, scan.target, extra_env=extra_env)
                    all_job_ids.append(job_id)
                    logger.info(f"Dispatched {group_name} Strike Pod: {job_id}")
                
                # Shared Log Callback
                def strike_log_callback(line):
                    db_refresh = SessionLocal()
                    try:
                        s = db_refresh.query(Scan).filter(Scan.id == scan_id).first()
                        if s:
                            s.logs = (s.logs or "") + line
                            db_refresh.commit()
                    finally:
                        db_refresh.close()
                # Deep Eye Hydra Mode: Wait for all parallel jobs
                all_findings = []
                job_id = all_job_ids
                if isinstance(job_id, list):
                    all_job_ids = job_id
                    for job_id in all_job_ids:
                        logger.info(f"Waiting for strike pod {job_id}...")
                        
                        def strike_log_callback(line):
                            db_refresh = SessionLocal()
                            try:
                                s = db_refresh.query(Scan).filter(Scan.id == scan_id).first()
                                if s:
                                    s.logs = (s.logs or "") + f"[{job_id}] {line}"
                                    db_refresh.commit()
                            finally:
                                db_refresh.close()
                        
                        pod_results = k8s.wait_for_job_and_get_results(job_id, log_callback=strike_log_callback)
                        if pod_results:
                            all_findings.extend(pod_results)
                else:
                    # Single job mode
                    pod_results = k8s.wait_for_job_and_get_results(job_id, log_callback=log_callback)
                    if pod_results:
                        all_findings.extend(pod_results)
                
                # Save findings to database
                for f in all_findings:
                    finding = Finding(
                        scan_id=scan.id,
                        title=f.get("title", "Unknown Finding"),
                        severity=f.get("severity", "info"),
                        description=f.get("description", "")
                    )
                    db.add(finding)
                db.commit()
                
                # 70% - Job Complete
                scan.progress = 70
                db.commit()
            else:
                # Standard single-job scan
                job_id = k8s.create_scan_job(scan.scan_type, scan.target)
                
                def log_callback(line):
                    db_refresh = SessionLocal()
                    try:
                        s = db_refresh.query(Scan).filter(Scan.id == scan_id).first()
                        if s:
                            s.logs = (s.logs or "") + line
                            db_refresh.commit()
                    finally:
                        db_refresh.close()

                results = k8s.wait_for_job_and_get_results(job_id, log_callback=log_callback)
                # Save Findings
                for r in results:
                    finding = Finding(
                        scan_id=scan.id,
                        title=r.get("title", "Vulnerability"),
                        severity=r.get("severity", "medium"),
                        description=r.get("description"),
                        cve_id=r.get("cve_id")
                    )
                    db.add(finding)
                db.commit()
            
            # 70% - Job Complete
            scan.progress = 70
            db.commit()

        # 80% - AI Consensus Analysis
        scan.progress = 80
        db.commit()
        
        ai = ConsensusService()
        # Pass all aggregated findings to AI
        remediation = asyncio.run(ai.analyze_results(json.dumps(all_findings if scan.scan_type == "deep-eye" else results), scan.scan_type))
        
        # 90% - Finalizing
        scan.progress = 90
        db.commit()
        
        # Update Scan
        scan.status = "completed"
        scan.progress = 100
        scan.completed_at = datetime.utcnow()
        scan.remediation_guide = remediation
        scan.raw_results = results
        
        # Save Findings
        for r in results:
            finding = Finding(
                scan_id=scan.id,
                title=r.get("title", "Vulnerability"),
                severity=r.get("severity", "medium"),
                description=r.get("description"),
                cve_id=r.get("cve_id")
            )
            db.add(finding)
        
        db.commit()
        
        # Notifications
        notif = NotificationService()
        summary = f"Scan completed for {scan.target}. Findings: {len(results)}"
        asyncio.run(notif.send_alert(scan.id, scan.target, summary))

    except Exception as e:
        logger.error(f"Error in scan task: {e}")
        if scan:
            db.rollback()
            scan.status = "failed"
            db.commit()
    finally:
        db.close()

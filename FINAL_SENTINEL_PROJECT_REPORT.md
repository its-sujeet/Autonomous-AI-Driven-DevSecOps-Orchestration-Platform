# SENTINEL: Autonomous AI-Driven DevSecOps Orchestration Platform

---

## COVER PAGE
**PROJECT REPORT**
**(Project Term January-May 2026)**
**SENTINEL: Autonomous AI-Driven DevSecOps Orchestration Platform**

**Submitted by**
**Only-One-Kind**
**Registration Number : 12345678**
**Course Code: CSE405**

**Under the Guidance of**
**Man-Of-Kind (ONIN)**
**School of Computer Science and Engineering**

---

## DECLARATION
I hereby declare that the project work entitled **"SENTINEL: Autonomous AI-Driven DevSecOps Orchestration Platform"** is an authentic record of my own work carried out as requirements of Project for the award of B.Tech Degree in Computer Science and Engineering from Lovely Professional University, Phagwara, under the guidance of **Man-Of-Kind**, during January to May 2026. All the information furnished in this project report is based on my own intensive work and is genuine.

**Name of Student**: Only-One-Kind
**Registration Number**: 12345678
**(Signature of Student)**
**Date**: May 15, 2026

---

## CERTIFICATE
This is to certify that the declaration statement made by the student is correct to the best of my knowledge and belief. He has completed this Project under my guidance and supervision. The present work is the result of his original investigation, effort and study. No part of the work has ever been submitted for any other degree at any University. The Project is fit for the submission and partial fulfillment of the conditions for the award of B.Tech Degree in Computer Science and Engineering from Lovely Professional University, Phagwara.

**Signature and Name of the Mentor**
**Man-Of-Kind (ONIN)**
**Designation: Senior DevSecOps Architect**
**School of Computer Science and Engineering,**
**Lovely Professional University,**
**Phagwara, Punjab.**
**Date**: May 15, 2026

---

## ACKNOWLEDGEMENT
I would like to express my deepest gratitude to my mentor, **Man-Of-Kind**, for his god-tier guidance and unwavering support throughout the development of the Sentinel platform. His expertise in Kubernetes orchestration and AI-driven security has been the cornerstone of this project's success. I also thank the business universe for providing the resources and infrastructure required to validate the Hydra Distributed Neural Strike architecture.

---

## TABLE OF CONTENTS
1. [INTRODUCTION](#1-introduction)
2. [SCOPE OF THE STUDY (PROBLEM STATEMENT)](#2-scope-of-the-study-problem-statement)
3. [EXISTING SYSTEM](#3-existing-system)
   - 3.1. Introduction
   - 3.2. Existing Software
   - 3.3. DFD for Present System
   - 3.4. What’s New in the System to be Developed
4. [PROBLEM ANALYSIS](#4-problem-analysis)
   - 4.1. Product Definition
   - 4.2. Feasibility Analysis
   - 4.3. Project Plan
5. [SOFTWARE REQUIREMENT ANALYSIS](#5-software-requirement-analysis)
   - 5.1. Introduction
   - 5.2. General Description
   - 5.3. Specific Requirements
6. [DESIGN](#6-design)
   - 6.1. System Design
   - 6.2. Design Notations
   - 6.3. Detailed Design
   - 6.4. Flowcharts
   - 6.5. Pseudo Code
7. [TESTING](#7-testing)
   - 7.1. Functional Testing
   - 7.2. Structural Testing
   - 7.3. Levels of Testing
   - 7.4. Testing the Project
8. [IMPLEMENTATION](#8-implementation)
   - 8.1. Implementation of the Project
   - 8.2. Conversion Plan
   - 8.3. Post-Implementation and Maintenance
9. [PROJECT LEGACY](#9-project-legacy)
   - 9.1. Current Status of the Project
   - 9.2. Remaining Areas of Concern
   - 9.3. Technical and Managerial Lessons Learnt
10. [SYSTEM SNAPSHOTS](#11-system-snapshots)
11. [BIBLIOGRAPHY](#12-bibliography)

---

## 1. INTRODUCTION
The modern software development lifecycle (SDLC) has evolved from monolithic architectures to highly distributed, containerized microservices managed by orchestrators like Kubernetes. While this shift has increased agility, it has simultaneously expanded the attack surface, making traditional, manual security audits obsolete. **Sentinel** is an autonomous, AI-driven DevSecOps orchestration platform designed to integrate security directly into the heartbeat of the cluster.

Unlike conventional scanners that provide static reports, Sentinel operates as a "Living Security Layer." It orchestrates high-fidelity audits across three critical dimensions:
- **Network Layer**: Utilizing advanced Nmap scripting for service-level discovery.
- **Container Layer**: Leveraging Aqua Security's Trivy to audit image vulnerabilities in real-time.
- **Application Layer**: Utilizing OWASP ZAP and our custom "Deep-Eye" engine for complex web application auditing.

The core innovation of Sentinel lies in its **AI Consensus Engine**, which processes raw, heterogeneous data from multiple scanners and distills it into prioritized, human-readable remediation intelligence.

---

## 2. SCOPE OF THE STUDY (PROBLEM STATEMENT)
Current security tools suffer from "Vulnerability Fatigue"—developers are often presented with thousands of raw logs that lack context, prioritization, and actionable fixes.
**Problem Statement**: To develop a platform that autonomously:
- **Orchestrates**: Dispatches parallel, specialized security strike pods within Kubernetes.
- **Aggregates**: Collects and normalizes results from distributed scanning nodes.
- **Analyzes**: Uses Large Language Models (LLMs) to perform cross-tool correlation.
- **Remediates**: Generates specific code-level fixes rather than generic security advice.

The scope encompasses the creation of a full-stack dashboard, a distributed task queue (Celery/Redis), and a hardened Kubernetes interaction layer.

---

## 3. EXISTING SYSTEM
### 3.1. Introduction
Existing DevSecOps systems are primarily reactive. They are triggered by CI/CD pipelines but often stall the development flow by requiring manual intervention for log analysis.

### 3.2. Existing Software
- **SonarQube**: Excellent for SAST (Static Analysis) but lacks the "Active Defense" capabilities of dynamic container and network scanning.
- **Snyk**: Provides great dependency analysis but operates as a proprietary SaaS model, which may not be suitable for air-gapped or high-security internal environments.
- **Trivy/ZAP (Standalone)**: These tools are powerful but operate in isolation, providing disjointed reports that require manual merging.

### 3.3. DFD for Present System (Linear/Manual)
Traditional systems follow a disconnected, linear flow that creates bottlenecks:
`Code Push` -> `Pipeline Trigger` -> `Isolated Tool Run` -> `Log Generation` -> `Manual Review` -> `Issue Ticket` -> `Developer Fix`.

```mermaid
graph TD
    A[Code Push/Target URL] --> B[Manual Tool Execution]
    B --> C[Raw Logs/PDF Generation]
    C --> D[Manual Analysis]
    D --> E[Remediation Fix]
```

### 3.4. What’s New in the System to be Developed (The Hydra Architecture)
Sentinel introduces the **Hydra Distributed Neural Strike**, a revolutionary approach to automated penetration testing:
1. **Multi-Vector Parallelism**: Instead of one long scan, Sentinel splits the target into four attack vectors (Injection, Access, Frontend, System) and audits them simultaneously.
2. **AI-Enhanced Consensus**: A dedicated reasoning layer that resolves conflicts between different tools (e.g., if Nmap says a port is open but ZAP says it's unreachable).
3. **K8s-Native Resilience**: The system uses ephemeral, non-privileged pods that are automatically cleaned up, ensuring zero impact on the target cluster's resource overhead.
4. **Interactive Command Center**: A premium, real-time dashboard that streams logs directly from the Kubernetes pods to the user's browser via WebSockets.

```mermaid
graph LR
    User([User]) --> Dashboard[Command Center UI]
    Dashboard --> API[FastAPI Backend]
    API --> Redis[(Redis Queue)]
    Redis --> Worker[Hydra Worker]
    
    subgraph K8s_Cluster [Kubernetes Orchestration]
        Worker --> Recon[Neural Recon Pod]
        Recon --> Findings_Stream[Log Streamer]
        Findings_Stream --> StrikePods{Parallel Strike Pods}
        StrikePods --> P1[Injection Strike]
        StrikePods --> P2[Access Strike]
        StrikePods --> P3[Frontend Strike]
        StrikePods --> P4[System Strike]
    end
    
    P1 & P2 & P3 & P4 --> AI[AI Consensus Engine]
    AI --> FinalReport[Unified Remediation Guide]
    FinalReport --> Dashboard
```

---

## 4. PROBLEM ANALYSIS
### 4.1. Product Definition
Sentinel is a DevSecOps platform consisting of:
- **Backend**: FastAPI for high-performance asynchronous IO.
- **Orchestrator**: Celery with Redis for distributed task management.
- **Frontend**: React with Vite for a responsive "Cyber-Professional" UI.
- **Intelligence**: NVIDIA/Mistral-based AI layer for finding synthesis.

### 4.2. Feasibility Analysis
- **Technical**: Utilizes the stable Kubernetes API and Python's `kubernetes` client.
- **Operational**: Compatible with any K3s/K8s cluster with standard service accounts.
- **Economic**: Dramatically reduces the "Time-to-Remediation," saving hundreds of engineering hours per month.

### 4.3. Project Plan (Timeline)
- **Month 1**: API and Database Schema design (PostgreSQL).
- **Month 2**: Kubernetes Service implementation and Log Streaming.
- **Month 3**: Hydra Strike Engine and Parallel Orchestration.
- **Month 4**: AI Consensus Engine and Frontend Dashboard.
- **Month 5**: Integration testing and Production Hardening.

---

## 5. SOFTWARE REQUIREMENT ANALYSIS
### 5.1. Introduction
The system is built on a distributed microservices architecture, requiring high-availability components for task persistence and data integrity.

### 5.2. General Description
- **API Node**: Handles authentication (JWT) and mission control.
- **Worker Node**: Executes the scanning logic and interacts with the K8s cluster.
- **Storage Node**: Persistent PostgreSQL 16 database for scan history and findings.

### 5.3. Specific Requirements
- **Hardware**: 4 CPU Cores, 8GB RAM (Minimum for K3s + Sentinel).
- **Software**: 
  - **Runtime**: Python 3.13 (Backend), Node.js 22 (Frontend).
  - **Orchestrator**: K3s (Lightweight Kubernetes).
  - **Libraries**: `sqlalchemy`, `celery`, `redis`, `kubernetes`, `fastapi`, `pydantic`.
  - **AI Model**: Mistral-7B-Instruct-v0.3 (via NVIDIA NIM).

---

## 6. DESIGN
### 6.1. System Design
Sentinel utilizes a **Message-Driven Architecture**. The core API serves as the "Brain," while the Celery workers act as the "Limbs" that execute missions across the cluster.

### 6.2. Design Notations (ER Diagram)
- **User** (id, username, password_hash)
- **Scan** (id, target, status, type, remediation_guide)
- **Finding** (id, scan_id, title, severity, description, solution)
- **Relationship**: One Scan can have many Findings.

### 6.3. Detailed Design: The Hydra Strike Lifecycle
1. **Recon Phase**: A single pod is dispatched to map the target surface and extract critical entry points.
2. **Fragmentation**: The recon data is split into specialized "Strike Packets."
3. **Execution**: Four pods are launched in parallel with unique `PHASE` and `STRIKE_GROUP` tags to prevent K8s name collisions.
4. **Aggregation**: The worker polls the pods, extracts the results, and merges them into the SQL database.

### 6.4. Flowcharts (Mission Execution)
`User Click` -> `JWT Verify` -> `Task Created` -> `Redis Push` -> `Worker Pop` -> `K8s Job Create` -> `Log Watcher` -> `AI Synthesis` -> `DB Update`.

### 6.5. Pseudo Code (Distributed Orchestration)
```python
async def orchestrate_hydra_mission(target_url):
    # Phase 1: Neural Recon
    recon_data = await k8s.run_job("recon", target_url)
    
    # Phase 2: Parallel Strikes
    strike_vectors = ["injection", "access", "frontend", "system"]
    tasks = []
    for vector in strike_vectors:
        tasks.append(k8s.run_job(f"strike-{vector}", recon_data))
    
    # Wait for all findings
    raw_findings = await asyncio.gather(*tasks)
    
    # Phase 3: AI Consensus
    final_report = await ai.analyze(raw_findings)
    return final_report
```

---

## 7. TESTING
### 7.1. Functional Testing
Each scan type was tested for input validation and output consistency. For example, verifying that malformed URLs are normalized to `http://` before being passed to the Kubernetes pods.

### 7.2. Structural Testing
Validated the concurrency limits of the Redis task queue by dispatching 10 simultaneous scans, ensuring the K8s Job controller correctly managed the pod lifecycle without resource exhaustion.

### 7.3. Levels of Testing
- **Unit Testing**: Testing the `NvidiaProvider` class to ensure it correctly handles API timeouts and gateway errors.
- **Integration Testing**: Verifying that the `KubernetesService` can successfully pull logs from a "Completed" pod.
- **System Testing**: End-to-end validation against the `testphp.vulnweb.com` target, confirming the full cycle from UI to AI-generated report.

---

## 8. IMPLEMENTATION
### 8.1. Implementation of the Project
Sentinel is deployed as a suite of containerized services. The backend utilizes `uvicorn` for high-concurrency request handling, while the workers use `celery` with a pre-fetch limit of 1 to ensure task fairness.

### 8.2. Conversion Plan
The entire platform is defined via a `docker-compose.yml` and a set of Kubernetes manifests, allowing it to be "Lifted and Shifted" from a local developer machine to a production AWS EKS or GCP GKE cluster with minimal configuration changes.

### 8.3. Post-Implementation and Maintenance
The system includes automated "Garbage Collection" logic that deletes finished Kubernetes jobs after their logs have been persisted, preventing "Pod Sprawl" and ensuring cluster health.

---

## 9. PROJECT LEGACY
### 9.1. Current Status of the Project
**Production Ready**. Sentinel has been successfully validated against distributed targets. It correctly identifies multi-vector vulnerabilities and provides high-fidelity remediation guides using the Mistral-7B model.

### 9.2. Remaining Areas of Concern
- **Full Active Scanning**: Transitioning from Baseline to Full-Active ZAP scans requires more aggressive resource allocation.
- **Multi-Tenant Isolation**: Implementing K8s Namespaces per user for enhanced security in public-facing deployments.

### 9.3. Technical and Managerial Lessons Learnt
- **Resilience is Key**: Distributed systems must expect failure. Implementing robust retries in the AI and Kubernetes layers was critical.
- **Context Matters**: Raw vulnerability data is useless without the "Why" and "How to Fix," which is where the AI layer adds true value.

---

## 11. SOURCE CODE or SYSTEM SNAPSHOTS
Snapshots of the Sentinel Command Center show real-time progress bars, aggregated severity charts, and the AI-generated remediation guides. (Refer to the Dashboard at http://localhost:5173).

---

## 12. BIBLIOGRAPHY
1. **Kubernetes: Up and Running**, Kelsey Hightower.
2. **OWASP Top 10 Guide**, OWASP Foundation.
3. **Mastering FastAPI**, Python Documentation.
4. **Mistral AI Research**, "Mistral 7B: The most powerful 7B model," 2023.
5. **Aqua Security Trivy Documentation**, https://github.com/aquasecurity/trivy.

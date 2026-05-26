<h1 align="center">🛡️ Sentinel</h1>
<h3 align="center">Autonomous AI-Driven DevSecOps Orchestration Platform</h3>

<p align="center">
  <img src="https://img.shields.io/badge/Architecture-Kubernetes--Native-blue?style=for-the-badge" alt="Architecture"/>
  <img src="https://img.shields.io/badge/AI-Consensus--Driven-orange?style=for-the-badge" alt="AI"/>
  <img src="https://img.shields.io/badge/GitOps-Ready-green?style=for-the-badge" alt="GitOps"/>
</p>

<p align="center">
  <strong>Sentinel</strong> is a production-grade, AI-powered security operations dashboard designed for automated vulnerability scanning, threat monitoring, and infrastructure observability.
</p>

---

## 🚀 Key Features

- **Automated Security Scanning**: Launch industry-standard scanners like **Nmap**, **Trivy**, and **Nikto** directly from an intuitive dashboard.
- **Multi-AI Consensus Remediation**: Employs an ensemble of cutting-edge AI models (OpenAI, Claude, NVIDIA Llama-3) to analyze findings and provide highly accurate, step-by-step remediation guides.
- **Kubernetes-Native Orchestration**: Every scan runs in an isolated, ephemeral K8s Job, ensuring maximum security, isolation, and horizontal scalability.
- **Premium Observability**: Deep integration with Prometheus, Grafana, and Loki for real-time metrics and log aggregation.
- **GitOps Ready**: Designed from the ground up to work seamlessly with ArgoCD for declarative, automated platform updates.

---

## 🏗️ System Architecture

The architecture of Sentinel ensures high availability, security, and scalability.

```mermaid
graph TD
    User((User)) -->|HTTPS| Frontend[React Dashboard]
    Frontend -->|REST API| Backend[FastAPI Server]
    Backend -->|Job Request| Redis[(Redis Queue)]
    Redis -->|Process| Worker[Celery Worker]
    Worker -->|K8s API| Jobs[Kubernetes Jobs]
    Jobs -->|Run| Scanners[Nmap/Trivy/Nikto]
    Scanners -->|Logs| Loki[Loki Logging]
    Worker -->|Analyze| AI[Multi-AI Consensus Engine]
    AI -->|Remediation| DB[(Supabase/PostgreSQL)]
    DB -->|Results| Backend
```

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| **Frontend** | React 18, TypeScript, Tailwind CSS, Lucide, Recharts |
| **Backend** | FastAPI, Python 3.12, Celery, SQLAlchemy |
| **Database** | PostgreSQL (Local/Supabase), Redis |
| **Orchestration** | Kubernetes (K3s), Helm, Docker |
| **Security Logic** | NVIDIA AI (Llama-3), OpenAI, Claude |

---

## 🚦 Quick Start Guide

### 1. Prerequisites
Ensure you have the following installed on your local machine:
- Docker & Docker Compose
- K3s (or any compliant Kubernetes cluster)
- Python 3.12+

### 2. Configure Environment
Copy the example environment variables and add your respective API keys:
```bash
cp .env.example .env
```
Update `.env` with your API credentials:
```env
NVIDIA_API_KEYS="your-key-1,your-key-2"
OPENAI_API_KEY="sk-..."
```

### 3. Spin Up the Stack
Use Docker Compose to build and run the services:
```bash
docker-compose up --build
```

### 4. Access the Dashboard
Once the services are running, navigate to the frontend interface:
`http://localhost:5173`

---

## 🔒 Security & Compliance

Sentinel strictly adheres to the **Zero Trust** principle. All scan jobs are ephemeral and run with minimal required privileges (RBAC). Results are analyzed through a secure, encrypted AI pipeline, ensuring that sensitive vulnerability data is handled with the utmost security.

---

## 🤝 Contributing

We welcome contributions from the community! Please read our `CONTRIBUTING.md` for detailed guidelines on how to submit issues, feature requests, and pull requests.

---

<p align="center">
  <i>Designed and Built by Antigravity AI</i>
</p>

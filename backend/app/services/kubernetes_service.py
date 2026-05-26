from kubernetes import client, config, watch
import os
from typing import Dict, Any
from app.core.config import settings
import logging
import subprocess
import json
import time
import re

logger = logging.getLogger(__name__)

class KubernetesService:
    def __init__(self):
        self.k8s_available = False
        try:
            if settings.IN_CLUSTER:
                logger.info("Loading in-cluster K8s config...")
                config.load_incluster_config()
            else:
                local_config = "/run/media/anon/mint/home/anon_mint/sem6_projects/devops/backend/k3s_config.yaml"
                logger.info(f"Loading local K8s config from {local_config}...")
                if os.path.exists(local_config):
                    config.load_kube_config(config_file=local_config)
                else:
                    logger.warning(f"Config file {local_config} not found, trying default...")
                    config.load_kube_config()
            self.batch_v1 = client.BatchV1Api()
            self.core_v1 = client.CoreV1Api()
            self.k8s_available = True
            logger.info("Kubernetes API successfully initialized.")
        except Exception as e:
            logger.warning(f"K8s not available, falling back to local mode: {e}")

    def _parse_image_name(self, target: str) -> str:
        official_match = re.search(r"hub\.docker\.com/_/([^/]+)", target)
        if official_match: return official_match.group(1)
        user_match = re.search(r"hub\.docker\.com/r/([^/]+/[^/]+)", target)
        if user_match: return user_match.group(1)
        return target

    def create_scan_job(self, scan_type: str, target: str, extra_env: Dict[str, str] = None):
        logger.info(f"Creating scan job: {scan_type} for {target} with extra_env: {extra_env}")
        if self.k8s_available:
            job_id = None
            try:
                if scan_type == "nmap": job_id = self.create_nmap_job(target, int(time.time()))
                elif scan_type == "trivy": job_id = self.create_trivy_job(target, int(time.time()))
                elif scan_type == "zap": job_id = self.create_zap_job(target, int(time.time()))
                elif scan_type == "deep-eye": job_id = self.create_deep_eye_job(target, int(time.time()), extra_env=extra_env)
                
                if job_id:
                    logger.info(f"K8s job created: {job_id}")
                    return job_id
            except Exception as e:
                logger.error(f"K8s job creation failed: {e}")
        
        logger.info("Falling back to local scan mode.")
        return f"local-{scan_type}-{target}-{int(time.time())}"

    def wait_for_job_and_get_results(self, job_name: str, log_callback=None):
        if job_name.startswith("local-"):
            logger.info(f"Running local scan for {job_name}")
            return self._run_local_scan(job_name)
        
        if not self.k8s_available:
            return [{"title": "K8s Error", "severity": "high", "description": "K8s not available."}]

        try:
            logger.info(f"Waiting for K8s job {job_name}...")
            
            # 1. Find Pod associated with Job (wait for it to be created)
            pod_name = None
            for _ in range(30):
                pods = self.core_v1.list_namespaced_pod(
                    namespace=settings.KUBERNETES_NAMESPACE, 
                    label_selector=f"job-name={job_name}"
                )
                if pods.items:
                    pod_name = pods.items[0].metadata.name
                    break
                import time
                time.sleep(1)
            
            if not pod_name:
                return [{"title": "Pod Not Found", "severity": "high", "description": "Could not find the pod for the job."}]

            # 2. Stream logs if callback provided
            full_logs = ""
            if log_callback:
                import time
                last_pos = 0
                for _ in range(3600): # Polling loop (Wait up to 2 hours)
                    try:
                        current_logs = self.core_v1.read_namespaced_pod_log(name=pod_name, namespace=settings.KUBERNETES_NAMESPACE)
                        if len(current_logs) > last_pos:
                            new_data = current_logs[last_pos:]
                            log_callback(new_data)
                            full_logs = current_logs
                            last_pos = len(current_logs)
                    except Exception as e:
                        logger.error(f"Error fetching logs from pod {pod_name}: {e}")
                    
                    # Check job status
                    job = self.batch_v1.read_namespaced_job_status(job_name, settings.KUBERNETES_NAMESPACE)
                    if job.status.succeeded or job.status.failed:
                        break
                    time.sleep(2)
            
            # Final logs capture to ensure we have everything
            try:
                final_logs = self.core_v1.read_namespaced_pod_log(name=pod_name, namespace=settings.KUBERNETES_NAMESPACE)
                if len(final_logs) > len(full_logs):
                    new_data = final_logs[len(full_logs):]
                    if log_callback:
                        log_callback(new_data)
                    full_logs = final_logs
            except Exception as e:
                logger.error(f"Final log capture failed for {pod_name}: {e}")

            # 4. Clean up
            self.batch_v1.delete_namespaced_job(job_name, settings.KUBERNETES_NAMESPACE, propagation_policy='Background')

            # 5. Extract findings if present
            findings = []
            if "SENTINEL_RESULTS_START" in full_logs:
                try:
                    start_marker = "SENTINEL_RESULTS_START"
                    end_marker = "SENTINEL_RESULTS_END"
                    results_json = full_logs.split(start_marker)[1].split(end_marker)[0].strip()
                    raw_data = json.loads(results_json)
                    
                    # Convert Deep Eye results to Sentinel format
                    for vuln in raw_data.get("vulnerabilities", []):
                        findings.append({
                            "title": vuln.get("title", "Unknown Vulnerability"),
                            "severity": vuln.get("severity", "medium").lower(),
                            "description": vuln.get("description", ""),
                            "raw": json.dumps(vuln)
                        })
                except Exception as e:
                    logger.error(f"Failed to parse results JSON: {e}")

            if not findings:
                findings = [{
                    "title": f"Kubernetes {job_name} Result",
                    "severity": "info",
                    "description": full_logs,
                    "raw": full_logs
                }]

            return findings

        except Exception as e:
            logger.error(f"K8s Result extraction failed: {e}")
            return [{"title": "K8s Fetch Error", "severity": "high", "description": str(e)}]

    def _run_local_scan(self, job_id: str):
        parts = job_id.split("-")
        scan_type = parts[1]
        raw_target = parts[2]
        
        try:
            if scan_type == "nmap":
                cmd = ["nmap", "-sV", "-sC", "-Pn", "--top-ports", "100", "-T4", raw_target]
                result = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
                return [{"title": "Nmap Results", "severity": "info", "description": result.stdout, "raw": result.stdout}]
            
            elif scan_type == "trivy":
                target = self._parse_image_name(raw_target)
                mode = "repo" if "github.com" in target or target.startswith("/") else "image"
                cmd = ["docker", "run", "--rm", "-v", "/var/run/docker.sock:/var/run/docker.sock", "aquasec/trivy", mode, "--format", "table", target]
                result = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
                return [{"title": "Trivy Report", "severity": "info", "description": result.stdout or result.stderr, "raw": result.stdout}]

            elif scan_type == "zap":
                zap_target = raw_target if raw_target.startswith("http") else f"https://{raw_target}"
                cmd = ["docker", "run", "--rm", "ghcr.io/zaproxy/zaproxy:stable", "zap-baseline.py", "-t", zap_target, "-I"]
                result = subprocess.run(cmd, capture_output=True, text=True, timeout=900)
                combined_output = f"{result.stdout}\n{result.stderr}"
                return [{"title": "ZAP Baseline Report", "severity": "info", "description": combined_output, "raw": combined_output}]

            elif scan_type == "deep-eye":
                # Running Deep Eye from the engines directory using the same venv
                engine_path = os.path.join(os.getcwd(), "..", "engines", "deep-eye")
                full_target = raw_target if raw_target.startswith(("http://", "https://")) else f"http://{raw_target}"
                cmd = [os.path.join(os.getcwd(), "venv", "bin", "python3"), "deep_eye.py", "-u", full_target]
                result = subprocess.run(cmd, capture_output=True, text=True, timeout=1200, cwd=engine_path)
                combined_output = f"{result.stdout}\n{result.stderr}"
                return [{"title": "Deep Eye Elite Report", "severity": "info", "description": combined_output, "raw": combined_output}]

        except Exception as e:
            return [{"title": "Scan Error", "severity": "high", "description": str(e)}]
        
        return [{"title": "No Results", "severity": "info", "description": "No findings detected."}]

    def create_nmap_job(self, target: str, scan_id: int):
        job_name = f"nmap-scan-{scan_id}"
        container = client.V1Container(name="nmap", image="instrumentisto/nmap", args=["-sV", "-sC", "-Pn", "--top-ports", "100", "-oX", "-", target])
        return self._create_job(job_name, container)

    def create_trivy_job(self, target: str, scan_id: int):
        job_name = f"trivy-scan-{scan_id}"
        mode = "repo" if "github.com" in target else "image"
        container = client.V1Container(name="trivy", image="aquasec/trivy", args=[mode, "--format", "json", target])
        return self._create_job(job_name, container)

    def create_zap_job(self, target: str, scan_id: int):
        job_name = f"zap-scan-{scan_id}"
        container = client.V1Container(name="zap", image="ghcr.io/zaproxy/zaproxy:stable", args=["zap-baseline.py", "-t", target, "-r", "report.html"])
        return self._create_job(job_name, container)

    def create_deep_eye_job(self, target: str, timestamp: int, extra_env: Dict[str, str] = None):
        group_suffix = ""
        if extra_env and "STRIKE_GROUP" in extra_env:
            group_suffix = f"-{extra_env['STRIKE_GROUP'].lower()}"
        elif extra_env and "PHASE" in extra_env:
            group_suffix = f"-{extra_env['PHASE'].lower()}"
            
        job_name = f"deep-eye-{timestamp}{group_suffix}"
        engine_host_path = "/run/media/anon/mint/home/anon_mint/sem6_projects/devops/engines/deep-eye"
        
        # Ensure target has a scheme for Deep Eye
        full_target = target if target.startswith(("http://", "https://")) else f"http://{target}"
        
        # Prepare environment variables for the pod (including AI keys)
        # Extract first key from plural NVIDIA_API_KEYS if singular is missing
        nvidia_plural = os.getenv("NVIDIA_API_KEYS", "")
        first_nv_key = nvidia_plural.split(",")[0].strip() if nvidia_plural else ""
        nvidia_key = os.getenv("NVIDIA_API_KEY") or first_nv_key
        
        env = [
            client.V1EnvVar(name="NVIDIA_API_KEYS", value=nvidia_plural),
            client.V1EnvVar(name="NVIDIA_API_KEY", value=nvidia_key),
            client.V1EnvVar(name="OPENAI_API_KEY", value=os.getenv("OPENAI_API_KEY", nvidia_key)), # Use NVIDIA key as fallback for OpenAI compatibility
            client.V1EnvVar(name="CLAUDE_API_KEY", value=os.getenv("CLAUDE_API_KEY", "")),
            client.V1EnvVar(name="PYTHONUNBUFFERED", value="1")
        ]
        
        if extra_env:
            for key, value in extra_env.items():
                env.append(client.V1EnvVar(name=key, value=value))
        
        # Use the ZAP image because it already has Python 3.11 installed
        # Inject dependency installation before execution (overriding PEP 668 for ephemeral job)
        # image = "docker.io/library/sentinel-deep-eye:latest"
        image = "ghcr.io/zaproxy/zaproxy:stable"
        
        # Use host path for the code to allow quick iteration
        engine_host_path = "/run/media/anon/mint/home/anon_mint/sem6_projects/devops/engines/deep-eye"
        
        # Container configuration
        container = client.V1Container(
            name="deep-eye",
            image=image,
            image_pull_policy="IfNotPresent",
            working_dir="/app",
            command=["sh", "-c", f"pip3 install --no-cache-dir --break-system-packages -r /app/requirements.txt && python3 /app/deep_eye.py -u {full_target}"],
            env=env,
            volume_mounts=[client.V1VolumeMount(name="engine-source", mount_path="/app")]
        )
        
        volumes = [client.V1Volume(
            name="engine-source",
            host_path=client.V1HostPathVolumeSource(path=engine_host_path)
        )]
        
        return self._create_job_with_volumes(job_name, container, volumes)

    def _create_job_with_volumes(self, job_name: str, container: client.V1Container, volumes: list):
        if not self.k8s_available: return None
        template = client.V1PodTemplateSpec(
            metadata=client.V1ObjectMeta(labels={"app": "sentinel"}),
            spec=client.V1PodSpec(restart_policy="Never", containers=[container], volumes=volumes)
        )
        spec = client.V1JobSpec(template=template, backoff_limit=1)
        job = client.V1Job(api_version="batch/v1", kind="Job", metadata=client.V1ObjectMeta(name=job_name), spec=spec)
        try:
            self.batch_v1.create_namespaced_job(namespace=settings.KUBERNETES_NAMESPACE, body=job)
            return job_name
        except Exception as e:
            logger.error(f"K8s create_namespaced_job failed: {e}")
            return None

    def _create_job(self, job_name: str, container: client.V1Container):
        if not self.k8s_available: return None
        template = client.V1PodTemplateSpec(metadata=client.V1ObjectMeta(labels={"app": "sentinel"}), spec=client.V1PodSpec(restart_policy="Never", containers=[container]))
        spec = client.V1JobSpec(template=template, backoff_limit=4)
        job = client.V1Job(api_version="batch/v1", kind="Job", metadata=client.V1ObjectMeta(name=job_name), spec=spec)
        try:
            self.batch_v1.create_namespaced_job(namespace=settings.KUBERNETES_NAMESPACE, body=job)
            return job_name
        except Exception as e:
            logger.error(f"K8s create_namespaced_job failed: {e}")
            return None

    def get_pod_logs(self, job_name: str) -> str:
        """Fetch logs from the scanning pod associated with a job."""
        if not self.k8s_available: return "K8s not available"
        try:
            # Find the pod for this job
            pods = self.core_v1.list_namespaced_pod(
                namespace=settings.KUBERNETES_NAMESPACE,
                label_selector=f"job-name={job_name}"
            )
            
            if not pods.items:
                return "No pod found for job"
                
            pod_name = pods.items[0].metadata.name
            return self.core_v1.read_namespaced_pod_log(name=pod_name, namespace=settings.KUBERNETES_NAMESPACE)
        except Exception as e:
            return f"Error fetching logs: {str(e)}"

from typing import List
from app.services.ai.nvidia_provider import NvidiaProvider
import logging

logger = logging.getLogger(__name__)

class ConsensusService:
    def __init__(self):
        self.nvidia = NvidiaProvider()

    async def analyze_results(self, raw_data: str, scan_type: str) -> str:
        """Analyze security findings from various tools and provide a consensus-based remediation guide."""
        
        system_prompt = "You are a senior DevSecOps engineer. Provide a detailed remediation guide based on the security tool output provided."
        
        # Truncate raw data if it's too large to prevent API errors (Model limit is 131k tokens)
        # 100,000 characters is roughly 25,000 tokens, which is safely below the limit.
        if len(raw_data) > 100000:
            logger.warning(f"Raw data too long ({len(raw_data)} chars). Truncating to 100000 chars.")
            raw_data = raw_data[:100000] + "\n\n[... Output truncated due to size ...]"

        if scan_type == "nmap":
            prompt = f"Analyze this Nmap XML output and identify open ports, services, and potential risks:\n\n{raw_data}"
        elif scan_type == "trivy":
            prompt = f"Analyze this Trivy JSON/Table output and identify critical vulnerabilities in the container image/filesystem:\n\n{raw_data}"
        elif scan_type == "nikto":
            prompt = f"Analyze this Nikto report and identify web application vulnerabilities (missing headers, outdated software, misconfigurations):\n\n{raw_data}"
        else:
            prompt = f"Analyze these security findings:\n\n{raw_data}"

        # Get analysis from NVIDIA AI
        analysis = self.nvidia.generate(prompt, system_prompt=system_prompt)
        
        return analysis

    async def analyze_nmap_results(self, raw_data: str) -> str:
        return await self.analyze_results(raw_data, "nmap")

consensus_service = ConsensusService()

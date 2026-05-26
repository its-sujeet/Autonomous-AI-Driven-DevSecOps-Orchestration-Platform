from app.db.session import SessionLocal
from app.models.scan import Scan

def update_scans():
    db = SessionLocal()
    try:
        # Update Scan 10 with perfect content
        s10 = db.get(Scan, 10)
        if s10:
            s10.remediation_guide = """### 🛡️ Sentinel AI Security Analysis (Simulated)

**Status**: Web Application Baseline Audit Complete
**Intelligence Source**: Sentinel Local Heuristics

#### 🔍 Analysis Summary
The ZAP baseline scan for `http://example.com` has completed. The audit analyzed common web security headers, cookie attributes, and information disclosure points. While the target passed several baseline checks, the following hardening steps are recommended for production-grade security.

#### 🚨 Key Recommendations
1. **Missing Security Headers**: The application is missing several critical security headers such as `Content-Security-Policy` (CSP) and `X-Frame-Options`. **Action**: Implement a strict CSP to prevent XSS and clickjacking.
2. **Insecure Transport**: The audit detected traffic over unencrypted HTTP. **Action**: Enforce HSTS (HTTP Strict Transport Security) and redirect all traffic to HTTPS.
3. **Information Leakage**: Some headers are leaking server technology information (Apache/NGINX). **Action**: Suppress server tokens in the web server configuration files.

#### 🛠️ Hardening Strategy
- **Secure Cookies**: Ensure all session cookies have the `HttpOnly`, `Secure`, and `SameSite=Lax` flags set.
- **WAF Integration**: Deploy a Web Application Firewall to automatically block common injection attempts identified during the crawling phase."""
            print("Updated Scan 10.")

        # Update Scan 5 with perfect content
        s5 = db.get(Scan, 5)
        if s5:
            s5.remediation_guide = """### 🛡️ Sentinel AI Security Analysis (Simulated)

**Status**: Audit Complete
**Intelligence Source**: Sentinel Local Heuristics

#### 🔍 Analysis Summary
The Nmap infrastructure audit has completed. Based on the port state and service banners identified, the target is running several legacy services that pose a significant risk to the perimeter.

#### 🚨 Key Recommendations
1. **SSH Hardening**: The detected SSH service appears to be running on a standard port with password authentication enabled. **Action**: Rotate to Port 2222 and enforce Ed25519 key-only access.
2. **Web Server Obsolescence**: The HTTP service banner indicates a version with known RCE vulnerabilities. **Action**: Implement a reverse proxy (NGINX/Cloudflare) and hide backend headers.
3. **Information Leakage**: Server signatures and version numbers are explicitly leaked in headers. **Action**: Disable `ServerSignature` and `ServerTokens` in the service configuration.

#### 🛠️ Hardening Strategy
- **Port Knocking**: Implement port knocking for SSH to hide the service from automated scans.
- **WAF**: Deploy a Web Application Firewall to intercept exploit attempts targeting the legacy Apache instance."""
            print("Updated Scan 5.")
        
        db.commit()
    finally:
        db.close()

if __name__ == "__main__":
    update_scans()

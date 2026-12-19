import re

# OWASP Top 10 чабуулдарынын үлгүлөрү (Signatures)
ATTACK_SIGNATURES = {
    "SQL Injection (T1190)": r"(?i)(\b(union|select|insert|drop|update|delete)\b.*\b(from|into|table|where)\b|' OR '1'='1|' OR 1=1|--)",
    "Cross-Site Scripting / XSS (T1059.007)": r"(?i)(<script.*?>|javascript:|onerror=|onload=|<img\s+src=)",
    "Directory Traversal (T1083)": r"(\.\./\.\./|\.\.\\\.\.\\|/etc/passwd|boot\.ini|win\.ini)",
    "Command Injection (T1059)": r"(;|\||&&)\s*(cat|ls|whoami|wget|curl|nc|bash|sh)\b"
}

def inspect_request(http_request):
    detected_threats = []
    for attack_name, pattern in ATTACK_SIGNATURES.items():
        if re.search(pattern, http_request):
            detected_threats.append(attack_name)
    return detected_threats

if __name__ == "__main__":
    print("🛡️ Python Web Application Firewall (WAF) & OWASP Log Hunter")
    print("Type an HTTP request/URL to inspect (or 'exit' to quit):\n")
    
    while True:
        req = input("HTTP Request > ").strip()
        if req.lower() == "exit":
            break
        if not req:
            continue
            
        threats = inspect_request(req)
        if threats:
            print(f"🚨 [BLOCKED] Malicious Payload Detected!")
            for t in threats:
                print(f"   └── Threat Type : {t}")
            print("   └── Action      : HTTP 403 Forbidden (Connection Dropped)\n")
        else:
            print("✅ [ALLOWED] Clean HTTP Request (HTTP 200 OK)\n")

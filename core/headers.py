"""Security headers scanner"""
class HeadersScanner:
    SECURITY_HEADERS = {
        'X-Frame-Options': {'description': 'Protects against clickjacking', 'severity': 'medium'},
        'X-Content-Type-Options': {'description': 'Prevents MIME-sniffing', 'severity': 'medium'},
        'Strict-Transport-Security': {'description': 'Enforces HTTPS', 'severity': 'high'},
        'Content-Security-Policy': {'description': 'Prevents XSS attacks', 'severity': 'high'},
        'X-XSS-Protection': {'description': 'XSS filter', 'severity': 'low'},
        'Referrer-Policy': {'description': 'Controls referrer', 'severity': 'low'},
    }
    DISCLOSURE_HEADERS = ['Server', 'X-Powered-By', 'X-AspNet-Version']
    
    def __init__(self, target, http_client):
        self.target = target
        self.http_client = http_client
    
    def scan(self):
        findings = []
        response = self.http_client.get(self.target)
        if not response:
            return findings
        
        headers = response.headers
        for header, info in self.SECURITY_HEADERS.items():
            if header not in headers:
                findings.append({
                    'type': 'missing_header',
                    'severity': info['severity'],
                    'header': header,
                    'description': f"Missing {header}: {info['description']}"
                })
        
        for header in self.DISCLOSURE_HEADERS:
            if header in headers:
                findings.append({
                    'type': 'info_disclosure',
                    'severity': 'low',
                    'description': f"Info disclosure in {header}: {headers[header]}"
                })
        return findings

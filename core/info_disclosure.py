"""Information disclosure scanner"""
class InfoDisclosure:
    def __init__(self, target, http_client):
        self.target = target
        self.http_client = http_client
    
    def scan(self):
        findings = []
        error_response = self.http_client.get(f"{self.target}/nonexistent-12345")
        if error_response:
            content = error_response.text.lower()
            if any(term in content for term in ['stack trace', 'traceback', 'exception']):
                findings.append({
                    'type': 'verbose_errors',
                    'severity': 'medium',
                    'description': 'Application displays detailed error messages'
                })
            if any(path in content for path in ['/var/www/', '/home/', 'c:\\']):
                findings.append({
                    'type': 'path_disclosure',
                    'severity': 'low',
                    'description': 'Server paths disclosed in errors'
                })
        return findings

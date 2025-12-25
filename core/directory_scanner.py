"""Directory scanner"""
class DirectoryScanner:
    COMMON_FILES = ['robots.txt', '.git/config', '.env', 'phpinfo.php', 
                    'config.php', 'backup.sql', 'web.config']
    ADMIN_PATHS = ['/admin', '/administrator', '/wp-admin', '/phpmyadmin', 
                   '/dashboard', '/cpanel']
    
    def __init__(self, target, http_client):
        self.target = target
        self.http_client = http_client
    
    def scan(self):
        findings = []
        for file in self.COMMON_FILES:
            url = f"{self.target}/{file}"
            response = self.http_client.get(url)
            if response and response.status_code in [200, 301, 302]:
                severity = 'high' if file in ['.git/config', '.env', 'phpinfo.php'] else 'medium'
                findings.append({
                    'type': 'exposed_file',
                    'severity': severity,
                    'description': f"Exposed file: {file} (Status: {response.status_code})"
                })
        
        for path in self.ADMIN_PATHS:
            url = f"{self.target}{path}"
            response = self.http_client.get(url)
            if response and response.status_code in [200, 301, 302]:
                findings.append({
                    'type': 'admin_panel',
                    'severity': 'medium',
                    'description': f"Admin panel found: {path} (Status: {response.status_code})"
                })
        return findings

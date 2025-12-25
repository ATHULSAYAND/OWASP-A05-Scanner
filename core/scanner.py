"""Main scanner"""
from datetime import datetime
from utils.colors import Colors
from utils.http_client import HTTPClient
from core.headers import HeadersScanner
from core.directory_scanner import DirectoryScanner
from core.info_disclosure import InfoDisclosure

class A05Scanner:
    def __init__(self, target):
        self.target = HTTPClient.normalize_url(target)
        self.http_client = HTTPClient()
        self.results = {
            'target': self.target,
            'timestamp': datetime.now().isoformat(),
            'findings': []
        }
    
    def run(self, modules=['all']):
        print(Colors.header("A05 Security Scanner"))
        print(Colors.info(f"Target: {self.target}"))
        print(Colors.info(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"))
        print()
        
        if not self._check_target():
            print(Colors.error("Target unreachable!"))
            return self.results
        
        if 'all' in modules or 'headers' in modules:
            self._scan_headers()
        if 'all' in modules or 'dirs' in modules:
            self._scan_directories()
        if 'all' in modules or 'info' in modules:
            self._scan_info_disclosure()
        
        print(Colors.header("Scan Complete"))
        self._print_summary()
        return self.results
    
    def _check_target(self):
        print(Colors.info("Checking target..."))
        response = self.http_client.get(self.target)
        if response:
            print(Colors.success(f"Target reachable (Status: {response.status_code})"))
            return True
        return False
    
    def _scan_headers(self):
        print(Colors.info("Scanning security headers..."))
        scanner = HeadersScanner(self.target, self.http_client)
        findings = scanner.scan()
        self.results['findings'].extend(findings)
        self._print_findings(findings, "Headers")
    
    def _scan_directories(self):
        print(Colors.info("Scanning directories..."))
        scanner = DirectoryScanner(self.target, self.http_client)
        findings = scanner.scan()
        self.results['findings'].extend(findings)
        self._print_findings(findings, "Directories")
    
    def _scan_info_disclosure(self):
        print(Colors.info("Checking info disclosure..."))
        scanner = InfoDisclosure(self.target, self.http_client)
        findings = scanner.scan()
        self.results['findings'].extend(findings)
        self._print_findings(findings, "Info Disclosure")
    
    def _print_findings(self, findings, module):
        if findings:
            for f in findings:
                sev = f.get('severity', 'info').upper()
                if sev == 'CRITICAL':
                    print(Colors.critical(f['description']))
                elif sev == 'HIGH':
                    print(Colors.error(f['description']))
                elif sev == 'MEDIUM':
                    print(Colors.warning(f['description']))
                else:
                    print(Colors.info(f['description']))
        else:
            print(Colors.success(f"{module}: No issues"))
        print()
    
    def _print_summary(self):
        total = len(self.results['findings'])
        critical = len([f for f in self.results['findings'] if f.get('severity') == 'critical'])
        high = len([f for f in self.results['findings'] if f.get('severity') == 'high'])
        medium = len([f for f in self.results['findings'] if f.get('severity') == 'medium'])
        low = len([f for f in self.results['findings'] if f.get('severity') == 'low'])
        
        print(Colors.info(f"Total: {total}"))
        if critical: print(Colors.critical(f"Critical: {critical}"))
        if high: print(Colors.error(f"High: {high}"))
        if medium: print(Colors.warning(f"Medium: {medium}"))
        if low: print(Colors.info(f"Low: {low}"))

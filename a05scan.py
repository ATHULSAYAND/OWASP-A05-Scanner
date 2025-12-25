#!/usr/bin/env python3
"""A05 Security Misconfiguration Scanner"""
import argparse
import sys
from datetime import datetime
from core.scanner import A05Scanner
from core.reporter import Reporter
from utils.colors import Colors

BANNER = """
╔═══════════════════════════════════════════════════════════╗
║    █████╗  ██████╗ ███████╗   ███████╗ ██████╗ █████╗    ║
║   ██╔══██╗██╔═████╗██╔════╝   ██╔════╝██╔════╝██╔══██╗   ║
║   ███████║██║██╔██║███████╗   ███████╗██║     ███████║   ║
║   ██╔══██║████╔╝██║╚════██║   ╚════██║██║     ██╔══██║   ║
║   ██║  ██║╚██████╔╝███████║   ███████║╚██████╗██║  ██║   ║
║   ╚═╝  ╚═╝ ╚═════╝ ╚══════╝   ╚══════╝ ╚═════╝╚═╝  ╚═╝   ║
║                                                           ║
║        OWASP A05 Security Misconfiguration Scanner       ║
║                      Version 1.0                          ║
╚═══════════════════════════════════════════════════════════╝
"""

def parse_args():
    parser = argparse.ArgumentParser(description='A05 Security Scanner')
    parser.add_argument('-u', '--url', required=True, help='Target URL')
    parser.add_argument('--full', action='store_true', help='Run all modules')
    parser.add_argument('--headers', action='store_true', help='Scan headers')
    parser.add_argument('--dirs', action='store_true', help='Scan directories')
    parser.add_argument('--info', action='store_true', help='Check info disclosure')
    parser.add_argument('-o', '--output', choices=['json', 'html'], help='Output format')
    return parser.parse_args()

def main():
    print(Colors.CYAN + BANNER + Colors.RESET)
    args = parse_args()
    
    modules = []
    if args.full:
        modules = ['all']
    else:
        if args.headers: modules.append('headers')
        if args.dirs: modules.append('dirs')
        if args.info: modules.append('info')
        if not modules: modules = ['all']
    
    try:
        scanner = A05Scanner(args.url)
        results = scanner.run(modules)
        
        if args.output:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            if args.output == 'json':
                Reporter.generate_json(results, f'reports/scan_{timestamp}.json')
            elif args.output == 'html':
                Reporter.generate_html(results, f'reports/scan_{timestamp}.html')
    
    except KeyboardInterrupt:
        print("\n" + Colors.warning("Interrupted"))
        sys.exit(0)
    except Exception as e:
        print(Colors.error(f"Error: {e}"))
        sys.exit(1)

if __name__ == '__main__':
    main()

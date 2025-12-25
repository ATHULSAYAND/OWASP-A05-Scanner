"""Report generator"""
import json

class Reporter:
    @staticmethod
    def generate_json(results, output_file):
        with open(output_file, 'w') as f:
            json.dump(results, f, indent=2)
        print(f"JSON report saved: {output_file}")
    
    @staticmethod
    def generate_html(results, output_file):
        html = f"""<!DOCTYPE html>
<html>
<head><title>A05 Scanner Report</title>
<style>
body {{ font-family: Arial; margin: 20px; }}
.header {{ background: #3498db; color: white; padding: 20px; }}
.finding {{ margin: 10px 0; padding: 15px; border-left: 4px solid; }}
.critical {{ border-color: #e74c3c; background: #fadbd8; }}
.high {{ border-color: #e67e22; background: #fdebd0; }}
.medium {{ border-color: #f39c12; background: #fcf3cf; }}
.low {{ border-color: #3498db; background: #d6eaf8; }}
</style>
</head>
<body>
<div class="header">
<h1>A05 Security Report</h1>
<p>Target: {results['target']}</p>
<p>Date: {results['timestamp']}</p>
</div>
<h2>Findings ({len(results['findings'])})</h2>
"""
        for i, finding in enumerate(results['findings'], 1):
            severity = finding.get('severity', 'info')
            html += f"""
<div class="finding {severity}">
<h3>#{i} - {severity.upper()}</h3>
<p>{finding.get('description', 'N/A')}</p>
</div>
"""
        html += "</body></html>"
        with open(output_file, 'w') as f:
            f.write(html)
        print(f"HTML report saved: {output_file}")

#!/usr/bin/env python3
"""
Python-based Allure Report Server
Serves Allure reports without requiring Node.js/npm
"""
import http.server
import socketserver
import webbrowser
import os
import sys
import json
import shutil
from pathlib import Path
import threading
import time

def find_free_port(start_port=8080):
    """Find a free port starting from start_port"""
    import socket
    for port in range(start_port, start_port + 100):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.bind(('localhost', port))
                return port
        except OSError:
            continue
    return start_port

def generate_html_report():
    """Generate a simple HTML report from Allure results"""
    results_dir = Path("allure-results")
    report_dir = Path("allure-report-simple")
    
    if not results_dir.exists():
        print("❌ allure-results directory not found!")
        print("Please run tests first: python -m pytest tests/ --alluredir=allure-results")
        return False
    
    # Create report directory
    report_dir.mkdir(exist_ok=True)
    
    # Read test results
    test_results = []
    attachments = []
    
    for file in results_dir.glob("*-result.json"):
        try:
            with open(file, 'r', encoding='utf-8') as f:
                result = json.load(f)
                test_results.append(result)
        except Exception as e:
            print(f"Error reading {file}: {e}")
    
    # Copy attachments
    for file in results_dir.glob("*-attachment.*"):
        try:
            shutil.copy(file, report_dir / file.name)
            attachments.append(file.name)
        except Exception as e:
            print(f"Error copying {file}: {e}")
    
    # Generate HTML
    html_content = generate_html_content(test_results, attachments)
    
    with open(report_dir / "index.html", 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"✅ Simple HTML report generated in: {report_dir.absolute()}")
    return True

def generate_html_content(test_results, attachments):
    """Generate HTML content for the report"""
    total_tests = len(test_results)
    passed_tests = sum(1 for r in test_results if r.get('status') == 'passed')
    failed_tests = sum(1 for r in test_results if r.get('status') == 'failed')
    
    html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SauceDemo Test Results</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 20px;
            background-color: #f5f5f5;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        .header {{
            text-align: center;
            border-bottom: 3px solid #007ACC;
            padding-bottom: 20px;
            margin-bottom: 30px;
        }}
        .stats {{
            display: flex;
            justify-content: space-around;
            margin-bottom: 30px;
        }}
        .stat-card {{
            background: #f8f9fa;
            padding: 20px;
            border-radius: 8px;
            text-align: center;
            min-width: 120px;
        }}
        .stat-number {{
            font-size: 2em;
            font-weight: bold;
            margin-bottom: 5px;
        }}
        .passed {{ color: #28a745; }}
        .failed {{ color: #dc3545; }}
        .total {{ color: #007ACC; }}
        .test-item {{
            border: 1px solid #ddd;
            margin: 10px 0;
            border-radius: 5px;
            overflow: hidden;
        }}
        .test-header {{
            background: #f8f9fa;
            padding: 15px;
            cursor: pointer;
            border-bottom: 1px solid #ddd;
        }}
        .test-header:hover {{
            background: #e9ecef;
        }}
        .test-details {{
            padding: 15px;
            display: none;
        }}
        .test-details.show {{
            display: block;
        }}
        .status-badge {{
            padding: 4px 8px;
            border-radius: 4px;
            color: white;
            font-size: 0.8em;
            margin-left: 10px;
        }}
        .status-passed {{
            background-color: #28a745;
        }}
        .status-failed {{
            background-color: #dc3545;
        }}
        .attachments {{
            margin-top: 15px;
        }}
        .attachment {{
            display: inline-block;
            margin: 5px;
            padding: 5px 10px;
            background: #007ACC;
            color: white;
            text-decoration: none;
            border-radius: 3px;
            font-size: 0.9em;
        }}
        .attachment:hover {{
            background: #005a99;
        }}
        .steps {{
            margin: 15px 0;
        }}
        .step {{
            background: #f8f9fa;
            margin: 5px 0;
            padding: 10px;
            border-left: 3px solid #007ACC;
        }}
        pre {{
            background: #f4f4f4;
            padding: 10px;
            border-radius: 3px;
            overflow-x: auto;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🎯 SauceDemo Test Results</h1>
            <p>Playwright Automation Test Report</p>
        </div>
        
        <div class="stats">
            <div class="stat-card">
                <div class="stat-number total">{total_tests}</div>
                <div>Total Tests</div>
            </div>
            <div class="stat-card">
                <div class="stat-number passed">{passed_tests}</div>
                <div>Passed</div>
            </div>
            <div class="stat-card">
                <div class="stat-number failed">{failed_tests}</div>
                <div>Failed</div>
            </div>
            <div class="stat-card">
                <div class="stat-number total">{len(attachments)}</div>
                <div>Attachments</div>
            </div>
        </div>
        
        <div class="tests">
"""
    
    for i, result in enumerate(test_results):
        name = result.get('name', f'Test {i+1}')
        status = result.get('status', 'unknown')
        full_name = result.get('fullName', name)
        
        # Get test attachments
        test_attachments = [att for att in attachments if result.get('uuid', '') in att]
        
        # Get steps
        steps = result.get('steps', [])
        
        status_class = f"status-{status}" if status in ['passed', 'failed'] else "status-unknown"
        
        html += f"""
            <div class="test-item">
                <div class="test-header" onclick="toggleDetails('test-{i}')">
                    <strong>{name}</strong>
                    <span class="status-badge {status_class}">{status.upper()}</span>
                </div>
                <div class="test-details" id="test-{i}">
                    <p><strong>Full Name:</strong> {full_name}</p>
        """
        
        if steps:
            html += "<div class='steps'><h4>📋 Test Steps:</h4>"
            for step in steps:
                step_name = step.get('name', 'Unknown Step')
                step_status = step.get('status', 'unknown')
                html += f"<div class='step'>✓ {step_name} ({step_status})</div>"
            html += "</div>"
        
        if test_attachments:
            html += "<div class='attachments'><h4>📎 Attachments:</h4>"
            for att in test_attachments:
                if att.endswith('.png'):
                    html += f"<a href='{att}' class='attachment' target='_blank'>📸 Screenshot</a>"
                elif att.endswith('.txt'):
                    html += f"<a href='{att}' class='attachment' target='_blank'>📄 Log</a>"
                else:
                    html += f"<a href='{att}' class='attachment' target='_blank'>📋 {att}</a>"
            html += "</div>"
        
        html += "</div></div>"
    
    html += """
        </div>
    </div>
    
    <script>
        function toggleDetails(id) {
            var element = document.getElementById(id);
            element.classList.toggle('show');
        }
        
        // Auto-expand failed tests
        document.addEventListener('DOMContentLoaded', function() {
            var failedTests = document.querySelectorAll('.status-failed');
            failedTests.forEach(function(badge) {
                var header = badge.parentElement;
                var testId = header.onclick.toString().match(/test-\\d+/)[0];
                if (testId) {
                    document.getElementById(testId).classList.add('show');
                }
            });
        });
    </script>
</body>
</html>
"""
    return html

def serve_report(port=8080):
    """Serve the report using Python's built-in HTTP server"""
    report_dir = Path("allure-report-simple")
    
    if not report_dir.exists():
        if not generate_html_report():
            return
    
    # Change to report directory
    os.chdir(report_dir)
    
    # Find free port
    port = find_free_port(port)
    
    print(f"🚀 Starting server on http://localhost:{port}")
    print(f"📁 Serving from: {report_dir.absolute()}")
    
    try:
        with socketserver.TCPServer(("", port), http.server.SimpleHTTPRequestHandler) as httpd:
            # Open browser after a short delay
            def open_browser():
                time.sleep(2)
                webbrowser.open(f"http://localhost:{port}")
            
            browser_thread = threading.Thread(target=open_browser)
            browser_thread.daemon = True
            browser_thread.start()
            
            print(f"✅ Server started! Opening http://localhost:{port} in browser...")
            print("Press Ctrl+C to stop the server")
            
            httpd.serve_forever()
            
    except KeyboardInterrupt:
        print("\\n🛑 Server stopped")
    except Exception as e:
        print(f"❌ Error starting server: {e}")
    finally:
        # Change back to original directory
        os.chdir("..")

def main():
    """Main function"""
    print("🎯 SauceDemo Allure Report Server")
    print("=" * 40)
    
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except ValueError:
            port = 8080
    else:
        port = 8080
    
    serve_report(port)

if __name__ == "__main__":
    main()

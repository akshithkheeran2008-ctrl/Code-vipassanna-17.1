from http.server import BaseHTTPRequestHandler

HTML = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Project 1 - Predict Enterprise VIP Churn &amp; Revenue Risk</title>
  <style>
    body { font-family: system-ui, -apple-system, sans-serif; max-width: 700px; margin: 60px auto; padding: 0 24px; line-height: 1.6; color: #1f2937; }
    h1 { color: #111827; margin-bottom: 8px; }
    .badge { display: inline-block; background: #e0e7ff; color: #3730a3; padding: 4px 10px; border-radius: 999px; font-size: 13px; font-weight: 600; margin-bottom: 16px; }
    a { color: #1a73e8; text-decoration: none; }
    a:hover { text-decoration: underline; }
    ul { padding-left: 20px; }
    li { margin: 8px 0; }
  </style>
</head>
<body>
  <div class="badge">AuraRetail Enterprise Agentic Data Science &middot; Part 1 of 5</div>
  <h1>Predict Enterprise VIP Churn &amp; Revenue Risk</h1>
  <p>BigQuery ML and Gemini Data Science Agent predicting VIP churn and fulfillment risk.</p>
  <ul>
    <li><a href="https://github.com/akshithkheeran2008-ctrl/Code-vipassanna-17.1">GitHub Repository (Code-vipassanna-17.1)</a></li>
    <li><a href="https://auraretail-command-center-2cqdj5mslq-uc.a.run.app">Live Multi-Agent Command Center (Google Cloud Run)</a></li>
  </ul>
</body>
</html>"""

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(HTML.encode("utf-8"))

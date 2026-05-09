"""Flask web server for viewing reports."""

from flask import Flask, render_template_string, jsonify


def create_app(report_data: dict = None):
    """Create Flask app with report data."""
    app = Flask(__name__, static_folder='static', template_folder='templates')

    @app.route("/")
    def index():
        if report_data is None:
            return render_template_string("""
                <!DOCTYPE html>
                <html>
                <head><title>CodeGuardian</title></head>
                <body style="background:#0d1117;color:#c9d1d9;font-family:sans-serif;text-align:center;padding:4rem;">
                    <h1>CodeGuardian</h1>
                    <p>No report data loaded. Use <code>codeguardian serve report.json</code></p>
                </body>
                </html>
            """)

        from .report_generator import generate_html_report
        from ..models.report import Report

        report = Report(
            project_name=report_data.get("project_name", "Unknown"),
            project_path=report_data.get("project_path", ""),
            generated_at=report_data.get("generated_at", ""),
            issues=[],
        )

        return generate_html_report(report)

    @app.route("/api/report")
    def api_report():
        if report_data is None:
            return jsonify({"error": "No report data"}), 404
        return jsonify(report_data)

    return app

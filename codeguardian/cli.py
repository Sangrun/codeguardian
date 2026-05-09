"""Command-line interface."""

import sys
import os
import json
from pathlib import Path

import click

from .core.analyzer import Analyzer
from .core.reporter import Reporter
from .web.server import create_app


def _print_banner():
    print("=" * 60)
    print("  CodeGuardian - AI-Powered Code Review Agent")
    print("  Powered by MiMo-V2.5-Pro")
    print("=" * 60)


def _print_summary(report):
    summary = report.summary
    print(f"\nProject: {report.project_name}")
    print(f"Score: {summary['score']}/100 (Grade: {summary['grade']})")
    print(f"Total Issues: {summary['total_issues']}")
    print("\nSeverity Distribution:")
    for sev, count in summary['severity_counts'].items():
        if count > 0:
            print(f"  {sev.upper()}: {count}")


@click.group()
@click.version_option(version="0.1.0", prog_name="codeguardian")
def main():
    """CodeGuardian - AI-powered code review agent."""
    pass


@main.command()
@click.argument("path", type=click.Path(exists=True, file_okay=False, dir_okay=True))
@click.option("--output", "-o", type=click.Path(), help="Output file path")
@click.option("--format", "format_", type=click.Choice(["json", "markdown", "html"]), default="json", help="Output format")
@click.option("--project-name", "-n", help="Project name")
@click.option("--verbose", "-v", is_flag=True, help="Verbose output")
def scan(path: str, output: str, format_: str, project_name: str, verbose: bool):
    """Scan a project and generate a review report."""
    analyzer = Analyzer()
    reporter = Reporter()

    print("Scanning repository...")
    report = analyzer.analyze(path, project_name)
    print("Analysis complete!")

    _print_summary(report)

    if verbose and report.issues:
        print("\nTop Issues:")
        severity_order = {"critical": 0, "high": 1, "medium": 2, "low": 3, "info": 4}
        sorted_issues = sorted(report.issues, key=lambda x: (
            severity_order.get(x.severity.value, 5),
            x.file_path,
        ))[:20]
        for issue in sorted_issues:
            print(f"  [{issue.severity.value.upper()}] {issue.file_path}:{issue.line_start} - {issue.title}")

    if output:
        output_path = Path(output)
        if format_ == "json":
            content = reporter.to_json(report)
            output_path = output_path.with_suffix(".json")
        elif format_ == "markdown":
            content = reporter.to_markdown(report)
            output_path = output_path.with_suffix(".md")
        elif format_ == "html":
            from .web.report_generator import generate_html_report
            content = generate_html_report(report)
            output_path = output_path.with_suffix(".html")

        output_path.write_text(content, encoding="utf-8")
        print(f"\nReport saved to: {output_path}")
    else:
        if format_ == "json":
            print(reporter.to_json(report))
        elif format_ == "markdown":
            print(reporter.to_markdown(report))


@main.command()
@click.argument("report_path", type=click.Path(exists=True))
@click.option("--host", default="127.0.0.1", help="Host to bind to")
@click.option("--port", "-p", default=5000, help="Port to bind to")
def serve(report_path: str, host: str, port: int):
    """Start web server to view a report."""
    report_data = json.loads(Path(report_path).read_text(encoding="utf-8"))

    app = create_app(report_data)
    print(f"Starting server at http://{host}:{port}")
    print("Press Ctrl+C to stop")
    app.run(host=host, port=port, debug=False)


@main.command()
@click.argument("path", type=click.Path(exists=True, file_okay=False, dir_okay=True))
@click.option("--output", "-o", type=click.Path(), default="report.html", help="Output HTML file")
def report(path: str, output: str):
    """Generate an HTML report for a project."""
    analyzer = Analyzer()

    print("Analyzing project...")
    result = analyzer.analyze(path)
    print("Generating HTML report...")

    from .web.report_generator import generate_html_report
    html = generate_html_report(result)

    output_path = Path(output)
    output_path.write_text(html, encoding="utf-8")

    print(f"HTML report generated: {output_path.absolute()}")


if __name__ == "__main__":
    main()

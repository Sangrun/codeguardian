"""HTML report generator."""

import json
from typing import Dict, Any

from ..models.report import Report


def generate_html_report(report: Report) -> str:
    """Generate a dark-themed HTML report."""

    report_data = report.to_dict()
    report_json = json.dumps(report_data, ensure_ascii=False)

    severity_colors = {
        "critical": "#ef4444",
        "high": "#f97316",
        "medium": "#eab308",
        "low": "#3b82f6",
        "info": "#6b7280",
    }

    category_icons = {
        "architecture": "🏗️",
        "code_quality": "✨",
        "security": "🔒",
        "performance": "⚡",
        "style": "🎨",
    }

    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CodeGuardian Report - {report.project_name}</title>
    <style>
        :root {{
            --bg-primary: #0d1117;
            --bg-secondary: #161b22;
            --bg-tertiary: #21262d;
            --border-color: #30363d;
            --text-primary: #c9d1d9;
            --text-secondary: #8b949e;
            --text-muted: #6e7681;
            --accent-blue: #58a6ff;
            --accent-green: #3fb950;
            --accent-red: #f85149;
            --accent-orange: #f0883e;
            --accent-yellow: #d29922;
            --font-mono: 'SF Mono', Monaco, 'Cascadia Code', monospace;
            --font-sans: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;
        }}

        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: var(--font-sans);
            background: var(--bg-primary);
            color: var(--text-primary);
            line-height: 1.6;
            min-height: 100vh;
        }}

        .container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 2rem;
        }}

        header {{
            text-align: center;
            padding: 3rem 0;
            border-bottom: 1px solid var(--border-color);
            margin-bottom: 2rem;
        }}

        header h1 {{
            font-size: 2.5rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
            background: linear-gradient(135deg, var(--accent-blue), var(--accent-green));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }}

        header .subtitle {{
            color: var(--text-secondary);
            font-size: 1.1rem;
        }}

        .score-card {{
            background: var(--bg-secondary);
            border: 1px solid var(--border-color);
            border-radius: 12px;
            padding: 2rem;
            text-align: center;
            margin-bottom: 2rem;
        }}

        .score-value {{
            font-size: 4rem;
            font-weight: 700;
            font-family: var(--font-mono);
        }}

        .score-grade {{
            font-size: 1.5rem;
            font-weight: 600;
            padding: 0.25rem 1rem;
            border-radius: 20px;
            display: inline-block;
            margin-top: 0.5rem;
        }}

        .grade-a {{ background: rgba(63, 185, 80, 0.2); color: var(--accent-green); }}
        .grade-b {{ background: rgba(88, 166, 255, 0.2); color: var(--accent-blue); }}
        .grade-c {{ background: rgba(210, 153, 34, 0.2); color: var(--accent-yellow); }}
        .grade-d {{ background: rgba(240, 136, 62, 0.2); color: var(--accent-orange); }}
        .grade-f {{ background: rgba(248, 81, 73, 0.2); color: var(--accent-red); }}

        .metrics-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 1rem;
            margin-bottom: 2rem;
        }}

        .metric-card {{
            background: var(--bg-secondary);
            border: 1px solid var(--border-color);
            border-radius: 8px;
            padding: 1.5rem;
            text-align: center;
        }}

        .metric-value {{
            font-size: 2rem;
            font-weight: 700;
            color: var(--accent-blue);
            font-family: var(--font-mono);
        }}

        .metric-label {{
            color: var(--text-secondary);
            font-size: 0.875rem;
            margin-top: 0.25rem;
        }}

        .severity-chart {{
            display: flex;
            gap: 0.5rem;
            margin-bottom: 2rem;
            height: 40px;
            border-radius: 8px;
            overflow: hidden;
        }}

        .severity-bar {{
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-weight: 600;
            font-size: 0.875rem;
            min-width: 40px;
        }}

        .filters {{
            display: flex;
            gap: 0.5rem;
            flex-wrap: wrap;
            margin-bottom: 1.5rem;
        }}

        .filter-btn {{
            background: var(--bg-tertiary);
            border: 1px solid var(--border-color);
            color: var(--text-secondary);
            padding: 0.5rem 1rem;
            border-radius: 6px;
            cursor: pointer;
            font-size: 0.875rem;
            transition: all 0.2s;
        }}

        .filter-btn:hover, .filter-btn.active {{
            background: var(--accent-blue);
            color: white;
            border-color: var(--accent-blue);
        }}

        .issues-list {{
            display: flex;
            flex-direction: column;
            gap: 1rem;
        }}

        .issue-card {{
            background: var(--bg-secondary);
            border: 1px solid var(--border-color);
            border-radius: 8px;
            overflow: hidden;
            transition: border-color 0.2s;
        }}

        .issue-card:hover {{
            border-color: var(--accent-blue);
        }}

        .issue-header {{
            padding: 1rem 1.5rem;
            display: flex;
            align-items: center;
            gap: 1rem;
            cursor: pointer;
            user-select: none;
        }}

        .severity-badge {{
            padding: 0.25rem 0.75rem;
            border-radius: 4px;
            font-size: 0.75rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }}

        .issue-title {{
            flex: 1;
            font-weight: 600;
        }}

        .issue-location {{
            color: var(--text-muted);
            font-family: var(--font-mono);
            font-size: 0.875rem;
        }}

        .issue-body {{
            padding: 0 1.5rem 1.5rem;
            display: none;
        }}

        .issue-card.expanded .issue-body {{
            display: block;
        }}

        .issue-description {{
            color: var(--text-secondary);
            margin-bottom: 1rem;
        }}

        .code-block {{
            background: var(--bg-primary);
            border: 1px solid var(--border-color);
            border-radius: 6px;
            padding: 1rem;
            font-family: var(--font-mono);
            font-size: 0.875rem;
            overflow-x: auto;
            margin-bottom: 1rem;
        }}

        .fix-section {{
            background: rgba(63, 185, 80, 0.1);
            border: 1px solid rgba(63, 185, 80, 0.3);
            border-radius: 6px;
            padding: 1rem;
        }}

        .fix-section h4 {{
            color: var(--accent-green);
            margin-bottom: 0.5rem;
        }}

        .no-issues {{
            text-align: center;
            padding: 4rem;
            color: var(--text-secondary);
        }}

        .no-issues h2 {{
            color: var(--accent-green);
            margin-bottom: 1rem;
        }}

        footer {{
            text-align: center;
            padding: 2rem;
            color: var(--text-muted);
            border-top: 1px solid var(--border-color);
            margin-top: 2rem;
        }}

        .toggle-icon {{
            transition: transform 0.2s;
        }}

        .issue-card.expanded .toggle-icon {{
            transform: rotate(180deg);
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>CodeGuardian</h1>
            <p class="subtitle">AI-Powered Code Review Report</p>
        </header>

        <div class="score-card">
            <div class="score-value" style="color: {severity_colors.get('critical' if report.summary['score'] < 60 else 'high' if report.summary['score'] < 70 else 'medium' if report.summary['score'] < 80 else 'low' if report.summary['score'] < 90 else 'info', '#3fb950')}">
                {report.summary['score']}
            </div>
            <div class="score-grade grade-{report.summary['grade'].lower()}">
                Grade {report.summary['grade']}
            </div>
            <p style="color: var(--text-secondary); margin-top: 1rem;">
                {report.project_name} &middot; {report.metrics.total_files if report.metrics else 0} files &middot; {report.summary['total_issues']} issues
            </p>
        </div>

        <div class="metrics-grid">
            <div class="metric-card">
                <div class="metric-value">{report.metrics.total_lines_of_code if report.metrics else 0}</div>
                <div class="metric-label">Lines of Code</div>
            </div>
            <div class="metric-card">
                <div class="metric-value">{report.metrics.total_functions if report.metrics else 0}</div>
                <div class="metric-label">Functions</div>
            </div>
            <div class="metric-card">
                <div class="metric-value">{report.metrics.average_cyclomatic_complexity if report.metrics else 0}</div>
                <div class="metric-label">Avg Complexity</div>
            </div>
            <div class="metric-card">
                <div class="metric-value">{report.metrics.comment_ratio if report.metrics else 0}%</div>
                <div class="metric-label">Comment Ratio</div>
            </div>
        </div>

        <div class="severity-chart" id="severityChart">
        </div>

        <div class="filters">
            <button class="filter-btn active" data-filter="all">All ({report.summary['total_issues']})</button>
            <button class="filter-btn" data-filter="critical">Critical ({report.summary['severity_counts'].get('critical', 0)})</button>
            <button class="filter-btn" data-filter="high">High ({report.summary['severity_counts'].get('high', 0)})</button>
            <button class="filter-btn" data-filter="medium">Medium ({report.summary['severity_counts'].get('medium', 0)})</button>
            <button class="filter-btn" data-filter="low">Low ({report.summary['severity_counts'].get('low', 0)})</button>
            <button class="filter-btn" data-filter="info">Info ({report.summary['severity_counts'].get('info', 0)})</button>
        </div>

        <div class="issues-list" id="issuesList">
        </div>
    </div>

    <footer>
        <p>Generated by CodeGuardian on {report.generated_at}</p>
        <p style="font-size: 0.875rem; margin-top: 0.5rem;">
            Powered by MiMo-V2.5-Pro &middot; 
            <a href="https://github.com/yourusername/codeguardian" style="color: var(--accent-blue);">GitHub</a>
        </p>
    </footer>

    <script>
        const reportData = {report_json};
        const severityColors = {json.dumps(severity_colors)};
        const categoryIcons = {json.dumps(category_icons)};

        function renderSeverityChart() {{
            const chart = document.getElementById('severityChart');
            const counts = reportData.summary.severity_counts;
            const total = reportData.summary.total_issues;

            if (total === 0) {{
                chart.style.display = 'none';
                return;
            }}

            const order = ['critical', 'high', 'medium', 'low', 'info'];
            order.forEach(sev => {{
                const count = counts[sev] || 0;
                if (count > 0) {{
                    const bar = document.createElement('div');
                    bar.className = 'severity-bar';
                    bar.style.background = severityColors[sev];
                    bar.style.width = `${{(count / total * 100)}}%`;
                    bar.textContent = count;
                    chart.appendChild(bar);
                }}
            }});
        }}

        function renderIssues(filter = 'all') {{
            const container = document.getElementById('issuesList');
            container.innerHTML = '';

            let issues = reportData.issues;
            if (filter !== 'all') {{
                issues = issues.filter(i => i.severity === filter);
            }}

            if (issues.length === 0) {{
                container.innerHTML = `
                    <div class="no-issues">
                        <h2>No Issues Found</h2>
                        <p>Great job! No issues match the current filter.</p>
                    </div>
                `;
                return;
            }}

            issues.sort((a, b) => {{
                const sevOrder = {{critical: 0, high: 1, medium: 2, low: 3, info: 4}};
                return sevOrder[a.severity] - sevOrder[b.severity];
            }});

            issues.forEach(issue => {{
                const card = document.createElement('div');
                card.className = 'issue-card';
                card.dataset.severity = issue.severity;

                const icon = categoryIcons[issue.category] || '🔍';

                var snippet_html = issue.code_snippet ? '<div class="code-block">' + escapeHtml(issue.code_snippet) + '</div>' : '';
                var fix_html = issue.fix_suggestion ? '<div class="fix-section"><h4>Fix Suggestion</h4><p>' + issue.fix_suggestion + '</p>' + (issue.fix_code ? '<div class="code-block">' + escapeHtml(issue.fix_code) + '</div>' : '') + '</div>' : '';
                card.innerHTML = '<div class="issue-header" onclick="toggleIssue(this)"><span class="severity-badge" style="background: ' + severityColors[issue.severity] + '20; color: ' + severityColors[issue.severity] + ';">' + issue.severity + '</span><span class="issue-title">' + icon + ' ' + issue.title + '</span><span class="issue-location">' + issue.file_path + ':' + issue.line_start + '</span><span class="toggle-icon">▼</span></div><div class="issue-body"><p class="issue-description">' + issue.description + '</p>' + snippet_html + fix_html + '</div>';

                container.appendChild(card);
            }});
        }}

        function toggleIssue(header) {{
            const card = header.closest('.issue-card');
            card.classList.toggle('expanded');
        }}

        function escapeHtml(text) {{
            const div = document.createElement('div');
            div.textContent = text;
            return div.innerHTML;
        }}

        document.querySelectorAll('.filter-btn').forEach(btn => {{
            btn.addEventListener('click', () => {{
                document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
                btn.classList.add('active');
                renderIssues(btn.dataset.filter);
            }});
        }});

        renderSeverityChart();
        renderIssues();
    </script>
</body>
</html>
'''
    return html

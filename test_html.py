import sys
sys.path.insert(0, r'z:\Mimo test')

from codeguardian.core.analyzer import Analyzer
from codeguardian.core.reporter import Reporter
from codeguardian.web.report_generator import generate_html_report

a = Analyzer()
r = a.analyze(r'z:\Mimo test\examples\sample_project', 'sample')

reporter = Reporter()

# JSON
json_report = reporter.to_json(r)
with open(r'z:\Mimo test\report.json', 'w', encoding='utf-8') as f:
    f.write(json_report)
print("JSON report saved")

# HTML
html_report = generate_html_report(r)
with open(r'z:\Mimo test\report.html', 'w', encoding='utf-8') as f:
    f.write(html_report)
print("HTML report saved")

# Markdown
md_report = reporter.to_markdown(r)
with open(r'z:\Mimo test\report.md', 'w', encoding='utf-8') as f:
    f.write(md_report)
print("Markdown report saved")

print("\nAll reports generated successfully!")

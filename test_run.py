import sys
sys.path.insert(0, r'z:\Mimo test')

from codeguardian.core.analyzer import Analyzer

a = Analyzer()
r = a.analyze(r'z:\Mimo test\examples\sample_project', 'sample')
print(f"Files: {r.metrics.total_files}")
print(f"Issues: {len(r.issues)}")
print(f"Score: {r.summary['score']}")
print(f"Grade: {r.summary['grade']}")
print("\nSeverity breakdown:")
for sev, count in r.summary['severity_counts'].items():
    if count > 0:
        print(f"  {sev}: {count}")
print("\nCategory breakdown:")
for cat, count in r.summary['category_counts'].items():
    if count > 0:
        print(f"  {cat}: {count}")

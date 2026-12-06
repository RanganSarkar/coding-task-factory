import json
from pathlib import Path
from repository_analyser.scanner import analyse_repository

def create_report(repo_path="click"):
    report = analyse_repository(repo_path)
    output = Path("reports/click_analysis.json")
    output.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"Report saved: {output}")
    return report

if __name__ == "__main__":
    create_report()
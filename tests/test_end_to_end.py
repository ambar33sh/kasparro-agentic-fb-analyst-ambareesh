# tests/test_end_to_end.py
import subprocess, os
def test_run_creates_reports():
    # run script
    cmd = r'python src\run.py "Analyze ROAS drop in last 7 days"'
    res = os.system(cmd)
    assert res == 0
    assert os.path.exists("reports\\insights.json")
    assert os.path.exists("reports\\report.md")

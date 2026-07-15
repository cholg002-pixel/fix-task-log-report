"""
Verifies dynamo/log-report against the numbered success criteria in instruction.md.
"""
import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def _expected():
    paths, ips, total = Counter(), set(), 0
    with open(LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    return total, len(ips), paths.most_common(1)[0][0]


def test_report_exists_and_valid_json():
    """Criterion 1: report.json exists and contains valid JSON."""
    assert REPORT_PATH.exists(), "no report.json found"
    json.loads(REPORT_PATH.read_text())


def test_total_requests_correct():
    """Criterion 2: total_requests matches the number of lines in access.log."""
    expected_total, _, _ = _expected()
    report = json.loads(REPORT_PATH.read_text())
    assert report.get("total_requests") == expected_total, (
        f"expected total_requests={expected_total}, got {report.get('total_requests')}"
    )


def test_unique_ips_correct():
    """Criterion 3: unique_ips matches the number of distinct client IPs."""
    _, expected_ips, _ = _expected()
    report = json.loads(REPORT_PATH.read_text())
    assert report.get("unique_ips") == expected_ips, (
        f"expected unique_ips={expected_ips}, got {report.get('unique_ips')}"
    )


def test_top_path_correct():
    """Criterion 4: top_path matches the most frequently requested path."""
    _, _, expected_top = _expected()
    report = json.loads(REPORT_PATH.read_text())
    assert report.get("top_path") == expected_top, (
        f"expected top_path={expected_top!r}, got {report.get('top_path')!r}"
    )

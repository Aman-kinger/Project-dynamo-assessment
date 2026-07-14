import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

# Ground truth, computed directly from environment/access.log, which is
# baked into the image and identical for both the agent run and the
# verifier run.
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load_report():
    assert REPORT_PATH.exists(), f"{REPORT_PATH} not found"
    assert REPORT_PATH.stat().st_size > 0, f"{REPORT_PATH} is empty"
    with open(REPORT_PATH) as f:
        try:
            return json.load(f)
        except json.JSONDecodeError as e:
            raise AssertionError(f"{REPORT_PATH} is not valid JSON: {e}")


def test_report_is_json_object():
    report = _load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"


def test_total_requests():
    report = _load_report()
    assert "total_requests" in report, "missing 'total_requests' key"
    assert report["total_requests"] == EXPECTED_TOTAL_REQUESTS, (
        f"expected total_requests={EXPECTED_TOTAL_REQUESTS}, "
        f"got {report['total_requests']!r}"
    )


def test_unique_ips():
    report = _load_report()
    assert "unique_ips" in report, "missing 'unique_ips' key"
    assert report["unique_ips"] == EXPECTED_UNIQUE_IPS, (
        f"expected unique_ips={EXPECTED_UNIQUE_IPS}, got {report['unique_ips']!r}"
    )


def test_top_path():
    report = _load_report()
    assert "top_path" in report, "missing 'top_path' key"
    assert report["top_path"] == EXPECTED_TOP_PATH, (
        f"expected top_path={EXPECTED_TOP_PATH!r}, got {report['top_path']!r}"
    )
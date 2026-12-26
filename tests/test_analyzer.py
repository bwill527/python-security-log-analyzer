from analyzer import analyze_logs, load_logs


def test_total_events():
    logs = load_logs("data/security_logs.csv")
    results = analyze_logs(logs)
    assert results["total_events"] == 12


def test_successful_events():
    logs = load_logs("data/security_logs.csv")
    results = analyze_logs(logs)
    assert results["successful_events"] == 5


def test_failed_logins():
    logs = load_logs("data/security_logs.csv")
    results = analyze_logs(logs)
    assert results["failed_logins"] == 7


def test_suspicious_ips():
    logs = load_logs("data/security_logs.csv")
    results = analyze_logs(logs)
    assert results["suspicious_ips"] == {"198.51.100.45": 5}

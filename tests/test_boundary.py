import pandas as pd
import pytest

from analyzer import analyze_logs


@pytest.mark.parametrize(
    "attempts,expected",
    [
        (2, {}),
        (3, {"192.0.2.50": 3}),
        (4, {"192.0.2.50": 4}),
    ],
)
def test_detection_threshold(attempts, expected):
    logs = pd.DataFrame(
        {
            "ip_address": ["192.0.2.50"] * attempts,
            "event": ["LOGIN"] * attempts,
            "status": ["FAILED"] * attempts,
        }
    )

    results = analyze_logs(logs)

    assert results["suspicious_ips"] == expected

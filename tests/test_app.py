from app import app


def test_dashboard():
    with app.test_client() as client:
        response = client.get("/")
        assert response.status_code == 200
        assert b"Security Operations Dashboard" in response.data


def test_report_download():
    with app.test_client() as client:
        response = client.get("/download-report")
        assert response.status_code == 200
        assert response.is_json
        assert "security-report.json" in response.headers["Content-Disposition"]


def test_report_accuracy():
    with app.test_client() as client:
        response = client.get("/download-report")
        data = response.get_json()

        assert data["total_events"] == 12
        assert data["successful_events"] == 5
        assert data["failed_logins"] == 7
        assert data["suspicious_ips"] == {"198.51.100.45": 5}

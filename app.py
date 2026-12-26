from pathlib import Path

import plotly.graph_objects as go
from flask import Flask, jsonify, render_template

from analyzer import analyze_logs, load_logs

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent


@app.route("/")
def dashboard():
    logs = load_logs(BASE_DIR / "data/security_logs.csv")
    results = analyze_logs(logs)

    event_chart = go.Figure(
        data=[
            go.Bar(
                x=["Successful Events", "Failed Logins"],
                y=[
                    results["successful_events"],
                    results["failed_logins"],
                ],
                marker_color=["#22c55e", "#ef4444"],
            )
        ]
    )

    event_chart.update_layout(
        template="plotly_dark",
        paper_bgcolor="#1e293b",
        plot_bgcolor="#1e293b",
        yaxis_title="Number of Events",
        height=350,
    )

    chart_html = event_chart.to_html(
        full_html=False,
        include_plotlyjs=True,
    )

    failed = logs[(logs["event"] == "LOGIN") & (logs["status"] == "FAILED")]

    ip_counts = failed.groupby("ip_address").size()

    ip_chart = go.Figure(
        data=[
            go.Bar(
                x=ip_counts.tolist(),
                y=ip_counts.index.tolist(),
                orientation="h",
                marker_color=[
                    "#ef4444" if count >= 3 else "#22c55e" for count in ip_counts
                ],
            )
        ]
    )

    ip_chart.update_layout(
        template="plotly_dark",
        paper_bgcolor="#1e293b",
        plot_bgcolor="#1e293b",
        xaxis_title="Failed Login Attempts",
        height=350,
    )

    ip_chart.add_vline(
        x=3,
        line_dash="dash",
        line_color="#fbbf24",
    )

    ip_chart_html = ip_chart.to_html(
        full_html=False,
        include_plotlyjs=False,
    )
    return render_template(
        "dashboard.html",
        results=results,
        chart_html=chart_html,
        ip_chart_html=ip_chart_html,
    )


@app.route("/download-report")
def download_report():
    logs = load_logs(BASE_DIR / "data/security_logs.csv")
    results = analyze_logs(logs)

    response = jsonify(results)

    response.headers["Content-Disposition"] = (
        "attachment; filename=security-report.json"
    )

    return response


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)

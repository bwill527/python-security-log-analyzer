import pandas as pd


def load_logs(file_path):
    return pd.read_csv(file_path)


def analyze_logs(logs):
    failed_logins = logs[(logs["event"] == "LOGIN") & (logs["status"] == "FAILED")]

    failed_by_ip = failed_logins.groupby("ip_address").size()

    suspicious_ips = failed_by_ip[failed_by_ip >= 3]

    return {
        "total_events": len(logs),
        "successful_events": int((logs["status"] == "SUCCESS").sum()),
        "failed_logins": len(failed_logins),
        "suspicious_ips": suspicious_ips.to_dict(),
    }


if __name__ == "__main__":
    logs = load_logs("data/security_logs.csv")
    results = analyze_logs(logs)

    print("Security Log Analysis")
    print("---------------------")
    print(f"Total events: {results['total_events']}")
    print(f"Successful events: {results['successful_events']}")
    print(f"Failed logins: {results['failed_logins']}")
    print(f"Suspicious IPs: {results['suspicious_ips']}")

# ==========================================
# alert_engine.py
# ==========================================

def generate_alerts(analysis_results):

    suspicious_events = analysis_results["SuspiciousEvents"]

    alerts = []

    for event in suspicious_events:

        severity = "Low"
        reason = "Suspicious authentication activity detected."

        # Failed Login
        if event["EventID"] == 4625:
            severity = "High"
            reason = "Multiple failed login attempts may indicate a brute-force attack."

        # Administrator Login
        elif event["EventID"] == 4672:
            severity = "Medium"
            reason = "Administrator login detected."

        # Explicit Credential Usage
        elif event["EventID"] == 4648:
            severity = "Medium"
            reason = "Explicit credentials were used."

        alert = {
            "Timestamp": event["Timestamp"],
            "Username": event["Username"],
            "EventID": event["EventID"],
            "SourceIP": event["SourceIP"],
            "Severity": severity,
            "Reason": reason
        }

        # Generate alerts only for Medium and High severity
        if severity in ["Medium", "High"]:
            alerts.append(alert)

    return alerts
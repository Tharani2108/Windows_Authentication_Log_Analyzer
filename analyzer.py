# ==========================================
# analyzer.py
# ==========================================

import pandas as pd


def analyze_logs(file_path):

    # Read authentication log CSV
    df = pd.read_csv(file_path)

    authentication_events = []
    suspicious_events = []

    # Counters
    successful_logins = 0
    failed_logins = 0
    admin_logins = 0
    explicit_credentials = 0

    for _, row in df.iterrows():

        event = {
            "Timestamp": row["Timestamp"],
            "EventID": row["EventID"],
            "Username": row["Username"],
            "LogonType": row["LogonType"],
            "SourceIP": row["SourceIP"],
            "ComputerName": row["ComputerName"],
            "Status": row["Status"]
        }

        authentication_events.append(event)

        # Successful Login
        if row["EventID"] == 4624:
            successful_logins += 1

        # Failed Login
        elif row["EventID"] == 4625:
            failed_logins += 1
            suspicious_events.append(event)

        # Administrator Login
        elif row["EventID"] == 4672:
            admin_logins += 1
            suspicious_events.append(event)

        # Explicit Credential Usage
        elif row["EventID"] == 4648:
            explicit_credentials += 1
            suspicious_events.append(event)

    analysis_results = {
        "TotalEvents": len(df),
        "SuccessfulLogins": successful_logins,
        "FailedLogins": failed_logins,
        "AdministratorLogins": admin_logins,
        "ExplicitCredentialUsage": explicit_credentials,
        "AuthenticationEvents": authentication_events,
        "SuspiciousEvents": suspicious_events
    }

    return analysis_results
# ==========================================
# report_generator.py
# ==========================================

def generate_report(analysis_results, alerts):

    with open("authentication_report.txt", "w") as report:

        report.write("=====================================================\n")
        report.write("      WINDOWS AUTHENTICATION LOG ANALYSIS REPORT\n")
        report.write("=====================================================\n\n")

        # ==================================================
        # 1. Authentication Summary
        # ==================================================
        report.write("1. AUTHENTICATION SUMMARY\n")
        report.write("-----------------------------------------------------\n")
        report.write(f"Total Authentication Events : {analysis_results['TotalEvents']}\n")
        report.write(f"Successful Logins           : {analysis_results['SuccessfulLogins']}\n")
        report.write(f"Failed Logins               : {analysis_results['FailedLogins']}\n")
        report.write(f"Administrator Logins        : {analysis_results['AdministratorLogins']}\n")
        report.write(f"Explicit Credential Usage   : {analysis_results['ExplicitCredentialUsage']}\n\n")

        # ==================================================
        # 2. Event ID Statistics
        # ==================================================
        report.write("2. EVENT ID STATISTICS\n")
        report.write("-----------------------------------------------------\n")

        event_count = {}

        for event in analysis_results["AuthenticationEvents"]:
            event_id = event["EventID"]
            event_count[event_id] = event_count.get(event_id, 0) + 1

        for event_id, count in sorted(event_count.items()):
            report.write(f"Event ID {event_id} : {count} Event(s)\n")

        report.write("\n")

        # ==================================================
        # 3. Security Alerts
        # ==================================================
        report.write("3. SECURITY ALERTS\n")
        report.write("-----------------------------------------------------\n")

        if len(alerts) == 0:
            report.write("No Medium or High Severity Alerts Detected.\n\n")
        else:
            for alert in alerts:
                report.write(f"Timestamp : {alert['Timestamp']}\n")
                report.write(f"Username  : {alert['Username']}\n")
                report.write(f"Event ID  : {alert['EventID']}\n")
                report.write(f"Source IP : {alert['SourceIP']}\n")
                report.write(f"Severity  : {alert['Severity']}\n")
                report.write(f"Reason    : {alert['Reason']}\n")
                report.write("-----------------------------------------------------\n")

        # ==================================================
        # 4. Events Requiring Monitoring
        # ==================================================
        report.write("\n4. EVENTS REQUIRING MONITORING\n")
        report.write("-----------------------------------------------------\n")

        if len(analysis_results["SuspiciousEvents"]) == 0:
            report.write("No suspicious events require monitoring.\n\n")
        else:
            for event in analysis_results["SuspiciousEvents"]:
                report.write(
                    f"User      : {event['Username']}\n"
                    f"Event ID  : {event['EventID']}\n"
                    f"Source IP : {event['SourceIP']}\n"
                    f"Status    : Monitor Activity\n"
                    "-----------------------------------------------------\n"
                )

        # ==================================================
        # 5. Recommended Actions
        # ==================================================
        report.write("\n5. RECOMMENDED ACTIONS\n")
        report.write("-----------------------------------------------------\n")

        report.write("HIGH Severity\n")
        report.write("- Investigate the affected user account immediately.\n")
        report.write("- Check the source IP address.\n")
        report.write("- Reset the account password if compromise is suspected.\n")
        report.write("- Escalate the incident to the SOC Tier-2 team.\n\n")

        report.write("MEDIUM Severity\n")
        report.write("- Verify administrator or privileged account activity.\n")
        report.write("- Confirm that the login was authorized.\n")
        report.write("- Continue monitoring the account.\n\n")

        report.write("LOW Severity\n")
        report.write("- Record the event for future analysis.\n")
        report.write("- Continue routine monitoring.\n")
        report.write("- No immediate action is required.\n\n")

        report.write("INFORMATIONAL\n")
        report.write("- Authentication activity appears normal.\n")
        report.write("- No action is required.\n\n")

        # ==================================================
        # 6. Final Security Recommendation
        # ==================================================
        report.write("6. FINAL SECURITY RECOMMENDATION\n")
        report.write("-----------------------------------------------------\n")

        if len(alerts) == 0:
            report.write("Overall authentication activity appears normal.\n")
            report.write("Continue routine monitoring of authentication logs.\n")
        else:
            report.write("Medium and/or High severity authentication events were detected.\n")
            report.write("Investigate all generated alerts immediately.\n")
            report.write("Verify privileged account activity.\n")
            report.write("Review suspicious source IP addresses.\n")
            report.write("Continue monitoring authentication logs for unusual behaviour.\n")

    print("Authentication report generated successfully.")
from analyzer import analyze_logs
from alert_engine import generate_alerts
from report_generator import generate_report
from charts import create_charts
from dashboard import launch_dashboard


def main():

    print("========================================")
    print(" Windows Authentication Log Analyzer")
    print("========================================")

    analysis_results = analyze_logs("auth_events.csv")

    alerts = generate_alerts(analysis_results)

    generate_report(analysis_results, alerts)

    create_charts(analysis_results, alerts)

    launch_dashboard(analysis_results, alerts)

    print("\nAnalysis Completed Successfully.")
    print("Authentication report generated.")
    print("Dashboard launched successfully.")


if __name__ == "__main__":
    main()
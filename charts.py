# ==========================================
# charts.py
# ==========================================

import matplotlib.pyplot as plt


def generate_pie_chart(analysis_results):

    labels = [
        "Successful Logins (4624)",
        "Failed Logins (4625)",
        "Explicit Credentials (4648)",
        "Administrator Logins (4672)"
    ]

    sizes = [
        analysis_results["SuccessfulLogins"],
        analysis_results["FailedLogins"],
        analysis_results["ExplicitCredentialUsage"],
        analysis_results["AdministratorLogins"]
    ]

    plt.figure(figsize=(7, 7))

    plt.pie(
        sizes,
        labels=labels,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Windows Authentication Event Distribution")
    plt.axis("equal")

    plt.savefig("authentication_pie_chart.png")
    plt.close()

    print("Authentication pie chart generated successfully.")


def create_charts(analysis_results, alerts):
    generate_pie_chart(analysis_results)
# ==========================================
# dashboard.py (Part 1A)
# ==========================================

import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk


# --------------------------------------------------
# Function to display event details
# (Code will be added in Part 2)
# --------------------------------------------------

def show_event_details(event_id, analysis_results):
    pass


# --------------------------------------------------
# Launch Dashboard
# --------------------------------------------------

def launch_dashboard(analysis_results, alerts):

    root = tk.Tk()
    root.title("Windows Authentication Log Analyzer")
    root.geometry("1100x750")
    root.configure(bg="#F5F5F5")

    # ===============================
    # Title
    # ===============================

    title = tk.Label(
        root,
        text="Windows Authentication Log Analyzer",
        font=("Arial", 20, "bold"),
        bg="#F5F5F5",
        fg="#003366"
    )

    title.pack(pady=10)

    # ===============================
    # Authentication Summary Frame
    # ===============================

    summary_frame = tk.LabelFrame(
        root,
        text="Authentication Summary",
        font=("Arial", 12, "bold"),
        padx=15,
        pady=10,
        bg="white"
    )

    summary_frame.pack(fill="x", padx=20, pady=10)

    tk.Label(
        summary_frame,
        text=f"Total Events : {analysis_results['TotalEvents']}",
        font=("Arial", 11),
        bg="white"
    ).grid(row=0, column=0, padx=20, pady=5, sticky="w")

    tk.Label(
        summary_frame,
        text=f"Successful Logins : {analysis_results['SuccessfulLogins']}",
        font=("Arial", 11),
        bg="white"
    ).grid(row=0, column=1, padx=20, pady=5, sticky="w")

    tk.Label(
        summary_frame,
        text=f"Failed Logins : {analysis_results['FailedLogins']}",
        font=("Arial", 11),
        bg="white"
    ).grid(row=1, column=0, padx=20, pady=5, sticky="w")

    tk.Label(
        summary_frame,
        text=f"Administrator Logins : {analysis_results['AdministratorLogins']}",
        font=("Arial", 11),
        bg="white"
    ).grid(row=1, column=1, padx=20, pady=5, sticky="w")

    tk.Label(
        summary_frame,
        text=f"Explicit Credential Usage : {analysis_results['ExplicitCredentialUsage']}",
        font=("Arial", 11),
        bg="white"
    ).grid(row=2, column=0, padx=20, pady=5, sticky="w")

    # ===============================
    # Security Status
    # ===============================

    high_alerts = sum(1 for alert in alerts if alert["Severity"] == "High")
    medium_alerts = sum(1 for alert in alerts if alert["Severity"] == "Medium")

    security_frame = tk.LabelFrame(
        root,
        text="Security Status",
        font=("Arial", 12, "bold"),
        padx=15,
        pady=10,
        bg="white"
    )

    security_frame.pack(fill="x", padx=20, pady=10)

    tk.Label(
        security_frame,
        text=f"Total Alerts : {len(alerts)}",
        font=("Arial", 11),
        bg="white"
    ).grid(row=0, column=0, padx=20, pady=5)

    tk.Label(
        security_frame,
        text=f"High Severity : {high_alerts}",
        font=("Arial", 11),
        fg="red",
        bg="white"
    ).grid(row=0, column=1, padx=20)

    tk.Label(
        security_frame,
        text=f"Medium Severity : {medium_alerts}",
        font=("Arial", 11),
        fg="orange",
        bg="white"
    ).grid(row=0, column=2, padx=20)

# ===============================
    # Dashboard Body
    # ===============================

    body_frame = tk.Frame(root, bg="#F5F5F5")
    body_frame.pack(fill="both", expand=True, padx=20, pady=10)

    # -------------------------------
    # Left Side - Pie Chart
    # -------------------------------

    chart_frame = tk.LabelFrame(
        body_frame,
        text="Authentication Event Distribution",
        font=("Arial", 12, "bold"),
        bg="white",
        padx=10,
        pady=10
    )

    chart_frame.pack(side="left", fill="both", expand=True, padx=10)

    try:

        image = Image.open("authentication_pie_chart.png")
        image = image.resize((420, 420))

        chart = ImageTk.PhotoImage(image)

        chart_label = tk.Label(
            chart_frame,
            image=chart,
            bg="white"
        )

        chart_label.image = chart
        chart_label.pack(pady=10)

    except Exception:

        tk.Label(
            chart_frame,
            text="Pie Chart Not Found",
            font=("Arial", 12),
            fg="red",
            bg="white"
        ).pack(pady=150)

    # -------------------------------
    # Right Side - Event Explorer
    # -------------------------------

    event_frame = tk.LabelFrame(
        body_frame,
        text="Authentication Event Explorer",
        font=("Arial", 12, "bold"),
        bg="white",
        padx=15,
        pady=15
    )

    event_frame.pack(side="right", fill="both", expand=True, padx=10)

    tk.Label(
        event_frame,
        text="Click an Event ID to View Details",
        font=("Arial", 11, "bold"),
        bg="white"
    ).pack(pady=10)

    ttk.Button(
        event_frame,
        text="4624 - Successful Logins",
        width=30,
        command=lambda: show_event_details(4624, analysis_results)
    ).pack(pady=8)

    ttk.Button(
        event_frame,
        text="4625 - Failed Logins",
        width=30,
        command=lambda: show_event_details(4625, analysis_results)
    ).pack(pady=8)

    ttk.Button(
        event_frame,
        text="4648 - Explicit Credentials",
        width=30,
        command=lambda: show_event_details(4648, analysis_results)
    ).pack(pady=8)

    ttk.Button(
        event_frame,
        text="4672 - Administrator Logins",
        width=30,
        command=lambda: show_event_details(4672, analysis_results)
    ).pack(pady=8)

    # -------------------------------
    # Alert Summary
    # -------------------------------

    tk.Label(
        event_frame,
        text="\nAlert Summary",
        font=("Arial", 12, "bold"),
        bg="white"
    ).pack()

    alert_box = tk.Text(
        event_frame,
        height=10,
        width=45,
        font=("Consolas", 10)
    )

    alert_box.pack(pady=10)

    if alerts:

        for alert in alerts:

            alert_box.insert(
                tk.END,
                f"{alert['Severity']} | "
                f"{alert['Username']} | "
                f"Event {alert['EventID']}\n"
            )

    else:

        alert_box.insert(
            tk.END,
            "No security alerts detected."
        )

    alert_box.config(state="disabled")

    # -------------------------------
    # Footer
    # -------------------------------

    footer = tk.Label(
        root,
        text="Windows Authentication Log Analyzer | SOC Dashboard",
        font=("Arial", 10),
        bg="#F5F5F5",
        fg="gray"
    )

    footer.pack(pady=10)

    root.mainloop()

# --------------------------------------------------
# Show Event Details Window
# --------------------------------------------------

def show_event_details(event_id, analysis_results):

    window = tk.Toplevel()
    window.geometry("1000x600")
    window.title(f"Event ID {event_id} Details")

    events = [
        event for event in analysis_results["AuthenticationEvents"]
        if event["EventID"] == event_id
    ]

    # -----------------------------
    # Summary
    # -----------------------------

    summary = tk.LabelFrame(
        window,
        text="Event Summary",
        font=("Arial", 11, "bold"),
        padx=10,
        pady=10
    )

    summary.pack(fill="x", padx=10, pady=10)

    tk.Label(
        summary,
        text=f"Event ID : {event_id}",
        font=("Arial", 11)
    ).grid(row=0, column=0, padx=20)

    tk.Label(
        summary,
        text=f"Total Records : {len(events)}",
        font=("Arial", 11)
    ).grid(row=0, column=1, padx=20)

    if event_id == 4625:
        tk.Label(
            summary,
            text="Severity : High (Possible Brute Force)",
            fg="red",
            font=("Arial", 11, "bold")
        ).grid(row=1, column=0, padx=20, pady=5)

    elif event_id == 4672:
        tk.Label(
            summary,
            text="Severity : Medium (Administrator Login)",
            fg="orange",
            font=("Arial", 11, "bold")
        ).grid(row=1, column=0, padx=20, pady=5)

    elif event_id == 4648:
        tk.Label(
            summary,
            text="Severity : Medium (Explicit Credentials)",
            fg="orange",
            font=("Arial", 11, "bold")
        ).grid(row=1, column=0, padx=20, pady=5)

    else:
        tk.Label(
            summary,
            text="Severity : Informational",
            fg="green",
            font=("Arial", 11, "bold")
        ).grid(row=1, column=0, padx=20, pady=5)

    # -----------------------------
    # Table
    # -----------------------------

    columns = (
        "Timestamp",
        "Username",
        "LogonType",
        "SourceIP",
        "ComputerName",
        "Status"
    )

    table = ttk.Treeview(
        window,
        columns=columns,
        show="headings",
        height=20
    )

    for column in columns:
        table.heading(column, text=column)
        table.column(column, width=150)

    for event in events:
        table.insert(
            "",
            tk.END,
            values=(
                event["Timestamp"],
                event["Username"],
                event["LogonType"],
                event["SourceIP"],
                event["ComputerName"],
                event["Status"]
            )
        )

    scrollbar = ttk.Scrollbar(
        window,
        orient="vertical",
        command=table.yview
    )

    table.configure(yscrollcommand=scrollbar.set)

    table.pack(side="left", fill="both", expand=True, padx=10, pady=10)
    scrollbar.pack(side="right", fill="y")

    # -----------------------------
    # Recommendation
    # -----------------------------

    recommendation = tk.LabelFrame(
        window,
        text="Security Recommendation",
        font=("Arial", 11, "bold"),
        padx=10,
        pady=10
    )

    recommendation.pack(fill="x", padx=10, pady=10)

    if event_id == 4625:

        text = (
            "Investigate repeated failed login attempts.\n"
            "Check for brute-force attacks.\n"
            "Review source IP addresses."
        )

    elif event_id == 4672:

        text = (
            "Verify administrator login.\n"
            "Confirm authorized administrative activity."
        )

    elif event_id == 4648:

        text = (
            "Review explicit credential usage.\n"
            "Ensure credentials were used by authorized users."
        )

    else:

        text = (
            "Successful authentication events.\n"
            "No immediate action required."
        )

    tk.Label(
        recommendation,
        text=text,
        justify="left",
        font=("Arial", 10)
    ).pack(anchor="w")
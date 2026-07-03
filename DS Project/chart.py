import matplotlib.pyplot as plt
import os


def generate_chart(clauses):

    # ==============================
    # Count Present and Missing
    # ==============================
    present = 0
    missing = 0

    for status in clauses.values():

        if status == "Present":
            present += 1
        else:
            missing += 1

    # ==============================
    # Create Folder
    # ==============================
    os.makedirs("static/charts", exist_ok=True)

    # ==============================
    # Chart Data
    # ==============================
    labels = ["Present Clauses", "Missing Clauses"]
    values = [present, missing]
    colors = ["green", "red"]

    # ==============================
    # Clear Previous Figure
    # ==============================
    plt.clf()
    plt.close("all")

    # ==============================
    # Create Pie Chart
    # ==============================
    plt.figure(figsize=(6, 6))

    plt.pie(
        values,
        labels=labels,
        colors=colors,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title(
        "Contract Clause Analysis",
        fontsize=14,
        fontweight="bold"
    )

    plt.axis("equal")

    plt.tight_layout()

    # ==============================
    # Save Chart
    # ==============================
    chart_path = os.path.join(
        "static",
        "charts",
        "risk_chart.png"
    )

    plt.savefig(
        chart_path,
        dpi=200,
        bbox_inches="tight"
    )

    plt.close()

    # ==============================
    # Return Path
    # ==============================
    return chart_path
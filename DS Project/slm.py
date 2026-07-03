# ==========================================
# slm.py
# Small Language Model (SLM)
# AI Contract Summary Generator
# ==========================================

def generate_summary(filename,
                     ml_risk,
                     final_risk,
                     clauses,
                     missing):

    summary = []

    # ----------------------------
    # Introduction
    # ----------------------------
    summary.append(
        f"The uploaded contract '{filename}' has been analyzed successfully."
    )

    # ----------------------------
    # Present Clauses
    # ----------------------------
    present = []

    for clause, status in clauses.items():

        if status == "Present":
            present.append(clause)

    if len(present) > 0:

        summary.append(
            "The contract contains the following clauses:"
        )

        summary.append(", ".join(present) + ".")

    # ----------------------------
    # Missing Clauses
    # ----------------------------
    if len(missing) > 0:

        summary.append(
            "The following important clauses are missing:"
        )

        summary.append(", ".join(missing) + ".")

    else:

        summary.append(
            "No important clauses are missing."
        )

    # ----------------------------
    # ML Result
    # ----------------------------
    summary.append(
        f"The Machine Learning model predicted the contract risk as {ml_risk}."
    )

    # ----------------------------
    # Final Risk
    # ----------------------------
    summary.append(
        f"After clause verification, the overall contract risk is {final_risk}."
    )

    # ----------------------------
    # Recommendation
    # ----------------------------
    if final_risk == "High":

        summary.append(
            "This contract contains several missing legal clauses. It is strongly recommended to revise the agreement before signing."
        )

    elif final_risk == "Medium":

        summary.append(
            "The contract is acceptable but requires additional legal clauses to reduce future risks."
        )

    else:

        summary.append(
            "The contract appears legally strong. Only minor improvements may be required."
        )

    return "\n\n".join(summary)
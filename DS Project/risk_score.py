# risk_score.py

def calculate_risk_score(clauses):
    """
    Calculate the contract risk score based on
    the number of missing clauses.
    """

    # Total number of clauses
    total_clauses = len(clauses)

    # Count missing clauses
    missing_count = 0

    for status in clauses.values():

        if status == "Missing":
            missing_count += 1

    # Avoid division by zero
    if total_clauses == 0:
        return 0, "Low Risk"

    # Calculate percentage
    risk_score = round((missing_count / total_clauses) * 100)

    # Decide risk level
    if risk_score <= 30:
        risk_level = "🟢 Low Risk"

    elif risk_score <= 70:
        risk_level = "🟡 Medium Risk"

    else:
        risk_level = "🔴 High Risk"

    return risk_score, risk_level
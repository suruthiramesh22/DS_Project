# risk_verification.py

def verify_risk(clauses):

    missing = []

    for clause, status in clauses.items():

        if status == "Missing":
            missing.append(clause)

    missing_count = len(missing)

    if missing_count == 0:
        final_risk = "Low"

    elif missing_count <= 2:
        final_risk = "Medium"

    else:
        final_risk = "High"

    return final_risk, missing
# genai.py

def generate_ai_advice(final_risk, missing):

    advice = []

    if final_risk == "High Risk":

        advice.append(
            "This contract has a high legal risk because several important clauses are missing."
        )

        advice.append(
            "It is strongly recommended to review the contract with a legal professional before signing."
        )

    elif final_risk == "Medium Risk":

        advice.append(
            "The contract contains some important clauses but a few critical clauses are missing."
        )

        advice.append(
            "Consider updating the missing clauses before finalizing the agreement."
        )

    else:

        advice.append(
            "This contract appears to have a low legal risk."
        )

        advice.append(
            "Only minor improvements may be required before signing."
        )

    if len(missing) > 0:

        advice.append("")

        advice.append("Recommended Improvements:")

        for clause in missing:

            advice.append(
                f"• Include the {clause} to improve legal protection."
            )

    advice.append("")
    advice.append(
        "This analysis is AI-assisted and should not replace professional legal advice."
    )

    return advice
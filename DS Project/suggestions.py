# suggestions.py

def generate_suggestions(clauses):

    suggestions = []

    if clauses["Payment Clause"] == "Missing":
        suggestions.append(
            "Add a Payment Clause to clearly define payment amount, due dates, and payment terms."
        )

    if clauses["Confidentiality Clause"] == "Missing":
        suggestions.append(
            "Add a Confidentiality Clause to protect sensitive business information."
        )

    if clauses["Termination Clause"] == "Missing":
        suggestions.append(
            "Add a Termination Clause to explain how either party can end the agreement."
        )

    if clauses["Liability Clause"] == "Missing":
        suggestions.append(
            "Add a Liability Clause to define responsibility for damages or losses."
        )

    if clauses["Arbitration Clause"] == "Missing":
        suggestions.append(
            "Add an Arbitration Clause to resolve disputes without going to court."
        )

    if clauses["Force Majeure Clause"] == "Missing":
        suggestions.append(
            "Add a Force Majeure Clause to cover unexpected events like floods, pandemics, or earthquakes."
        )

    if clauses["Intellectual Property Clause"] == "Missing":
        suggestions.append(
            "Add an Intellectual Property Clause to protect copyrights, patents, and trademarks."
        )

    if len(suggestions) == 0:
        suggestions.append(
            "Excellent! No major clause is missing in this contract."
        )

    return suggestions
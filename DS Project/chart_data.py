# chart_data.py

def get_chart_data(clauses):

    present = 0
    missing = 0

    for status in clauses.values():

        if status == "Present":
            present += 1
        else:
            missing += 1

    return {

        "labels": [
            "Present Clauses",
            "Missing Clauses"
        ],

        "values": [
            present,
            missing
        ]

    }
# clauses.py

def detect_clauses(text):

    text = text.lower()

    clauses = {}

    clause_keywords = {

        "Payment Clause":[
            "payment","invoice","salary","fees","amount","pay"
        ],

        "Confidentiality Clause":[
            "confidential",
            "confidentiality",
            "non disclosure",
            "non-disclosure",
            "nda"
        ],

        "Termination Clause":[
            "termination",
            "terminate",
            "notice",
            "notice period"
        ],

        "Liability Clause":[
            "liability",
            "liable",
            "damages",
            "loss"
        ],

        "Arbitration Clause":[
            "arbitration",
            "arbitrator",
            "dispute resolution"
        ],

        "Force Majeure Clause":[
            "force majeure",
            "pandemic",
            "earthquake",
            "war",
            "flood"
        ],

        "Intellectual Property Clause":[
            "copyright",
            "patent",
            "trademark",
            "intellectual property"
        ]

    }

    for clause, keywords in clause_keywords.items():

        found = False

        for word in keywords:

            if word in text:
                found = True
                break

        if found:
            clauses[clause] = "Present"
        else:
            clauses[clause] = "Missing"

    return clauses
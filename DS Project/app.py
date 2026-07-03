from flask import Flask, render_template, request, send_file
from utils import extract_text
from predict import predict_risk
from clauses import detect_clauses
from risk_verification import verify_risk
from risk_score import calculate_risk_score
from chart_data import get_chart_data
from chart import generate_chart
from suggestions import generate_suggestions
from report import generate_report
from slm import generate_summary
from genai import generate_ai_advice
import os

# =====================================
# Create Flask App
# =====================================
app = Flask(__name__)

# =====================================
# Create Folders
# =====================================
UPLOAD_FOLDER = "uploads"
REPORT_FOLDER = "reports"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(REPORT_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# =====================================
# Home Page
# =====================================
@app.route("/")
def home():
    return render_template("index.html")


# =====================================
# Analyze Contract
# =====================================
@app.route("/analyze", methods=["POST"])
def analyze():

    contract_text = ""
    filename = "Manual Text"

    # ---------------------------------
    # Upload File
    # ---------------------------------
    if "contract_file" in request.files:

        file = request.files["contract_file"]

        if file.filename != "":

            filename = file.filename

            filepath = os.path.join(
                app.config["UPLOAD_FOLDER"],
                file.filename
            )

            file.save(filepath)

            contract_text = extract_text(filepath)

    # ---------------------------------
    # Manual Text
    # ---------------------------------
    if contract_text == "":
        contract_text = request.form.get(
            "contract_text",
            ""
        ).strip()

    if contract_text == "":
        return "Please upload a contract file or paste contract text."

    # ---------------------------------
    # Machine Learning Prediction
    # ---------------------------------
    ml_risk = predict_risk(contract_text)

    # ---------------------------------
    # Clause Detection
    # ---------------------------------
    clauses = detect_clauses(contract_text)

    # ---------------------------------
    # Final Risk Verification
    # ---------------------------------
    final_risk, missing = verify_risk(clauses)

    # ---------------------------------
    # Risk Score
    # ---------------------------------
    risk_score, risk_level = calculate_risk_score(clauses)

    # ---------------------------------
    # Generate Risk Chart
    # ---------------------------------
    chart_path = generate_chart(clauses)

    # ---------------------------------
    # Chart Data
    # ---------------------------------
    chart = get_chart_data(clauses)

    chart_labels = chart["labels"]
    chart_values = chart["values"]

    # ---------------------------------
    # Suggestions
    # ---------------------------------
    suggestions = generate_suggestions(clauses)

    # ---------------------------------
    # SLM Summary
    # ---------------------------------
    summary = generate_summary(
        filename,
        ml_risk,
        final_risk,
        clauses,
        missing
    )

    # ---------------------------------
    # Generative AI Advice
    # ---------------------------------
    ai_advice = generate_ai_advice(
        final_risk,
        missing
    )

    # ---------------------------------
    # Generate Report
    # ---------------------------------
    report_path = generate_report(
        filename,
        ml_risk,
        final_risk,
        risk_score,
        risk_level,
        clauses,
        missing,
        suggestions,
        summary,
        contract_text
    )

    # ---------------------------------
    # Show Result
    # ---------------------------------
    return render_template(
        "result.html",
        filename=filename,
        text=contract_text,
        ml_risk=ml_risk,
        final_risk=final_risk,
        risk_score=risk_score,
        risk_level=risk_level,
        clauses=clauses,
        missing=missing,
        suggestions=suggestions,
        summary=summary,
        ai_advice=ai_advice,
        

        # Chart
        chart_path=chart_path,
        chart_labels=chart_labels,
        chart_values=chart_values,

        report=report_path
    )


# =====================================
# Download Report
# =====================================
@app.route("/download")
def download():

    report_path = os.path.join(
        REPORT_FOLDER,
        "Contract_Report.docx"
    )

    return send_file(
        report_path,
        as_attachment=True
    )


# =====================================
# Run Flask
# =====================================
if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, render_template, request

app = Flask(__name__)


def summarize_report(report_text: str) -> list[str]:
    text = (report_text or "").strip()
    if not text:
        return ["Please paste a medical report to generate a simple summary."]

    lowered = text.lower()
    summary_points = []

    if any(keyword in lowered for keyword in ["diagnosis", "diagnosed", "condition", "disease", "illness"]):
        summary_points.append("The report describes a medical condition or diagnosis that should be reviewed carefully.")
    if any(keyword in lowered for keyword in ["medication", "tablet", "pill", "dose", "prescription", "medicine"]):
        summary_points.append("Medication instructions or prescriptions are mentioned and should be followed exactly as advised.")
    if any(keyword in lowered for keyword in ["test", "lab", "blood", "scan", "x-ray", "mri", "ct", "ultrasound"]):
        summary_points.append("Diagnostic tests or imaging results are included and may help explain the findings.")
    if any(keyword in lowered for keyword in ["follow", "visit", "review", "consult", "urgent", "recheck"]):
        summary_points.append("The report includes follow-up care or recommendations for a future appointment.")

    if not summary_points:
        summary_points.append("The report contains important medical information that should be discussed with a clinician.")

    return summary_points


@app.route("/", methods=["GET", "POST"])
def index():
    summary = []
    if request.method == "POST":
        report_text = request.form.get("report", "")
        summary = summarize_report(report_text)

    return render_template("index.html", summary=summary)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)

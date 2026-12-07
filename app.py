from flask import Flask, render_template, request
import pandas as pd
import joblib

from utils.recommendations import get_recommendations

app = Flask(__name__)

# Load trained ML model
saved_data = joblib.load("model/placement_model.pkl")

model = saved_data["model"]
features = saved_data["features"]


@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    confidence = None
    recommendations = []
    student = {}

    if request.method == "POST":

        student = {
            "CGPA": float(request.form["cgpa"]),
            "Programming_Skills": int(request.form["programming"]),
            "Aptitude": int(request.form["aptitude"]),
            "Communication": int(request.form["communication"]),
            "Technical_Skills": int(request.form["technical"]),
            "Projects": int(request.form["projects"]),
            "Internships": int(request.form["internships"])
        }

        input_data = pd.DataFrame(
            [student],
            columns=features
        )

        prediction = model.predict(input_data)[0]

        probabilities = model.predict_proba(input_data)[0]

        confidence = round(
            max(probabilities) * 100, 2
        )

        if prediction == 1:
            result = "Placement Ready"
        else:
            result = "Needs Improvement"

        recommendations = get_recommendations(student)

    return render_template(
        "index.html",
        result=result,
        confidence=confidence,
        recommendations=recommendations,
        student=student
    )


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        use_reloader=False
    )
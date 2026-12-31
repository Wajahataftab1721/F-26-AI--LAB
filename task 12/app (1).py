
from flask import Flask, render_template, request
import pandas as pd
import joblib
from pathlib import Path

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
model = joblib.load(BASE_DIR / "lab11_model.pkl")


@app.route("/", methods=["GET", "POST"])
def home():

    prediction = None
    error = None
    form_data = {}

    if request.method == "POST":

        form_data = request.form.to_dict()
        try:
            hours = int(form_data["Hours_Studied"])
            attendance = int(form_data["Attendance"])
            sleep = int(form_data["Sleep_Hours"])
            previous = int(form_data["Previous_Scores"])
            tutoring = int(form_data["Tutoring_Sessions"])
            activity = int(form_data["Physical_Activity"])
            if not 1 <= hours <= 44:
                raise ValueError("Hours Studied must be between 1 and 44.")
            if not 60 <= attendance <= 100:
                raise ValueError("Attendance must be between 60 and 100.")
            if not 4 <= sleep <= 10:
                raise ValueError("Sleep Hours must be between 4 and 10.")
            if not 50 <= previous <= 100:
                raise ValueError("Previous Scores must be between 50 and 100.")
            if not 0 <= tutoring <= 8:
                raise ValueError("Tutoring Sessions must be between 0 and 8.")
            if not 0 <= activity <= 6:
                raise ValueError("Physical Activity must be between 0 and 6.")
            input_data = {
                "Hours_Studied": hours,
                "Attendance": attendance,
                "Parental_Involvement": form_data["Parental_Involvement"],
                "Access_to_Resources": form_data["Access_to_Resources"],
                "Extracurricular_Activities": form_data["Extracurricular_Activities"],
                "Sleep_Hours": sleep,
                "Previous_Scores": previous,
                "Motivation_Level": form_data["Motivation_Level"],
                "Internet_Access": form_data["Internet_Access"],
                "Tutoring_Sessions": tutoring,
                "Family_Income": form_data["Family_Income"],
                "School_Type": form_data["School_Type"],
                "Peer_Influence": form_data["Peer_Influence"],
                "Physical_Activity": activity,
                "Learning_Disabilities": form_data["Learning_Disabilities"],
                "Gender": form_data["Gender"],

                "Teacher_Quality_High": int(form_data["Teacher_Quality"] == "High"),
                "Teacher_Quality_Low": int(form_data["Teacher_Quality"] == "Low"),
                "Teacher_Quality_Medium": int(form_data["Teacher_Quality"] == "Medium"),

                "Parental_Education_Level_College": int(
                    form_data["Parental_Education_Level"] == "College"
                ),
                "Parental_Education_Level_High School": int(
                    form_data["Parental_Education_Level"] == "High School"
                ),
                "Parental_Education_Level_Postgraduate": int(
                    form_data["Parental_Education_Level"] == "Postgraduate"
                ),

                "Distance_from_Home_Far": int(
                    form_data["Distance_from_Home"] == "Far"
                ),
                "Distance_from_Home_Moderate": int(
                    form_data["Distance_from_Home"] == "Moderate"
                ),
                "Distance_from_Home_Near": int(
                    form_data["Distance_from_Home"] == "Near"
                )
            }
            input_df = pd.DataFrame([input_data])
            input_df = input_df[model.feature_names_in_]
            result = model.predict(input_df)[0]
            prediction = round(float(result), 2)
        except (ValueError, KeyError) as e:
            error = str(e) or "Please enter valid values in all fields."
        except Exception:
            error = "Something went wrong. Please check your input values."
    return render_template(
        "index.html",
        prediction=prediction,
        error=error,
        form_data=form_data
    )

if __name__ == "__main__":
    app.run(debug=True)

from flask import Flask, render_template, request
import json

from predict import predict_priority

from utils.helper import get_priority_message
from utils.response_engine import generate_response_plan

from database import (
    save_prediction,
    get_history_stats,
    get_recent_cases,
    get_disaster_distribution,
    get_average_confidence
)


app = Flask(__name__)





# ---------------- HOME ----------------

@app.route("/")
def home():

    return render_template("index.html")







# ---------------- PREDICTION ----------------

@app.route("/predict", methods=["POST"])
def predict():


    disaster_type = request.form["disaster_type"]

    people = int(request.form["people"])

    children = int(request.form["children"])

    elderly = int(request.form["elderly"])

    injured = int(request.form["injured"])

    missing_people = int(request.form["missing_people"])

    houses_damaged = int(request.form["houses_damaged"])

    food_days = int(request.form["food_days"])

    water_days = int(request.form["water_days"])

    hospital_distance = int(request.form["hospital_distance"])

    relief_distance = int(request.form["relief_distance"])

    road_access = request.form["road_access"]

    power_failure = int(request.form["power_failure"])

    weather_severity = int(request.form["weather_severity"])






    priority, confidence, reasons = predict_priority(

        disaster_type,

        people,

        children,

        elderly,

        injured,

        missing_people,

        houses_damaged,

        food_days,

        water_days,

        hospital_distance,

        relief_distance,

        road_access,

        power_failure,

        weather_severity

    )






    message = get_priority_message(priority)





    resources, actions = generate_response_plan(

        priority,

        people,

        injured,

        food_days,

        water_days,

        weather_severity

    )





    # Save prediction

    save_prediction(

        disaster_type,

        people,

        priority,

        confidence

    )





    return render_template(

        "result.html",

        priority=priority,

        confidence=confidence,

        people=people,

        reasons=reasons,

        message=message,

        resources=resources,

        actions=actions

    )









# ---------------- DASHBOARD ----------------

@app.route("/dashboard")
def dashboard():


    stats = get_history_stats()

    recent = get_recent_cases()

    disasters = get_disaster_distribution()

    confidence = get_average_confidence()



    return render_template(

        "dashboard.html",

        stats=stats,

        recent=recent,

        disasters=disasters,

        confidence=confidence

    )









# ---------------- MODEL PAGE ----------------

@app.route("/model")
def model():


    try:

        with open(
            "models/performance.json",
            "r"
        ) as f:

            data = json.load(f)



        features = sorted(

            data["features"].items(),

            key=lambda x:x[1],

            reverse=True

        )



        features = [

            (

                name.replace("_"," ").title(),

                round(value*100,2)

            )

            for name,value in features[:8]

        ]




        return render_template(

            "model.html",

            accuracy=data["accuracy"],

            features=features

        )



    except Exception as e:

        return f"Model error: {e}"









# ---------------- ABOUT ----------------

@app.route("/about")
def about():

    return render_template("about.html")







if __name__ == "__main__":

    app.run(debug=True)
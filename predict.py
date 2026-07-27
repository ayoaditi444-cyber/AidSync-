import joblib
import pandas as pd


# Load model

model = joblib.load(
    "models/random_forest.pkl"
)


priority_encoder = joblib.load(
    "models/label_encoder.pkl"
)


input_encoders = joblib.load(
    "models/input_encoders.pkl"
)




features = [

    "disaster_type",

    "people",

    "children",

    "elderly",

    "injured",

    "missing_people",

    "houses_damaged",

    "food_days",

    "water_days",

    "hospital_distance",

    "relief_distance",

    "road_access",

    "power_failure",

    "weather_severity"

]





def predict_priority(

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

):


    input_data = {


        "disaster_type": disaster_type,

        "people": people,

        "children": children,

        "elderly": elderly,

        "injured": injured,

        "missing_people": missing_people,

        "houses_damaged": houses_damaged,

        "food_days": food_days,

        "water_days": water_days,

        "hospital_distance": hospital_distance,

        "relief_distance": relief_distance,

        "road_access": road_access,

        "power_failure": power_failure,

        "weather_severity": weather_severity

    }




    df = pd.DataFrame(
        [input_data]
    )





    # Convert text values

    for column, encoder in input_encoders.items():

        df[column] = encoder.transform(
            df[column]
        )





    prediction = model.predict(
        df
    )



    priority = priority_encoder.inverse_transform(
        prediction
    )[0]






    # Confidence

    probability = model.predict_proba(
        df
    )


    confidence = round(

        max(probability[0]) * 100,

        2

    )







    # Explainable AI

    importance = model.feature_importances_



    importance_dict = dict(

        zip(

            features,

            importance

        )

    )



    top_features = sorted(

        importance_dict.items(),

        key=lambda x:x[1],

        reverse=True

    )[:4]



    reasons = []



    for feature, value in top_features:

        reasons.append(

            feature.replace("_"," ").title()

        )





    return priority, confidence, reasons
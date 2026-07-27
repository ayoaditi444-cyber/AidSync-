import pandas as pd

from sklearn.model_selection import train_test_split

from sklearn.ensemble import RandomForestClassifier

from sklearn.preprocessing import LabelEncoder

from sklearn.metrics import accuracy_score

import joblib

import os



data = pd.read_csv(
    "dataset.csv"
)



encoders = {}



for column in [
    "disaster_type",
    "road_access"
]:

    encoder = LabelEncoder()

    data[column] = encoder.fit_transform(
        data[column]
    )

    encoders[column] = encoder





X = data.drop(
    "priority",
    axis=1
)


y = data["priority"]



priority_encoder = LabelEncoder()


y = priority_encoder.fit_transform(
    y
)




X_train, X_test, y_train, y_test = train_test_split(

    X,

    y,

    test_size=0.2,

    random_state=42,

    stratify=y

)





model = RandomForestClassifier(

    n_estimators=400,

    max_depth=15,

    random_state=42

)




model.fit(

    X_train,

    y_train

)





predictions = model.predict(

    X_test

)



accuracy = accuracy_score(

    y_test,

    predictions

)



print(
    "Accuracy:",
    round(accuracy*100,2),
    "%"
)




if not os.path.exists("models"):

    os.makedirs("models")




joblib.dump(

    model,

    "models/random_forest.pkl"

)



joblib.dump(

    priority_encoder,

    "models/label_encoder.pkl"

)



joblib.dump(

    encoders,

    "models/input_encoders.pkl"

)



print(
    "✅ AidSync model retrained successfully"
)
import json
import os


# Create models folder if not exists

os.makedirs("models", exist_ok=True)



# Save model performance

performance = {

    "accuracy": round(accuracy * 100, 2),

    "features": dict(

        zip(

            X.columns,

            model.feature_importances_

        )

    )

}



with open(
    "models/performance.json",
    "w"
) as f:

    json.dump(
        performance,
        f,
        indent=4
    )


print("✅ performance.json created successfully")
import os
import joblib
import pandas as pd

from django.conf import settings

# -----------------------------------
# File Paths
# -----------------------------------

MODEL_PATH = os.path.join(
    settings.BASE_DIR,
    "prediction",
    "crime_prediction_model.pkl"
)

ENCODER_PATH = os.path.join(
    settings.BASE_DIR,
    "prediction",
    "label_encoders.pkl"
)

# -----------------------------------
# Load Model
# -----------------------------------

model = joblib.load(MODEL_PATH)
encoders = joblib.load(ENCODER_PATH)


def predict_crime(area, severity, day, month, hour):

    if area not in encoders["area"].classes_:
        raise ValueError(
            f"Unknown area '{area}'. "
            f"Available areas: {list(encoders['area'].classes_)}"
        )

    area = encoders["area"].transform([area])[0]
    severity = encoders["severity"].transform([severity])[0]
    day = encoders["day_of_week"].transform([day])[0]
    month = encoders["month"].transform([month])[0]
    data = pd.DataFrame(
        [[
            area,
            severity,
            day,
            month,
            hour
        ]],
        columns=[
            "area",
            "severity",
            "day_of_week",
            "month",
            "hour"
        ]
    )

    prediction = model.predict(data)[0]

    confidence = model.predict_proba(data).max()

    crime = encoders["crime_type"].inverse_transform([prediction])[0]

    return crime, round(confidence * 100, 2)
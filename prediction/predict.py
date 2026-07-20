import joblib
import pandas as pd

# ----------------------------
# Load Model
# ----------------------------
model = joblib.load("crime_prediction_model.pkl")

# ----------------------------
# Load Label Encoders
# ----------------------------
encoders = joblib.load("label_encoders.pkl")

# ----------------------------
# Execute Prediction CLI
# ----------------------------
if __name__ == "__main__":
    # ----------------------------
    # Sample Input
    # ----------------------------
    area = input("Enter Area: ")
    severity = input("Enter Severity (Low/Medium/High/Critical): ")
    day = input("Enter Day: ")
    month = input("Enter Month: ")
    hour = int(input("Enter Hour (0-23): "))

    # ----------------------------
    # Encode Inputs
    # ----------------------------
    area_encoded = encoders["area"].transform([area])[0]
    severity_encoded = encoders["severity"].transform([severity])[0]
    day_encoded = encoders["day_of_week"].transform([day])[0]
    month_encoded = encoders["month"].transform([month])[0]

    # ----------------------------
    # Create DataFrame
    # ----------------------------
    input_data = pd.DataFrame(
        [[
            area_encoded,
            severity_encoded,
            day_encoded,
            month_encoded,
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

    # ----------------------------
    # Predict
    # ----------------------------
    prediction = model.predict(input_data)[0]

    # ----------------------------
    # Decode Prediction
    # ----------------------------
    crime = encoders["crime_type"].inverse_transform([prediction])[0]

    print("=" * 50)
    print("🚔 Crime Prediction")
    print("=" * 50)

    print(f"Area      : {area}")
    print(f"Severity  : {severity}")
    print(f"Day       : {day}")
    print(f"Month     : {month}")
    print(f"Hour      : {hour}")

    print("\nPredicted Crime Type :", crime)
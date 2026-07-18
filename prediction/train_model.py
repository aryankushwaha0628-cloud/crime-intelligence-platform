import pandas as pd
import joblib

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# -----------------------------
# Load Dataset
# -----------------------------
df = pd.read_excel("crime_dataset.xlsx")

print("Dataset Loaded Successfully")

# -----------------------------
# Remove Missing Values
# -----------------------------
df.dropna(inplace=True)

# -----------------------------
# Encode Categorical Columns
# -----------------------------
label_encoders = {}

categorical_columns = [
    "area",
    "severity",
    "day_of_week",
    "month",
    "crime_type"
]

for column in categorical_columns:

    encoder = LabelEncoder()

    df[column] = encoder.fit_transform(df[column])

    label_encoders[column] = encoder

# Save Encoders
joblib.dump(label_encoders, "label_encoders.pkl")

print("Label Encoders Saved.")

# -----------------------------
# Features
# -----------------------------
X = df[
    [
        "area",
        "severity",
        "day_of_week",
        "month",
        "hour"
    ]
]

# -----------------------------
# Target
# -----------------------------
y = df["crime_type"]

# -----------------------------
# Split Dataset
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# -----------------------------
# Train Model
# -----------------------------
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

model.fit(X_train, y_train)

print("\nModel Trained Successfully!")

# -----------------------------
# Prediction
# -----------------------------
y_pred = model.predict(X_test)

# -----------------------------
# Accuracy
# -----------------------------
accuracy = accuracy_score(y_test, y_pred)

print("\nAccuracy :", round(accuracy * 100, 2), "%")

print("\nClassification Report\n")
print(classification_report(y_test, y_pred))

# -----------------------------
# Save Model
# -----------------------------
joblib.dump(model, "crime_prediction_model.pkl")

print("\nModel Saved Successfully!")
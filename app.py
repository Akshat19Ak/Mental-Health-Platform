from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np
import joblib
from sklearn.linear_model import LogisticRegression
import os

# -----------------------------
# Step 1: Train or load model
# -----------------------------

MODEL_FILE = "model.pkl"

if os.path.exists(MODEL_FILE):
    model = joblib.load(MODEL_FILE)
else:
    # Example training dataset
    # Each row: [stress, sleep, motivation, anxiety, social]
    # Label: 0=Low Risk, 1=High Risk
    X_train = np.array([
        [1,1,1,1,1],  # Low Risk
        [2,2,2,2,2],  # Low Risk
        [3,3,3,3,3],  # Medium → High Risk
        [4,4,4,4,4],  # High Risk
        [5,5,5,5,5],  # High Risk
        [1,3,2,1,2],  # Low Risk
        [5,4,5,5,5],  # High Risk
    ])
    y_train = np.array([0,0,1,1,1,0,1])

    model = LogisticRegression()
    model.fit(X_train, y_train)
    joblib.dump(model, MODEL_FILE)
    print("Model trained and saved as model.pkl")

# -----------------------------
# Step 2: Flask app
# -----------------------------

app = Flask(__name__)
CORS(app)  # allow frontend to communicate

# Mapping predictions
risk_labels = {0: "Low Risk", 1: "High Risk"}

@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Mental Health API is running ✅"})

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()
        responses = data.get("responses", [])

        # Ensure numeric and fill missing
        features = [int(x) if x not in [None, ""] else 0 for x in responses]

        if len(features) == 0:
            return jsonify({"error": "No responses received"}), 400

        features = np.array(features).reshape(1, -1)

        # Predict class and probability
        prediction = model.predict(features)[0]
        proba = model.predict_proba(features)[0][prediction]

        return jsonify({
            "prediction": risk_labels.get(prediction, "Unknown"),
            "confidence": round(float(proba) * 100, 2)
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 400

# -----------------------------
# Run app
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)


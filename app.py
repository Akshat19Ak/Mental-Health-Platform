from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np
import joblib
from sklearn.linear_model import LogisticRegression
import os
from dotenv import load_dotenv
from chatbot import MentalHealthChatbot

# Load environment variables
load_dotenv()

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
# Step 2: Initialize Chatbot
# -----------------------------

try:
    # Initialize chatbot with Groq API key from environment
    chatbot = MentalHealthChatbot(groq_api_key=os.getenv('GROQ_API_KEY'))
    print("✅ Mental Health Chatbot initialized successfully")
except Exception as e:
    print(f"⚠️  Chatbot initialization failed: {e}")
    print("💡 Set GROQ_API_KEY environment variable to enable chatbot features")
    chatbot = None

# -----------------------------
# Step 3: Flask app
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

@app.route("/chatbot", methods=["POST"])
def chatbot_endpoint():
    """Mental Health Chatbot Endpoint"""
    if not chatbot:
        return jsonify({
            "error": "Chatbot service is not available. Please check server configuration.",
            "bot_response": "I'm sorry, but I'm currently unavailable. Please try the mental health assessment tool or contact your campus counseling center.",
            "sentiment_analysis": {"sentiment": "Neutral", "risk_level": "low", "polarity": 0}
        }), 503
    
    try:
        data = request.get_json()
        user_message = data.get("message", "").strip()
        user_id = data.get("user_id", "anonymous")
        
        if not user_message:
            return jsonify({"error": "Message cannot be empty"}), 400
        
        # Process message through chatbot
        response = chatbot.process_message(user_message, user_id)
        
        if "error" in response:
            return jsonify(response), 400
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({
            "error": f"Chatbot processing error: {str(e)}",
            "bot_response": "I apologize, but I'm experiencing some technical difficulties. If you're in crisis, please contact emergency services or your campus counseling center immediately.",
            "sentiment_analysis": {"sentiment": "Neutral", "risk_level": "low", "polarity": 0}
        }), 500

@app.route("/chatbot/history/<user_id>", methods=["GET"])
def get_chat_history(user_id):
    """Get chat history for a user"""
    if not chatbot:
        return jsonify({"error": "Chatbot service not available"}), 503
    
    try:
        history = chatbot.get_chat_history(user_id)
        return jsonify({
            "user_id": user_id,
            "chat_history": history,
            "total_sessions": len(history)
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/chatbot/analytics", methods=["GET"])
def chatbot_analytics():
    """Get aggregated analytics from chatbot usage"""
    if not chatbot:
        return jsonify({"error": "Chatbot service not available"}), 503
    
    try:
        import json
        import glob
        
        analytics = {
            "total_users": 0,
            "total_sessions": 0,
            "sentiment_distribution": {"Positive": 0, "Negative": 0, "Neutral": 0},
            "risk_distribution": {"low": 0, "medium": 0, "high": 0},
            "top_mental_health_flags": {}
        }
        
        # Read all chat history files
        history_files = glob.glob(f"{chatbot.chat_history_dir}/user_*.json")
        
        for file_path in history_files:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                analytics["total_users"] += 1
                analytics["total_sessions"] += len(data.get("sessions", []))
                
                # Aggregate sentiment and risk data
                for session in data.get("sessions", []):
                    sentiment_data = session.get("sentiment_analysis", {})
                    sentiment = sentiment_data.get("sentiment", "Neutral")
                    risk_level = sentiment_data.get("risk_level", "low")
                    
                    analytics["sentiment_distribution"][sentiment] += 1
                    analytics["risk_distribution"][risk_level] += 1
                    
                    # Track mental health flags
                    for flag in sentiment_data.get("mental_health_flags", []):
                        analytics["top_mental_health_flags"][flag] = analytics["top_mental_health_flags"].get(flag, 0) + 1
        
        return jsonify(analytics)
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# -----------------------------
# Run app
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)


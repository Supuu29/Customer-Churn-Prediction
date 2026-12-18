
from flask import Flask, request, jsonify, render_template
import joblib
import pandas as pd

app = Flask(__name__)

# Load trained model and preprocessor
model = joblib.load("models/logistic_regression.pkl")
preprocessor = joblib.load("models/preprocessor.pkl")

print("ML Model Loaded Successfully!")
print("Preprocessor Loaded Successfully!")


# Dashboard home page
@app.route("/")
def home():
    return render_template("index.html")


# Customer churn prediction API
@app.route("/predict", methods=["POST"])
def predict():

    try:
        data = request.get_json(force=True)

        if not isinstance(data, dict):
            return jsonify({
                "error": "Customer data must be a JSON object"
            }), 400

        required_fields = [
            "gender", "SeniorCitizen", "Partner", "Dependents",
            "tenure", "PhoneService", "MultipleLines", "InternetService",
            "OnlineSecurity", "OnlineBackup", "DeviceProtection",
            "TechSupport", "StreamingTV", "StreamingMovies",
            "Contract", "PaperlessBilling", "PaymentMethod",
            "MonthlyCharges", "TotalCharges"
        ]

        missing_fields = [
            field for field in required_fields if field not in data
        ]

        if missing_fields:
            return jsonify({
                "error": "Missing required customer fields",
                "missing_fields": missing_fields
            }), 400

        customer = pd.DataFrame([data])[required_fields]

        processed_data = preprocessor.transform(customer)

        probability = model.predict_proba(processed_data)[0][1]

        prediction = int(probability >= 0.5)

        prediction_label = (
            "Churned" if prediction == 1 else "Not Churned"
        )

        if probability < 0.30:
            risk = "Low"
            recommendation = (
                "Maintain service quality and customer satisfaction"
            )

        elif probability <= 0.60:
            risk = "Medium"
            recommendation = (
                "Provide customer support and engagement offers"
            )

        else:
            risk = "High"
            recommendation = (
                "Offer discounts and personalized retention offers"
            )

        return jsonify({
            "churn_prediction": prediction,
            "prediction_label": prediction_label,
            "churn_probability": round(float(probability) * 100, 2),
            "risk_level": risk,
            "recommendation": recommendation
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    app.run(debug=True)

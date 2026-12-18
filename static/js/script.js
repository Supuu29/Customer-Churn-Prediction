
const churnForm = document.getElementById("churnForm");

churnForm.addEventListener("submit", async function (event) {

    event.preventDefault();

    const predictBtn = document.getElementById("predictBtn");
    const resultMessage = document.getElementById("resultMessage");
    const riskElement = document.getElementById("riskLevel");
    const probabilityBar = document.getElementById("probabilityBar");

    predictBtn.disabled = true;
    predictBtn.textContent = "Predicting...";
    resultMessage.textContent = "Analyzing customer data...";

    const customerData = {
        gender: document.getElementById("gender").value,
        SeniorCitizen: Number(document.getElementById("SeniorCitizen").value),
        Partner: document.getElementById("Partner").value,
        Dependents: document.getElementById("Dependents").value,
        tenure: Number(document.getElementById("tenure").value),
        PhoneService: document.getElementById("PhoneService").value,
        MultipleLines: document.getElementById("MultipleLines").value,
        InternetService: document.getElementById("InternetService").value,
        OnlineSecurity: document.getElementById("OnlineSecurity").value,
        OnlineBackup: document.getElementById("OnlineBackup").value,
        DeviceProtection: document.getElementById("DeviceProtection").value,
        TechSupport: document.getElementById("TechSupport").value,
        StreamingTV: document.getElementById("StreamingTV").value,
        StreamingMovies: document.getElementById("StreamingMovies").value,
        Contract: document.getElementById("Contract").value,
        PaperlessBilling: document.getElementById("PaperlessBilling").value,
        PaymentMethod: document.getElementById("PaymentMethod").value,
        MonthlyCharges: Number(document.getElementById("MonthlyCharges").value),
        TotalCharges: Number(document.getElementById("TotalCharges").value)
    };

    try {

        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(customerData)
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Prediction failed");
        }

        document.getElementById("predictionLabel").textContent =
            result.prediction_label;

        document.getElementById("churnProbability").textContent =
            result.churn_probability + "%";

        document.getElementById("recommendation").textContent =
            result.recommendation;

        probabilityBar.style.width =
            result.churn_probability + "%";

        riskElement.textContent = result.risk_level;
        riskElement.className = "";

        if (result.risk_level === "Low") {
            riskElement.classList.add("low-risk");
        } else if (result.risk_level === "Medium") {
            riskElement.classList.add("medium-risk");
        } else {
            riskElement.classList.add("high-risk");
        }

        resultMessage.textContent =
            "Prediction completed successfully!";

    } catch (error) {

        resultMessage.textContent = "Error: " + error.message;

    } finally {

        predictBtn.disabled = false;
        predictBtn.textContent = "Predict Customer Churn";

    }

});

// Reset prediction results when form is cleared
churnForm.addEventListener("reset", function () {

    document.getElementById("predictionLabel").textContent = "--";
    document.getElementById("churnProbability").textContent = "--";
    document.getElementById("riskLevel").textContent = "--";
    document.getElementById("recommendation").textContent = "--";
    document.getElementById("resultMessage").textContent =
        "Enter customer details to view prediction.";

    document.getElementById("riskLevel").className = "";
    document.getElementById("probabilityBar").style.width = "0%";

});

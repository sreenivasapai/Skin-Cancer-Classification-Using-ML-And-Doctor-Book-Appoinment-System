from flask import Flask, request, jsonify
from io import BytesIO
import base64
import matplotlib
matplotlib.use('Agg')  # ✅ Prevent Tkinter GUI from initializing
import matplotlib.pyplot as plt
app = Flask(__name__)

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.get_json()
    
    prediction = data.get('prediction')
    confidence = data.get('confidence')

    if prediction not in ["Cancerous", "Normal"] or confidence is None:
        return jsonify({"error": "Invalid prediction or confidence value."}), 400

    # Default values
    risk_level = "Uncertain"
    explanation = ""
    precautions = []
    
    if 0.45 <= confidence <= 0.60:
        risk_level = "Uncertain"
        explanation = "The confidence score is borderline. Results are inconclusive."
        precautions = [
            "Consult a dermatologist to confirm the results.",
            "Avoid self-diagnosis based on this prediction.",
            "Monitor the lesion and note any changes."
        ]
    elif prediction == "Cancerous":
        risk_level = "High"
        explanation = "The model detected cancerous lesions. Immediate medical attention is advised."
        precautions = [
            "Consult a dermatologist immediately.",
            "Schedule a biopsy and clinical tests.",
            "Avoid sun exposure until diagnosis is confirmed."
        ]
    elif prediction == "Normal":
        risk_level = "Low"
        explanation = "The lesion appears to be non-cancerous. Continue monitoring skin regularly."
        precautions = [
            "Perform regular self-examinations.",
            "Visit a dermatologist for routine checkups.",
            "Avoid excessive sun exposure and use sunscreen."
        ]

    # ✅ Generate graph image (Base64)
    factors = ["UV Exposure", "Lesion Size", "Asymmetry", "Skin Type"]
    scores = [0.7, 0.5, 0.6, 0.4]

    plt.figure(figsize=(8, 4))
    bars = plt.bar(factors, scores, color='orange')
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, yval + 0.02, f"{yval:.2f}", ha='center')
    plt.ylim(0, 1)
    plt.title("AI Risk Factor Contribution")
    plt.tight_layout()

    buf = BytesIO()
    plt.savefig(buf, format='png')
    buf.seek(0)
    graph_base64 = base64.b64encode(buf.read()).decode('utf-8')
    plt.close()

    return jsonify({
        "risk_level": risk_level,
        "explanation": explanation,
        "precautions": precautions,
"graph_base64": graph_base64
    })

if __name__ == '__main__':
    app.run(port=5050)

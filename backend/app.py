from flask import Flask, jsonify, request, render_template
import pandas as pd
import os
from models import get_nutrient_recommendation, get_growth_prediction

# Pointing explicitly to the correct folders
app = Flask(__name__, template_folder='../templates', static_folder='../static')

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(BASE_DIR, 'data.csv')

try:
    data = pd.read_csv(csv_path)
except Exception:
    data = pd.DataFrame(columns=['Crop', 'GrowthStage', 'OptimalTDS'])

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/sensor', methods=['GET'])
def sensor_data():
    return jsonify({
        "temperature": 28, "humidity": 60, "pH": 6.2, 
        "TDS": 1200, "water_level": "Normal"
    })

@app.route('/api/nutrients', methods=['POST'])
def nutrients():
    payload = request.get_json()
    # Ensure keys match what script.js sends
    recommendation = get_nutrient_recommendation(
        payload.get('pH', 7), 
        payload.get('TDS', 0), 
        payload.get('crop', ''), 
        payload.get('growth_stage', '')
    )
    return jsonify(recommendation)

@app.route('/api/growth', methods=['POST'])
def growth():
    payload = request.get_json()
    # Call the AI model function
    prediction = get_growth_prediction(payload.get('environment_data', {}))
    return jsonify(prediction)

@app.route('/api/motor', methods=['POST'])
def motor_control():
    payload = request.get_json()
    return jsonify({"status": f"{payload.get('motor').capitalize()} motor turned {payload.get('action')}"})

if __name__ == "__main__":
    app.run(debug=True)
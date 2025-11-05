from flask import Flask, render_template, request, jsonify
from datetime import datetime
import config
from db import get_collection
import numpy as np
import joblib
import os

app = Flask(__name__)
app.config.from_object(config)

MODEL_PATH = config.MODEL_PATH

# Ensure model exists
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(f"Model not found at {MODEL_PATH}. Run train_model.py first.")

# Load trained model
model = joblib.load(MODEL_PATH)

# MongoDB collection
collection = get_collection('predictions')

# Model input features
FEATURES = [
    'age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg',
    'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal'
]

@app.route('/')
def home():
    return render_template('index.html', features=FEATURES)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        values = []
        for f in FEATURES:
            val = request.form.get(f)
            if val is None or val.strip() == '':
                return render_template('result.html', prediction_text=f"Error: Missing input for {f}")
            values.append(float(val))

        arr = np.array(values).reshape(1, -1)
        pred = model.predict(arr)[0]
        proba = model.predict_proba(arr)[0].max() if hasattr(model, 'predict_proba') else None
        result_text = "High Risk of Heart Disease" if pred == 1 else "Low Risk"

        record = {
            'inputs': dict(zip(FEATURES, values)),
            'prediction': int(pred),
            'probability': float(proba) if proba is not None else None,
            'timestamp': datetime.utcnow()
        }
        collection.insert_one(record)

        return render_template('result.html', prediction_text=result_text, probability=proba)
    except Exception as e:
        return render_template('result.html', prediction_text=f"Error: {str(e)}")

@app.route('/api/predict', methods=['POST'])
def api_predict():
    """JSON API endpoint."""
    data = request.get_json()
    try:
        values = [float(data.get(f, 0)) for f in FEATURES]
        arr = np.array(values).reshape(1, -1)
        pred = model.predict(arr)[0]
        proba = model.predict_proba(arr)[0].max() if hasattr(model, 'predict_proba') else None

        record = {
            'inputs': dict(zip(FEATURES, values)),
            'prediction': int(pred),
            'probability': float(proba) if proba is not None else None,
            'timestamp': datetime.utcnow()
        }
        collection.insert_one(record)

        return jsonify({'prediction': int(pred), 'probability': proba})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/dashboard')
def dashboard():
    docs = list(collection.find().sort('timestamp', -1).limit(50))
    for d in docs:
        d['_id'] = str(d['_id'])
    return render_template('dashboard.html', records=docs)

if __name__ == '__main__':
    app.run(debug=True)

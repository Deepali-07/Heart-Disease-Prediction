### 🩺 Heart Disease Prediction System

This project is a **Machine Learning-based web application** that predicts the likelihood of heart disease using patient health data.
It’s built with **Flask**, **scikit-learn**, and **MongoDB Atlas** for storing predictions.

---

#### 🧠 Features

* Predicts heart disease risk using trained ML model
* Saves prediction results in MongoDB Atlas
* Simple web UI built with HTML, CSS, and JS
* REST API endpoint for JSON-based predictions

---

#### ⚙️ Tech Stack

* **Backend:** Flask (Python)
* **Database:** MongoDB Atlas
* **Machine Learning:** scikit-learn
* **Frontend:** HTML, CSS, JavaScript

---

#### 🧩 Setup Instructions

1. **Clone the repository**

   ```bash
   git clone https://github.com/YOUR_USERNAME/heart-disease-prediction-flask.git
   cd heart-disease-prediction-flask
   ```

2. **Create virtual environment & install dependencies**

   ```bash
   python -m venv env
   env\Scripts\activate   # for Windows
   pip install -r requirements.txt
   ```

3. **Create `.env` file**

   ```
   MONGO_URI=<your MongoDB Atlas URI>
   DATABASE_NAME=heart_risk_db
   MODEL_PATH=models/heart_model.pkl
   SECRET_KEY=mysecretkey
   ```

4. **Train the model (if not already trained)**

   ```bash
   python train_model.py
   ```

5. **Run the Flask app**

   ```bash
   python app.py
   ```

6. Open your browser at
   👉 [http://127.0.0.1:5000/](http://127.0.0.1:5000/)

---

#### 📊 Outputs

* **Result Page:** Shows prediction (High Risk / Low Risk)
* **Dashboard:** Lists recent predictions saved in MongoDB

---

#### 🧑‍💻 Author

**Deepali Madala**
Machine Learning Engineer

---

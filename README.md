.

🛡️ Biometric Activity Anomaly Detection System

A Machine Learning–based web application to detect anomalous biometric activity (potential fraud) in Aadhaar-style demographic datasets using Isolation Forest and a Streamlit dashboard.

📌 Project Overview

This project analyzes biometric count data across regions (pincode level) and detects unusual or suspicious patterns that may indicate data misuse or fraudulent activity.

It is designed for:

Academic projects

Government-style data analysis

ML anomaly detection learning

Dashboard-based monitoring systems

🚀 Features

✅ Machine Learning–based anomaly detection

📊 Streamlit interactive dashboard

📁 CSV file upload support

🚨 Automatic detection of suspicious rows

📋 Full dataset view with status (Normal / Anomalous)

📥 Downloadable anomaly report

🔍 Scalable to large datasets

🧠 Machine Learning Model

Algorithm: Isolation Forest

Type: Unsupervised Anomaly Detection

Why Isolation Forest?

Works well with unlabeled data

Efficient on large datasets

Ideal for rare event detection (fraud)

🗂️ Project Structure
biometric-anomaly-detection/
│
├── app.py                  # Streamlit dashboard
├── detect.py               # Local anomaly detection script
├── train_model.py          # Model training script
│
├── model/
│   ├── fraud_model.pkl     # Trained ML model
│   └── scaler.pkl          # Feature scaler
│
├── data/
│   └── DataSetsAdhar.csv   # Sample dataset
│
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation

📊 Dataset Format

The dataset must be in CSV format with the following columns:

Column Name	Description
date	Record date
state	State name
district	District name
pincode	Area pincode
bio_age_5_17	Biometric count (age 5–17)
bio_age_17_	Biometric count (age 17+)
⚙️ Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/your-username/biometric-anomaly-detection.git
cd biometric-anomaly-detection

2️⃣ Create Virtual Environment (Recommended)
python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate      # Windows

3️⃣ Install Dependencies
pip install -r requirements.txt

🧪 Train the Model
python train_model.py


This will generate:

fraud_model.pkl

scaler.pkl

inside the model/ directory.

▶️ Run Streamlit Dashboard
streamlit run app.py


Then open:

http://localhost:8501

🖥️ Dashboard Functionality

Upload CSV dataset

View complete dataset with status

Detect anomalous biometric activity

Download anomaly-only report

View summary statistics

🚨 Output Explanation
Status	Meaning
✅ Normal	Expected biometric activity
🚨 Anomalous	Unusual / suspicious activity
📈 Example Use Cases

Aadhaar data monitoring

Regional biometric fraud detection

Government data audits

Academic ML projects

Smart governance systems

🛠️ Tech Stack

Python

Pandas

Scikit-learn

Streamlit

Joblib

📌 Future Improvements

🔹 Graphs & trend analysis

🔹 Time-series anomaly detection

🔹 Role-based dashboard access

🔹 Database integration

🔹 Real-time data ingestion

👨‍💻 Author

Aryan
B.Tech Student | ML & Data Analytics Enthusiast

📄 License

This project is open-source and available for educational and research purposes.

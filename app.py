import streamlit as st
import pandas as pd
import joblib

# -----------------------------
# 1️⃣ Load model + scaler
# -----------------------------
model = joblib.load("model/fraud_model.pkl")
scaler = joblib.load("model/scaler.pkl")

# -----------------------------
# 2️⃣ Dashboard UI
# -----------------------------
st.title("🛡️ Biometric Activity Fraud Detection Dashboard")
st.markdown("""
Upload a CSV file containing Aadhaar-like biometric data.
The system will detect anomalous activity in pincode areas and show the results.
""")

uploaded_file = st.file_uploader("Upload CSV", type="csv")

if uploaded_file:
    # -----------------------------
    # 3️⃣ Load uploaded CSV
    # -----------------------------
    df = pd.read_csv(uploaded_file)
    
    # Clean column names
    df.columns = df.columns.str.strip().str.lower()

    # -----------------------------
    # 4️⃣ Select numerical features
    # -----------------------------
    features = ["pincode", "bio_age_5_17", "bio_age_17_"]
    
    missing_cols = [f for f in features if f not in df.columns]
    if missing_cols:
        st.error(f"❌ Missing required columns: {missing_cols}")
    else:
        X = df[features]
        
        # -----------------------------
        # 5️⃣ Scale + predict anomalies
        # -----------------------------
        X_scaled = scaler.transform(X)
        df['anomaly'] = model.predict(X_scaled)
        
        # -1 = anomaly, 1 = normal
        anomalies = df[df['anomaly'] == -1]
        
        # -----------------------------
        # 6️⃣ Show results
        # -----------------------------
        st.subheader("Detected Anomalies")
        st.write(anomalies)
        
        st.subheader("Summary")
        st.write(f"Total rows: {len(df)}")
        st.write(f"Anomalies detected: {len(anomalies)}")
        
        # -----------------------------
        # 7️⃣ Download anomalies report
        # -----------------------------
        csv = anomalies.to_csv(index=False)
        st.download_button(
            label="Download Anomaly Report",
            data=csv,
            file_name="anomalies_detected.csv",
            mime="text/csv"
        )

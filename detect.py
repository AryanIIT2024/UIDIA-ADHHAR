# import joblib

# model = joblib.load("model/fraud_model.pkl")
# scaler = joblib.load("model/scaler.pkl")

# # Example: suspicious activity
# new_data = [[
#     201301,   # pincode
#     120,      # bio_age_5_17 (abnormally high)
#     90        # bio_age_17_
# ]]

# scaled = scaler.transform(new_data)
# result = model.predict(scaled)

# if result[0] == -1:
#     print("🚨 ANOMALOUS BIOMETRIC ACTIVITY DETECTED")
# else:
#     print("✅ Normal activity")
    
# import pandas as pd
# import joblib

# # Load model + scaler
# model = joblib.load("model/fraud_model.pkl")
# scaler = joblib.load("model/scaler.pkl")

# # Load full dataset
# df = pd.read_csv("data/DataSetsAdhar.csv")

# # Select numerical features
# features = ["pincode", "bio_age_5_17", "bio_age_17_"]
# X = df[features]

# # Scale
# X_scaled = scaler.transform(X)

# # Predict anomalies
# df['anomaly'] = model.predict(X_scaled)

# # -1 = anomaly, 1 = normal
# anomalies = df[df['anomaly'] == -1]

# print("🚨 Anomalous entries found:")
# print(anomalies)
import pandas as pd
import joblib

# -----------------------------
# 1️⃣ Load model + scaler
# -----------------------------
model = joblib.load("model/fraud_model.pkl")
scaler = joblib.load("model/scaler.pkl")

# -----------------------------
# 2️⃣ Single row test (optional)
# -----------------------------
new_data = [[
    201301,   # pincode
    120,      # bio_age_5_17 (abnormally high)
    90        # bio_age_17_
]]

scaled = scaler.transform(new_data)
result = model.predict(scaled)

if result[0] == -1:
    print("🚨 ANOMALOUS BIOMETRIC ACTIVITY DETECTED (single row)")
else:
    print("✅ Normal activity (single row)")

# -----------------------------
# 3️⃣ Full dataset anomaly detection
# -----------------------------
df = pd.read_csv("data/DataSetsAdhar.csv")

# Select numerical features
features = ["pincode", "bio_age_5_17", "bio_age_17_"]
X = df[features]

# Scale
X_scaled = scaler.transform(X)

# Predict anomalies
df['anomaly'] = model.predict(X_scaled)

# -1 = anomaly, 1 = normal
anomalies = df[df['anomaly'] == -1]

# -----------------------------
# 4️⃣ Save anomalies report
# -----------------------------
anomalies.to_csv("data/anomalies_detected.csv", index=False)

# -----------------------------
# 5️⃣ Print summary
# -----------------------------
print(f"🚨 {len(anomalies)} anomalies found in full dataset")
print(anomalies)


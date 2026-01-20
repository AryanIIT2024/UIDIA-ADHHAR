import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
import joblib

# -----------------------------
# 1️⃣ Load dataset
# -----------------------------
df = pd.read_csv("data/DataSetsAdhar.csv")

# Clean column names
df.columns = df.columns.str.strip().str.lower()

print("Columns:", df.columns.tolist())

# -----------------------------
# 2️⃣ Select numerical columns only
# -----------------------------
features = [
    "pincode",
    "bio_age_5_17",
    "bio_age_17_"
]

X = df[features]

# -----------------------------
# 3️⃣ Scale data
# -----------------------------
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# -----------------------------
# 4️⃣ Train Isolation Forest
# -----------------------------
model = IsolationForest(
    n_estimators=150,
    contamination=0.1,   # 10% anomalies (adjust later)
    random_state=42
)

model.fit(X_scaled)

# -----------------------------
# 5️⃣ Save model
# -----------------------------
joblib.dump(model, "model/fraud_model.pkl")
joblib.dump(scaler, "model/scaler.pkl")

print("✅ Model trained successfully on UIDAI-style data")

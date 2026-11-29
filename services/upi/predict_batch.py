"""Batch UPI fraud prediction using the trained model + scaler.

Usage (from services/upi):  python predict_batch.py [path/to/transactions.csv]
"""
import sys
from pathlib import Path

import joblib
import pandas as pd

BASE = Path(__file__).parent
model = joblib.load(BASE / "models" / "upi_fraud_model.pkl")
scaler = joblib.load(BASE / "models" / "scaler.pkl")
print("Model and scaler loaded successfully!")

# 1. Read CSV (must have the same columns as the training data)
file_path = Path(sys.argv[1]) if len(sys.argv) > 1 else BASE / "data" / "transactions.csv"
df = pd.read_csv(file_path)

# 2. Scale, 3. predict
predictions = model.predict(scaler.transform(df))

# 4. Attach labels
df["Fraud Prediction"] = ["Fraud" if p == 1 else "Legitimate" for p in predictions]
print(df.head(10))

# 5. Save
out = BASE / "predicted_transactions.csv"
df.to_csv(out, index=False)
print(f"\nPredictions saved to '{out}'")

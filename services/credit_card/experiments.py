import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

# Generate synthetic dataset
np.random.seed(42)
data_size = 250000
data = pd.DataFrame({
    "TransactionAmount": np.random.randint(1, 10000, data_size),
    "TransactionTime": np.random.randint(1, 1440, data_size),  # 24 hours in minutes
    "IsForeignTransaction": np.random.randint(0, 2, data_size),
    "IsHighRiskCountry": np.random.randint(0, 2, data_size),
    "DeviceChange": np.random.randint(0, 2, data_size),
    "VelocityFlag": np.random.randint(0, 2, data_size),
    "CardPresent": np.random.randint(0, 2, data_size),
    "BehaviorDeviation": np.random.randint(0, 2, data_size),
    "RepeatedPattern": np.random.randint(0, 2, data_size),
})

# Fraud score calculation
def calculate_fraud_score(row):
    score = 0
    score += 3 if row["TransactionAmount"] > 5000 else 0
    score += 2 if row["TransactionTime"] > 1200 else 0  # Late night transactions
    score += 2 * row["IsForeignTransaction"]
    score += 3 * row["IsHighRiskCountry"]
    score += 1 * row["DeviceChange"]
    score += 1 * row["VelocityFlag"]
    score += 1 * row["CardPresent"]
    score += 1 * row["BehaviorDeviation"]
    score += 1 * row["RepeatedPattern"]
    return 1 if score >= 7 else 0

data['IsFraud'] = data.apply(calculate_fraud_score, axis=1)

# Splitting the dataset
features = data.drop(columns=["IsFraud"])
labels = data["IsFraud"]

X_train, X_test, y_train, y_test = train_test_split(features, labels, test_size=0.2, random_state=42)

# Training RandomForest model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Model evaluation
predictions = model.predict(X_test)
print(classification_report(y_test, predictions))

# Function to predict fraud from a CSV file, save, and display in terminal
def predict_fraud_from_csv(file_path, output_file_path="output_with_predictions.csv"):
    try:
        input_data = pd.read_csv(file_path)
        expected_columns = list(features.columns)

        # Check for missing columns
        if not all(col in input_data.columns for col in expected_columns):
            missing_cols = [col for col in expected_columns if col not in input_data.columns]
            print(f"Error: CSV file is missing the following columns: {missing_cols}")
            return None

        # Ensure the columns are in the correct order
        input_data = input_data[expected_columns]

        # Predict fraud
        predictions = model.predict(input_data)

        # Add predictions to the DataFrame
        input_data['IsFraudPredicted'] = predictions

        # Save the DataFrame to a new CSV file
        input_data.to_csv(output_file_path, index=False)

        print(f"Predictions saved to {output_file_path}")

        # Display results in the terminal
        print("\nTransaction Fraud Predictions:")
        for index, row in input_data.iterrows():
            print(f"Transaction {index + 1}: {'Fraud Detected' if row['IsFraudPredicted'] == 1 else 'Transaction Safe'}")

        return input_data  # Return the modified DataFrame
    except FileNotFoundError:
        print(f"Error: File not found at {file_path}")
        return None
    except Exception as e:
        print(f"An error occurred: {e}")
        return None

# Get user input for the CSV file path
csv_file_path = input("Enter the path to your CSV file: ")

# Predict fraud from the CSV, save, and display results
result_df = predict_fraud_from_csv(csv_file_path)
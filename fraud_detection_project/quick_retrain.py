#!/usr/bin/env python
"""
Quick model retraining script - fixes the feature mismatch issue
Run this to retrain the model with the correct features
"""

import sys
import os
import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.preprocessing import RobustScaler
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, VotingClassifier
from xgboost import XGBClassifier
from imblearn.over_sampling import SMOTE
import joblib

print("[INFO] Starting quick model retraining...")

BASE_DIR = Path(__file__).resolve().parent
DATASETS_DIR = BASE_DIR / 'datasets'
ML_MODEL_DIR = BASE_DIR / 'ml_model'
ML_MODEL_DIR.mkdir(exist_ok=True)

# Find the dataset
dataset_path = None
for dataset_file in ['dataset.csv', 'credit_card_fraud_encoded.csv']:
    path = DATASETS_DIR / dataset_file
    if path.exists():
        dataset_path = path
        print(f"[OK] Found dataset: {dataset_file}")
        break

if not dataset_path:
    print("[ERROR] No suitable dataset found in datasets/ folder")
    sys.exit(1)

# Load dataset
print("[INFO] Loading dataset...")
df = pd.read_csv(dataset_path)
print(f"[OK] Dataset shape: {df.shape}")
print(f"[OK] Columns: {list(df.columns)}")

# Get target column
if 'is_fraud' in df.columns:
    y = df['is_fraud']
elif 'Class' in df.columns:
    y = df['Class']
else:
    print("[ERROR] No target column (is_fraud or Class) found!")
    sys.exit(1)

# Remove rows where target is NaN
valid_mask = y.notna()
df = df[valid_mask]
y = y[valid_mask]

print(f"[OK] After removing NaN targets: {len(df)} rows")

# Get numeric features (excluding non-numeric and identifiers)
X = df.select_dtypes(include=[np.number]).copy()

# Remove common non-feature columns
exclude_cols = ['Unnamed: 0', 'trans_num', 'cc_num', 'unix_time', 'dob', 'trans_date_trans_time']
if 'is_fraud' in X.columns:
    X = X.drop('is_fraud', axis=1)
if 'Class' in X.columns:
    X = X.drop('Class', axis=1)

X = X[[col for col in X.columns if col not in exclude_cols]]

print(f"[OK] Features selected: {X.shape[1]} features")
print(f"[OK] Features: {list(X.columns)}")

# Check for NaN
X = X.fillna(0)
print(f"[OK] Filled NaN values")

# Split data
print("[INFO] Splitting data...")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Scale data
print("[INFO] Scaling features...")
scaler = RobustScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Apply SMOTE if needed
print("[INFO] Balancing data with SMOTE...")
try:
    smote = SMOTE(random_state=42, k_neighbors=5)
    X_train_scaled, y_train = smote.fit_resample(X_train_scaled, y_train)
    print(f"[OK] After SMOTE - Training set shape: {X_train_scaled.shape}")
except Exception as e:
    print(f"[WARNING] SMOTE failed: {e}. Continuing without balancing...")

# Train models
print("[INFO] Training Random Forest...")
rf = RandomForestClassifier(
    n_estimators=50,
    max_depth=10,
    min_samples_split=5,
    min_samples_leaf=2,
    random_state=42,
    n_jobs=-1,
    class_weight='balanced'
)
rf.fit(X_train_scaled, y_train)
rf_score = rf.score(X_test_scaled, y_test)
print(f"[OK] Random Forest accuracy: {rf_score:.4f}")

print("[INFO] Training XGBoost...")
xgb = XGBClassifier(
    n_estimators=50,
    max_depth=5,
    learning_rate=0.1,
    random_state=42,
    eval_metric='logloss',
    n_jobs=-1,
    verbose=0
)
xgb.fit(X_train_scaled, y_train)
xgb_score = xgb.score(X_test_scaled, y_test)
print(f"[OK] XGBoost accuracy: {xgb_score:.4f}")

# Create voting ensemble
print("[INFO] Creating Voting Ensemble...")
voting = VotingClassifier(
    estimators=[('rf', rf), ('xgb', xgb)],
    voting='soft'
)
voting.fit(X_train_scaled, y_train)
voting_score = voting.score(X_test_scaled, y_test)
print(f"[OK] Voting Ensemble accuracy: {voting_score:.4f}")

# Use the best model
best_model = voting
best_score = voting_score
print(f"\n[OK] Best model score: {best_score:.4f}")

# Save model and scaler
print("[INFO] Saving model and scaler...")
joblib.dump(best_model, ML_MODEL_DIR / 'model.pkl')
joblib.dump(scaler, ML_MODEL_DIR / 'scaler.pkl')
joblib.dump(list(X.columns), ML_MODEL_DIR / 'feature_names.pkl')

print(f"[OK] Model saved to {ML_MODEL_DIR / 'model.pkl'}")
print(f"[OK] Scaler saved to {ML_MODEL_DIR / 'scaler.pkl'}")
print(f"[OK] Features saved: {list(X.columns)}")

print("\n✅ Model retraining completed successfully!")
print(f"[INFO] The model expects {len(X.columns)} features: {', '.join(list(X.columns))}")

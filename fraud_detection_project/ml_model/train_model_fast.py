"""
Fast Machine Learning Model Training Script
Implements ensemble learning with Random Forest and XGBoost (optimized for speed)
"""

import os
import sys
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, VotingClassifier
from xgboost import XGBClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report, roc_auc_score
)
from imblearn.over_sampling import SMOTE
import joblib

warnings.filterwarnings('ignore')
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

class FastFraudDetectionEnsemble:
    """Optimized fraud detection system using ensemble learning."""
    
    def __init__(self, output_dir='ml_model'):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.models = {}
        self.results = {}
        self.scaler = StandardScaler()
        print("[INFO] Fast Fraud Detection Ensemble initialized")
    
    def load_data(self, filepath):
        """Load dataset"""
        try:
            if not os.path.exists(filepath):
                print(f"[ERROR] File not found: {filepath}")
                return None
            
            df = pd.read_csv(filepath)
            print(f"[INFO] Dataset loaded: {df.shape}")
            return df
        except Exception as e:
            print(f"[ERROR] Failed to load data: {str(e)}")
            return None
    
    def preprocess_data(self, df):
        """Preprocess with minimal overhead"""
        print("\n[INFO] Preprocessing data...")
        
        # Drop rows with missing is_fraud
        df = df.dropna(subset=['is_fraud'])
        if len(df) == 0:
            print("[ERROR] No valid data!")
            return False
        
        # Extract features and target
        y = df['is_fraud']
        X = df.select_dtypes(include=[np.number]).drop('is_fraud', axis=1)
        X = X[[col for col in X.columns if 'Unnamed' not in col and col not in 
               ['trans_num', 'unix_time', 'cc_num', 'dob', 'trans_date_trans_time']]]
        
        print(f"[INFO] Features: {X.shape}, Target: {y.shape}")
        print(f"[INFO] Class distribution: Legitimate={sum(y==0)}, Fraudulent={sum(y==1)}")
        
        # Scale features
        X_scaled = self.scaler.fit_transform(X)
        X_scaled = pd.DataFrame(X_scaled, columns=X.columns)
        
        # Train-test split
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            X_scaled, y, test_size=0.2, random_state=42, stratify=y
        )
        
        # Apply SMOTE
        print("[INFO] Applying SMOTE...")
        smote = SMOTE(random_state=42, k_neighbors=5)
        try:
            self.X_train, self.y_train = smote.fit_resample(self.X_train, self.y_train)
            print(f"[INFO] After SMOTE - Training: {self.X_train.shape}")
        except Exception as e:
            print(f"[WARNING] SMOTE failed: {e}")
        
        return True
    
    def train_models(self):
        """Train fast ensemble models"""
        print("\n[INFO] Training ensemble models...")
        
        # Random Forest - optimized
        print("[DEBUG] Training Random Forest (100 trees)...")
        rf = RandomForestClassifier(
            n_estimators=100, max_depth=15, n_jobs=-1, random_state=42
        )
        rf.fit(self.X_train, self.y_train)
        self.models['Random Forest'] = rf
        print("[OK] Random Forest trained")
        
        # XGBoost - optimized
        print("[DEBUG] Training XGBoost...")
        xgb = XGBClassifier(
            n_estimators=100, max_depth=6, learning_rate=0.1,
            scale_pos_weight=len(self.y_train[self.y_train==0]) / len(self.y_train[self.y_train==1]),
            random_state=42, n_jobs=-1, verbosity=0
        )
        xgb.fit(self.X_train, self.y_train)
        self.models['XGBoost'] = xgb
        print("[OK] XGBoost trained")
        
        # Voting Ensemble
        print("[DEBUG] Creating Voting Ensemble...")
        voting = VotingClassifier(
            estimators=[('rf', rf), ('xgb', xgb)],
            voting='soft'
        )
        voting.fit(self.X_train, self.y_train)
        self.models['Voting Ensemble'] = voting
        print("[OK] Voting Ensemble trained")
    
    def evaluate_models(self):
        """Evaluate all models"""
        print("\n[INFO] Evaluating models...")
        
        for name, model in self.models.items():
            y_pred = model.predict(self.X_test)
            y_proba = model.predict_proba(self.X_test)[:, 1] if hasattr(model, 'predict_proba') else y_pred
            
            self.results[name] = {
                'accuracy': accuracy_score(self.y_test, y_pred),
                'precision': precision_score(self.y_test, y_pred, zero_division=0),
                'recall': recall_score(self.y_test, y_pred, zero_division=0),
                'f1': f1_score(self.y_test, y_pred, zero_division=0),
                'roc_auc': roc_auc_score(self.y_test, y_proba) if len(np.unique(self.y_test)) > 1 else 0,
                'confusion_matrix': confusion_matrix(self.y_test, y_pred)
            }
            
            print(f"\n[{name}]")
            print(f"  Accuracy:  {self.results[name]['accuracy']:.4f}")
            print(f"  Precision: {self.results[name]['precision']:.4f}")
            print(f"  Recall:    {self.results[name]['recall']:.4f}")
            print(f"  F1-Score:  {self.results[name]['f1']:.4f}")
    
    def generate_graphs(self):
        """Generate visualization graphs"""
        print("\n[INFO] Generating graphs...")
        
        img_dir = Path('detector/static/images')
        img_dir.mkdir(parents=True, exist_ok=True)
        
        # 1. Accuracy Comparison
        fig, ax = plt.subplots(figsize=(10, 6))
        names = list(self.results.keys())
        accuracies = [self.results[name]['accuracy'] for name in names]
        colors = ['#228B22', '#FF6B6B', '#4ECDC4']
        bars = ax.bar(names, accuracies, color=colors, edgecolor='black', linewidth=2)
        ax.set_ylabel('Accuracy', fontsize=12, fontweight='bold')
        ax.set_title('Model Accuracy Comparison', fontsize=14, fontweight='bold')
        ax.set_ylim(0, 1)
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.3f}', ha='center', va='bottom', fontweight='bold')
        plt.tight_layout()
        plt.savefig(img_dir / 'accuracy.png', dpi=100, bbox_inches='tight')
        plt.close()
        print("[OK] Accuracy graph saved")
        
        # 2. Metrics Comparison
        fig, ax = plt.subplots(figsize=(10, 6))
        metrics = ['Precision', 'Recall', 'F1-Score']
        x = np.arange(len(metrics))
        width = 0.25
        
        for i, name in enumerate(names):
            values = [
                self.results[name]['precision'],
                self.results[name]['recall'],
                self.results[name]['f1']
            ]
            ax.bar(x + i*width, values, width, label=name, edgecolor='black')
        
        ax.set_ylabel('Score', fontsize=12, fontweight='bold')
        ax.set_title('Metrics Comparison', fontsize=14, fontweight='bold')
        ax.set_xticks(x + width)
        ax.set_xticklabels(metrics)
        ax.legend()
        ax.set_ylim(0, 1)
        plt.tight_layout()
        plt.savefig(img_dir / 'metrics.png', dpi=100, bbox_inches='tight')
        plt.close()
        print("[OK] Metrics graph saved")
        
        # 3. Confusion Matrix for Best Model
        best_model_name = max(self.results, key=lambda x: self.results[x]['f1'])
        cm = self.results[best_model_name]['confusion_matrix']
        
        fig, ax = plt.subplots(figsize=(8, 6))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Greens', 
                   xticklabels=['Legitimate', 'Fraudulent'],
                   yticklabels=['Legitimate', 'Fraudulent'],
                   cbar=True, ax=ax)
        ax.set_ylabel('True Label', fontweight='bold')
        ax.set_xlabel('Predicted Label', fontweight='bold')
        ax.set_title(f'Confusion Matrix - {best_model_name}',  fontweight='bold')
        plt.tight_layout()
        plt.savefig(img_dir / 'confusion_matrix.png', dpi=100, bbox_inches='tight')
        plt.close()
        print("[OK] Confusion matrix saved")
    
    def save_models(self):
        """Save the best model"""
        print("\n[INFO] Saving models...")
        
        best_model_name = max(self.results, key=lambda x: self.results[x]['f1'])
        best_model = self.models[best_model_name]
        
        joblib.dump(best_model, self.output_dir / 'model.pkl')
        joblib.dump(self.scaler, self.output_dir / 'scaler.pkl')
        print(f"[OK] Best model saved: {best_model_name}")
    
    def print_summary(self):
        """Print training summary"""
        print("\n" + "="*70)
        print("TRAINING SUMMARY".center(70))
        print("="*70)
        
        for name, metrics in self.results.items():
            print(f"\n{name}:")
            print(f"  Accuracy:  {metrics['accuracy']:.4f}")
            print(f"  Precision: {metrics['precision']:.4f}")
            print(f"  Recall:    {metrics['recall']:.4f}")
            print(f"  F1-Score:  {metrics['f1']:.4f}")
            print(f"  ROC-AUC:   {metrics['roc_auc']:.4f}")


def main():
    print("="*70)
    print("FAST FRAUDULENT CREDIT CARD DETECTION - ENSEMBLE LEARNING".center(70))
    print("="*70 + "\n")
    
    ensemble = FastFraudDetectionEnsemble(output_dir='ml_model')
    
    # Load data
    dataset_dir = 'datasets'
    dataset_paths = [
        os.path.join(dataset_dir, 'dataset.csv'),
        os.path.join(dataset_dir, 'creditcard.csv'),
    ]
    
    data = None
    for path in dataset_paths:
        if os.path.exists(path):
            print(f"\n[FOUND] Using dataset: {path}")
            data = ensemble.load_data(path)
            if data is not None:
                break
    
    if data is None:
        print("\n[ERROR] No datasets found!")
        return 1
    
   # Preprocess
    if not ensemble.preprocess_data(data):
        print("[ERROR] Preprocessing failed!")
        return 1
    
    # Train
    ensemble.train_models()
    
    # Evaluate
    ensemble.evaluate_models()
    
    # Save
    ensemble.save_models()
    
    # Generate graphs
    ensemble.generate_graphs()
    
    # Summary
    ensemble.print_summary()
    
    print("\n[SUCCESS] Training complete! Models ready for predictions.")
    print("\nGenerated files:")
    print("  - ml_model/model.pkl")
    print("  - ml_model/scaler.pkl")
    print("  - detector/static/images/accuracy.png")
    print("  - detector/static/images/metrics.png")
    print("  - detector/static/images/confusion_matrix.png")
    return 0


if __name__ == '__main__':
    sys.exit(main())

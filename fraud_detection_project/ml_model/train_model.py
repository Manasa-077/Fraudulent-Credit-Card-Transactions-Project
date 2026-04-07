"""
Machine Learning Model Training Script
Implements ensemble learning approach with Random Forest, XGBoost, and SVM
"""

import os
import sys
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ML Libraries
from sklearn.preprocessing import StandardScaler, RobustScaler
from sklearn.model_selection import train_test_split, StratifiedKFold
from sklearn.ensemble import RandomForestClassifier, VotingClassifier, StackingClassifier
from sklearn.svm import SVC
from xgboost import XGBClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report, roc_auc_score, roc_curve
)
from imblearn.over_sampling import SMOTE
from imblearn.under_sampling import RandomUnderSampler
from imblearn.pipeline import Pipeline as ImbPipeline
import joblib

warnings.filterwarnings('ignore')

# Set plotting style
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")


class FraudDetectionEnsemble:
    """
    Comprehensive fraud detection system using ensemble learning.
    """
    
    def __init__(self, data_path=None, output_dir='ml_model'):
        """
        Initialize the fraud detection ensemble.
        
        Args:
            data_path: Path to the CSV dataset
            output_dir: Directory to save models and graphs
        """
        self.data_path = data_path
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        
        # Initialize model storage
        self.models = {}
        self.results = {}
        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None
        self.scaler = RobustScaler()
        
        print("[INFO] Fraud Detection Ensemble initialized")
    
    def load_data(self, filepath):
        """
        Load and explore the dataset.
        
        Args:
            filepath: Path to the CSV file
            
        Returns:
            Loaded dataframe or None if file not found
        """
        try:
            if not os.path.exists(filepath):
                print(f"[ERROR] File not found: {filepath}")
                return None
            
            df = pd.read_csv(filepath)
            print(f"[INFO] Dataset loaded successfully: {df.shape}")
            print(f"[INFO] Columns: {list(df.columns)}")
            print(f"[INFO] Missing values:\n{df.isnull().sum()}")
            
            return df
        except Exception as e:
            print(f"[ERROR] Failed to load data: {str(e)}")
            return None
    
    def preprocess_data(self, df):
        """
        Preprocess the dataset with feature engineering and balancing.
        
        Args:
            df: Raw dataframe
            
        Returns:
            Preprocessed features and target
        """
        print("\n[INFO] Starting data preprocessing...")
        
        # Handle missing values
        df = df.dropna(subset=['is_fraud'] if 'is_fraud' in df.columns else [])
        
        # Check if we have data after dropping NaN
        if len(df) == 0:
            print("[ERROR] No valid data found after dropping NaN values!")
            print("[ERROR] The target column 'is_fraud' appears to be empty.")
            return False
        
        # Identify target and features
        if 'is_fraud' in df.columns:
            y = df['is_fraud']
            # Drop non-numeric columns
            X = df.select_dtypes(include=[np.number]).drop('is_fraud', axis=1)
        elif 'Class' in df.columns:
            y = df['Class']
            X = df.select_dtypes(include=[np.number]).drop('Class', axis=1)
        else:
            # Assume last column is target
            y = df.iloc[:, -1]
            X = df.iloc[:, :-1].select_dtypes(include=[np.number])
        
        # Remove Unnamed columns and non-numeric identifiers
        X = X[[col for col in X.columns if 'Unnamed' not in col and col not in 
               ['trans_num', 'unix_time', 'cc_num', 'dob', 'trans_date_trans_time']]]
        
        # Try to use V1-V28 + Amount features if they exist
        v_features = [f'V{i}' for i in range(1, 29)] + ['Amount']
        existing_v_features = [f for f in v_features if f in X.columns]
        
        if len(existing_v_features) > 0:
            print(f"[INFO] Found {len(existing_v_features)} standard features (V1-V28, Amount)")
            X = X[existing_v_features]
            # Fill any NaN values in these features
            X = X.fillna(0)
        
        print(f"[INFO] Features shape after cleaning: {X.shape}")
        print(f"[INFO] Feature columns: {list(X.columns)}")
        print(f"[INFO] Target distribution:\n{y.value_counts()}")
        
        # Scale features
        X_scaled = self.scaler.fit_transform(X)
        X_scaled = pd.DataFrame(X_scaled, columns=X.columns)
        
        # Train-test split with stratification
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            X_scaled, y, test_size=0.2, random_state=42, stratify=y
        )
        
        print(f"[INFO] Training set size: {self.X_train.shape}")
        print(f"[INFO] Testing set size: {self.X_test.shape}")
        
        # Apply SMOTE for balancing
        print("[INFO] Applying SMOTE for class balancing...")
        smote = SMOTE(random_state=42, k_neighbors=5)
        try:
            self.X_train, self.y_train = smote.fit_resample(self.X_train, self.y_train)
            print(f"[INFO] After SMOTE - Training set: {self.X_train.shape}")
            print(f"[INFO] Class distribution after SMOTE:\n{pd.Series(self.y_train).value_counts()}")
        except Exception as e:
            print(f"[WARNING] SMOTE failed: {str(e)}. Continuing without balancing...")
        
        # Store feature names for later use
        self.feature_names = X.columns.tolist()
        joblib.dump(self.feature_names, self.output_dir / 'feature_names.pkl')
        
        return True
    
    def train_models(self):
        """
        Train individual models and ensemble models.
        """
        print("\n[INFO] Starting model training...")
        
        # 1. Random Forest Classifier
        print("\n[DEBUG] Training Random Forest...")
        rf_model = RandomForestClassifier(
            n_estimators=200,
            max_depth=20,
            min_samples_split=5,
            min_samples_leaf=2,
            random_state=42,
            n_jobs=-1,
            class_weight='balanced'
        )
        rf_model.fit(self.X_train, self.y_train)
        self.models['Random Forest'] = rf_model
        print("[OK] Random Forest trained")
        
        # 2. XGBoost Classifier
        print("[DEBUG] Training XGBoost...")
        xgb_model = XGBClassifier(
            n_estimators=200,
            max_depth=7,
            learning_rate=0.1,
            random_state=42,
            eval_metric='logloss',
            subsample=0.8,
            colsample_bytree=0.8,
            scale_pos_weight=1,
            n_jobs=-1
        )
        xgb_model.fit(self.X_train, self.y_train)
        self.models['XGBoost'] = xgb_model
        print("[OK] XGBoost trained")
        
        # 3. Support Vector Machine
        print("[DEBUG] Training SVM...")
        svm_model = SVC(
            kernel='rbf',
            C=1.0,
            gamma='auto',
            probability=True,
            random_state=42,
            class_weight='balanced'
        )
        svm_model.fit(self.X_train, self.y_train)
        self.models['SVM'] = svm_model
        print("[OK] SVM trained")
        
        # 4. Voting Ensemble (Hard Voting)
        print("[DEBUG] Training Voting Ensemble...")
        voting_ensemble = VotingClassifier(
            estimators=[
                ('rf', rf_model),
                ('xgb', xgb_model),
                ('svm', svm_model)
            ],
            voting='hard'
        )
        voting_ensemble.fit(self.X_train, self.y_train)
        self.models['Voting Ensemble (Hard)'] = voting_ensemble
        print("[OK] Voting Ensemble trained")
        
        # 5. Voting Ensemble (Soft Voting)
        print("[DEBUG] Training Soft Voting Ensemble...")
        voting_ensemble_soft = VotingClassifier(
            estimators=[
                ('rf', rf_model),
                ('xgb', xgb_model),
                ('svm', svm_model)
            ],
            voting='soft'
        )
        voting_ensemble_soft.fit(self.X_train, self.y_train)
        self.models['Voting Ensemble (Soft)'] = voting_ensemble_soft
        print("[OK] Soft Voting Ensemble trained")
        
        print("\n[SUCCESS] All models trained successfully!")
    
    def evaluate_models(self):
        """
        Evaluate all trained models on the test set.
        """
        print("\n[INFO] Evaluating models...")
        
        for model_name, model in self.models.items():
            # Make predictions
            y_pred = model.predict(self.X_test)
            
            # Calculate metrics
            accuracy = accuracy_score(self.y_test, y_pred)
            precision = precision_score(self.y_test, y_pred, zero_division=0)
            recall = recall_score(self.y_test, y_pred, zero_division=0)
            f1 = f1_score(self.y_test, y_pred, zero_division=0)
            
            # Store results
            self.results[model_name] = {
                'accuracy': accuracy,
                'precision': precision,
                'recall': recall,
                'f1_score': f1,
                'y_pred': y_pred,
                'confusion_matrix': confusion_matrix(self.y_test, y_pred)
            }
            
            print(f"\n[{model_name}]")
            print(f"  Accuracy:  {accuracy:.4f}")
            print(f"  Precision: {precision:.4f}")
            print(f"  Recall:    {recall:.4f}")
            print(f"  F1-Score:  {f1:.4f}")
    
    def find_best_model(self):
        """
        Find the best performing model based on F1-score.
        
        Returns:
            Name of the best model
        """
        best_model = max(self.results.items(), 
                        key=lambda x: x[1]['f1_score'])
        return best_model[0]
    
    def save_models(self):
        """
        Save all trained models and the best model as pickle files.
        """
        print("\n[INFO] Saving models...")
        
        for model_name, model in self.models.items():
            filepath = self.output_dir / f"{model_name.replace(' ', '_').lower()}.pkl"
            joblib.dump(model, filepath)
            print(f"[OK] Saved: {filepath}")
        
        # Also save the scaler
        scaler_path = self.output_dir / 'scaler.pkl'
        joblib.dump(self.scaler, scaler_path)
        print(f"[OK] Saved scaler: {scaler_path}")
        
        # Save the best model as model.pkl
        best_model_name = self.find_best_model()
        best_model = self.models[best_model_name]
        best_model_path = self.output_dir / 'model.pkl'
        joblib.dump(best_model, best_model_path)
        print(f"[OK] Best model saved: {best_model_path}")
        
        # Save model metadata
        metadata = {
            'best_model': best_model_name,
            'models': list(self.models.keys()),
            'results': self.results
        }
        import json
        metadata_path = self.output_dir / 'model_metadata.json'
        with open(metadata_path, 'w') as f:
            json.dump(str(metadata), f)
        print(f"[OK] Metadata saved: {metadata_path}")
    
    def generate_graphs(self):
        """
        Generate performance visualization graphs.
        """
        print("\n[INFO] Generating performance graphs...")
        
        images_dir = self.output_dir.parent / 'detector' / 'static' / 'images'
        images_dir.mkdir(parents=True, exist_ok=True)
        
        # 1. Accuracy Comparison Bar Chart
        self._plot_accuracy_comparison(images_dir)
        
        # 2. Metrics Comparison Line Graph
        self._plot_metrics_comparison(images_dir)
        
        # 3. Confusion Matrix for Best Model
        self._plot_confusion_matrix(images_dir)
        
        # 4. ROC Curve for Best Model (if possible)
        self._plot_roc_curve(images_dir)
        
        print(f"[SUCCESS] Graphs saved to {images_dir}")
    
    def _plot_accuracy_comparison(self, images_dir):
        """Plot accuracy comparison across models."""
        model_names = list(self.results.keys())
        accuracies = [self.results[m]['accuracy'] for m in model_names]
        
        plt.figure(figsize=(12, 6))
        bars = plt.bar(model_names, accuracies, color=plt.cm.viridis(np.linspace(0, 1, len(model_names))),
                       edgecolor='black', linewidth=2)
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height,
                    f'{height:.4f}', ha='center', va='bottom', fontsize=10, fontweight='bold')
        
        plt.title('Model Accuracy Comparison', fontsize=16, fontweight='bold', pad=20)
        plt.xlabel('Models', fontsize=12, fontweight='bold')
        plt.ylabel('Accuracy', fontsize=12, fontweight='bold')
        plt.ylim(0, 1.0)
        plt.xticks(rotation=45, ha='right')
        plt.grid(axis='y', alpha=0.3)
        plt.tight_layout()
        plt.savefig(images_dir / 'accuracy_comparison.png', dpi=300, bbox_inches='tight')
        print("[OK] Saved: accuracy_comparison.png")
        plt.close()
    
    def _plot_metrics_comparison(self, images_dir):
        """Plot metrics comparison (Precision, Recall, F1-Score)."""
        model_names = list(self.results.keys())
        precision_scores = [self.results[m]['precision'] for m in model_names]
        recall_scores = [self.results[m]['recall'] for m in model_names]
        f1_scores = [self.results[m]['f1_score'] for m in model_names]
        
        plt.figure(figsize=(13, 6))
        x = np.arange(len(model_names))
        width = 0.25
        
        plt.bar(x - width, precision_scores, width, label='Precision', color='#1f77b4', edgecolor='black')
        plt.bar(x, recall_scores, width, label='Recall', color='#ff7f0e', edgecolor='black')
        plt.bar(x + width, f1_scores, width, label='F1-Score', color='#2ca02c', edgecolor='black')
        
        plt.title('Model Metrics Comparison (Precision, Recall, F1-Score)', fontsize=16, fontweight='bold', pad=20)
        plt.xlabel('Models', fontsize=12, fontweight='bold')
        plt.ylabel('Score', fontsize=12, fontweight='bold')
        plt.xticks(x, model_names, rotation=45, ha='right')
        plt.legend(loc='upper right', fontsize=11)
        plt.ylim(0, 1.0)
        plt.grid(axis='y', alpha=0.3)
        plt.tight_layout()
        plt.savefig(images_dir / 'metrics_comparison.png', dpi=300, bbox_inches='tight')
        print("[OK] Saved: metrics_comparison.png")
        plt.close()
    
    def _plot_confusion_matrix(self, images_dir):
        """Plot confusion matrix for the best model."""
        best_model_name = self.find_best_model()
        cm = self.results[best_model_name]['confusion_matrix']
        
        plt.figure(figsize=(8, 6))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                   xticklabels=['Legitimate', 'Fraudulent'],
                   yticklabels=['Legitimate', 'Fraudulent'],
                   cbar_kws={'label': 'Count'})
        
        plt.title(f'Confusion Matrix - {best_model_name}', fontsize=14, fontweight='bold', pad=10)
        plt.ylabel('True Label', fontsize=12, fontweight='bold')
        plt.xlabel('Predicted Label', fontsize=12, fontweight='bold')
        plt.tight_layout()
        plt.savefig(images_dir / 'confusion_matrix.png', dpi=300, bbox_inches='tight')
        print("[OK] Saved: confusion_matrix.png")
        plt.close()
    
    def _plot_roc_curve(self, images_dir):
        """Plot ROC curve for the best model."""
        best_model_name = self.find_best_model()
        best_model = self.models[best_model_name]
        
        try:
            # Get probability predictions
            try:
                y_pred_proba = best_model.predict_proba(self.X_test)[:, 1]
            except:
                print(f"[WARNING] Cannot get probability for {best_model_name}")
                return
            
            from sklearn.metrics import roc_curve, auc
            fpr, tpr, _ = roc_curve(self.y_test, y_pred_proba)
            roc_auc = auc(fpr, tpr)
            
            plt.figure(figsize=(8, 6))
            plt.plot(fpr, tpr, color='darkorange', lw=2, label=f'ROC curve (AUC = {roc_auc:.4f})')
            plt.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--', label='Random Classifier')
            plt.xlim([0.0, 1.0])
            plt.ylim([0.0, 1.05])
            plt.xlabel('False Positive Rate', fontsize=12, fontweight='bold')
            plt.ylabel('True Positive Rate', fontsize=12, fontweight='bold')
            plt.title(f'ROC Curve - {best_model_name}', fontsize=14, fontweight='bold', pad=10)
            plt.legend(loc="lower right", fontsize=11)
            plt.grid(alpha=0.3)
            plt.tight_layout()
            plt.savefig(images_dir / 'roc_curve.png', dpi=300, bbox_inches='tight')
            print("[OK] Saved: roc_curve.png")
            plt.close()
        except Exception as e:
            print(f"[WARNING] Could not generate ROC curve: {str(e)}")
    
    def print_summary(self):
        """Print comprehensive summary of results."""
        print("\n" + "="*70)
        print("FRAUD DETECTION ENSEMBLE - SUMMARY REPORT".center(70))
        print("="*70)
        
        print("\n[PERFORMANCE RESULTS]")
        best_model = self.find_best_model()
        
        for model_name in sorted(self.results.keys()):
            metrics = self.results[model_name]
            marker = "⭐ BEST" if model_name == best_model else ""
            print(f"\n{model_name} {marker}")
            print(f"  ├─ Accuracy:  {metrics['accuracy']:.4f}")
            print(f"  ├─ Precision: {metrics['precision']:.4f}")
            print(f"  ├─ Recall:    {metrics['recall']:.4f}")
            print(f"  └─ F1-Score:  {metrics['f1_score']:.4f}")
        
        print("\n" + "="*70)
        print(f"Best Model: {best_model}")
        print("="*70)


def main():
    """
    Main execution function.
    """
    print("=" * 70)
    print("FRAUDULENT CREDIT CARD DETECTION - ENSEMBLE LEARNING".center(70))
    print("=" * 70 + "\n")
    
    # Initialize ensemble
    ensemble = FraudDetectionEnsemble(output_dir='ml_model')
    
    # Try to load datasets
    dataset_dir = 'datasets'
    dataset_paths = [
        os.path.join(dataset_dir, 'dataset.csv'),
        os.path.join(dataset_dir, 'creditcard.csv'),
        os.path.join(dataset_dir, 'credit_card_fraud_encoded.csv'),
    ]
    
    data = None
    for path in dataset_paths:
        if os.path.exists(path):
            print(f"\n[FOUND] Using dataset: {path}")
            data = ensemble.load_data(path)
            if data is not None:
                break
    
    if data is None:
        print("\n[ERROR] No valid datasets found in 'datasets' folder!")
        print("[INFO] Please place your CSV files in the 'datasets' directory.")
        print("[INFO] Supported files: credit_card_fraud_encoded.csv, dataset.csv, creditcard.csv")
        return 1
    
    # Preprocess data
    if not ensemble.preprocess_data(data):
        print("[ERROR] Preprocessing failed!")
        return 1
    
    # Train models
    ensemble.train_models()
    
    # Evaluate models
    ensemble.evaluate_models()
    
    # Save models
    ensemble.save_models()
    
    # Generate graphs
    ensemble.generate_graphs()
    
    # Print summary
    ensemble.print_summary()
    
    print("\n[SUCCESS] Training complete! Ready for predictions.")
    return 0


if __name__ == '__main__':
    sys.exit(main())

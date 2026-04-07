# Fraudulent Credit Card Transaction Detection System

## A Comparative Ensemble Learning Approach

### Project Overview

This is a comprehensive Django-based web application for detecting fraudulent credit card transactions using advanced machine learning ensemble techniques. The system combines **Random Forest**, **XGBoost**, and **Support Vector Machine (SVM)** classifiers into a powerful ensemble model that achieves high accuracy in fraud detection.

**Key Features:**
- ✅ Real-time fraud detection predictions
- 🤖 Multiple ML models (Random Forest, XGBoost, SVM) + Ensemble
- 📊 Comprehensive performance visualization
- 🎨 Modern, responsive UI with animated gradient backgrounds
- 🔒 Production-ready code with error handling
- 📈 Detailed metrics and analytics

---

## Tech Stack

### Backend
- **Django 4.2** - Web framework
- **Python 3.8+** - Programming language

### Machine Learning
- **Scikit-learn** - ML algorithms and preprocessing
- **XGBoost** - Gradient boosting implementation
- **SMOTE** (imbalanced-learn) - Class imbalance handling
- **Joblib** - Model serialization

### Frontend
- **HTML5** - Markup
- **CSS3** - Styling with animations
- **JavaScript** - Client-side logic

### Database
- **SQLite3** - Default database

### Visualization
- **Matplotlib** - Performance graph generation
- **Seaborn** - Statistical visualization

---

## Project Structure

```
fraud_detection_project/
│
├── fraud_detection/                 # Django project configuration
│   ├── __init__.py
│   ├── settings.py                  # Django settings
│   ├── urls.py                      # Main URL routing
│   └── wsgi.py                      # WSGI application
│
├── detector/                        # Django app
│   ├── migrations/
│   ├── static/
│   │   ├── css/
│   │   │   └── styles.css           # Main CSS with animations
│   │   ├── images/                  # Generated performance graphs
│   │   └── js/
│   ├── templates/
│   │   ├── base.html                # Base template
│   │   ├── home.html                # Home page
│   │   ├── predict.html             # Prediction form
│   │   ├── result.html              # Prediction result
│   │   ├── performance.html         # Performance metrics
│   │   └── error.html               # Error page
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── urls.py                      # App URL routing
│   └── views.py                     # Request handlers
│
├── ml_model/                        # ML components
│   ├── __init__.py
│   ├── train_model.py               # Model training script
│   ├── model.pkl                    # Trained best model (generated)
│   ├── scaler.pkl                   # Feature scaler (generated)
│   └── model_metadata.json          # Model metadata (generated)
│
├── datasets/                        # Dataset directory
│   ├── credit_card_fraud_encoded.csv
│   ├── dataset.csv
│   └── creditcard.csv
│
├── db.sqlite3                       # SQLite database (auto-created)
├── manage.py                        # Django management script
├── requirements.txt                 # Python dependencies
└── README.md                        # This file
```

---

## Installation & Setup

### Step 1: Clone/Extract the Project

Navigate to the project directory:
```bash
cd fraud_detection_project
```

### Step 2: Create Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

*Expected installation time: 2-5 minutes*

### Step 4: Prepare Dataset Files

Place your credit card fraud dataset files in the `datasets/` folder. Supported filenames:
- `credit_card_fraud_encoded.csv` (recommended)
- `dataset.csv`
- `creditcard.csv`

**Dataset Requirements:**
- Must contain a column: `is_fraud` or `Class` (target variable)
- Must have numeric features (V1-V28 or similar PCA features)
- Should have an `Amount` column for transaction amount

**Example Dataset Structure:**
```
V1,V2,V3,...,V28,Amount,is_fraud
-1.3598,0.44015,...,0.0,149.62,0
1.1918,0.26615,...,-0.01,...,2.69,0
```

### Step 5: Train Machine Learning Models

Run the training script to train all models and generate performance graphs:

```bash
python ml_model/train_model.py
```

**Expected Output:**
- ✓ ML models trained
- ✓ Performance metrics calculated
- ✓ Graphs saved to `detector/static/images/`
- ✓ Best model saved as `ml_model/model.pkl`

*Training time: 5-15 minutes depending on dataset size*

### Step 6: Run Django Development Server

```bash
python manage.py runserver
```

**Expected Output:**
```
Django version 4.2.11, using settings 'fraud_detection.settings'
Starting development server at http://127.0.0.1:8000/
```

### Step 7: Access the Application

Open your browser and navigate to:
```
http://localhost:8000/
```

---

## Usage Guide

### Home Page
- Project overview and feature highlights
- Navigation to prediction and performance pages
- Model status indicator

### Prediction Page (`/predict/`)
1. Enter transaction features (V1-V28 + Amount)
2. Click **"Predict Now"** button
3. System processes the features through the ensemble model
4. See instant fraud classification result

**Quick Actions:**
- **Reset All** - Clear all input fields
- **Random Values** - Fill with random realistic values

### Result Page (`/result/`)
Shows:
- ✅ **LEGITIMATE** or ❌ **FRAUDULENT** classification
- Confidence percentage
- Model used for prediction
- Detailed explanation and recommendations

### Performance Page (`/performance/`)
Displays:
- **Accuracy Comparison** - Bar chart of all models
- **Metrics Comparison** - Precision, Recall, F1-Score
- **Confusion Matrix** - Best model's classification matrix
- **Model Information** - Details about ensemble approach
- **Detailed Table** - Comprehensive metrics comparison

---

## Machine Learning Details

### Models Implemented

#### 1. **Random Forest Classifier**
- 200 decision trees
- Robust ensemble approach
- Good for feature importance

#### 2. **XGBoost Classifier**
- Gradient boosting algorithm
- Regularized learning objective
- Often achieves highest accuracy

#### 3. **Support Vector Machine (SVM)**
- RBF kernel
- Excellent for high-dimensional data
- Strong generalization

#### 4. **Voting Ensembles**
- **Soft Voting**: Averages predicted probabilities
- **Hard Voting**: Majority voting among classifiers

### Data Preprocessing

1. **Feature Scaling**: RobustScaler (handles outliers better)
2. **Class Balancing**: SMOTE (Synthetic Minority Over-sampling)
3. **Train-Test Split**: 80-20 with stratification
4. **Feature Selection**: PCA features (V1-V28) + Amount

### Performance Metrics

- **Accuracy**: Overall correctness
- **Precision**: Accuracy of fraud predictions
- **Recall**: Coverage of actual frauds (important!)
- **F1-Score**: Harmonic mean (balances precision and recall)

---

## Advanced Features

### Error Handling

The application gracefully handles:
- Missing dataset files
- Invalid user inputs
- Model loading failures
- Prediction errors

Example error messages guide users on how to fix issues.

### Responsive Design

- ✅ Desktop (1200px+)
- ✅ Tablet (768px - 1199px)
- ✅ Mobile (< 768px)

### Modern UI/UX

- **Animated Gradient Background**: Smooth green gradient shifts
- **Glassmorphism**: Transparent cards with backdrop blur
- **Smooth Animations**: Button hover effects, transitions
- **Consistent Styling**: Professional color scheme
- **Accessibility**: Clear typography and spacing

---

## Customization

### Modify Model Parameters

Edit `ml_model/train_model.py`:

```python
# Random Forest parameters
rf_model = RandomForestClassifier(
    n_estimators=200,      # Number of trees
    max_depth=20,          # Tree depth
    random_state=42
)

# XGBoost parameters
xgb_model = XGBClassifier(
    n_estimators=200,
    max_depth=7,
    learning_rate=0.1      # Adjust learning rate
)

# SVM parameters
svm_model = SVC(
    kernel='rbf',          # Or 'poly', 'linear'
    C=1.0,                 # Regularization
    probability=True
)
```

### Change UI Theme

Edit `detector/static/css/styles.css` root variables:

```css
:root {
    --color-primary: #2ecc71;           /* Change primary green */
    --gradient-light: #52c896;          /* Light gradient color */
    --gradient-dark: #1a5f3f;           /* Dark gradient color */
}
```

### Add Features to Prediction Form

Edit `detector/templates/predict.html` to add new fields.

---

## Troubleshooting

### Issue: "Model not loaded" error

**Solution:**
1. Ensure dataset is in `datasets/` folder
2. Run: `python ml_model/train_model.py`
3. Check for error messages during training
4. Verify `ml_model/model.pkl` exists

### Issue: Training script fails to find dataset

**Solution:**
1. Check file is named correctly (case-sensitive on Linux/Mac)
2. Ensure file is in `datasets/` folder
3. Verify dataset has `is_fraud` or `Class` column
4. Check dataset has numeric features

### Issue: Prediction page shows 29 instead of 29 features

**Solution:**
The form expects 28 PCA features (V1-V28) + 1 Amount field = 29 total. This is correct for standard credit card datasets.

### Issue: Graphs not showing on performance page

**Solution:**
1. Train models: `python ml_model/train_model.py`
2. Check `detector/static/images/` folder exists and has .png files
3. Clear browser cache (Ctrl+Shift+Delete)
4. Restart Django server

---

## Performance Benchmarks

Expected metrics on typical credit card dataset:
- **Accuracy**: 95-99%
- **Precision**: 90-98% (few false positives)
- **Recall**: 75-90% (catches most frauds)
- **F1-Score**: 82-94%

*Note: Actual performance depends on dataset quality and size*

---

## Deployment

### Production Deployment (Django)

1. Set `DEBUG = False` in `fraud_detection/settings.py`
2. Update `ALLOWED_HOSTS`
3. Set `SECRET_KEY` to a random string
4. Use PostgreSQL instead of SQLite
5. Deploy with Gunicorn/uWSGI

### Example Gunicorn Command:
```bash
gunicorn fraud_detection.wsgi:application --bind 0.0.0.0:8000 --workers 4
```

---

## Security Notes

⚠️ **Important for Production:**
- Change `SECRET_KEY` in settings.py
- Set `DEBUG = False`
- Use HTTPS in production
- Validate all user inputs
- Implement rate limiting
- Use environment variables for sensitive data

---

## Requirements Summary

```
Django==4.2.11
scikit-learn==1.4.2
xgboost==2.0.3
pandas==2.2.0
numpy==1.24.3
matplotlib==3.8.3
joblib==1.3.2
imbalanced-learn==0.11.0
python-decouple==3.8
```

---

## License

This project is created for educational and research purposes. 
Free to use and modify for academic submissions.

---

## Author

Created as a comprehensive full-stack implementation of ensemble learning for fraud detection.

---

## Support & Feedback

For issues or questions:
1. Check the Troubleshooting section
2. Review error messages on the error page
3. Check dataset format matches requirements
4. Ensure all dependencies are installed

---

## Quick Reference

| Action | Command |
|--------|---------|
| Install dependencies | `pip install -r requirements.txt` |
| Train models | `python ml_model/train_model.py` |
| Run server | `python manage.py runserver` |
| Access app | `http://localhost:8000` |
| Make predictions | Navigate to `/predict/` |
| View performance | Navigate to `/performance/` |

---

**Version**: 1.0.0  
**Last Updated**: March 2024  
**Status**: Production Ready ✅

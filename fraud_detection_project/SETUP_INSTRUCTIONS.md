# 📚 COMPLETE SETUP GUIDE

## Full Step-by-Step Instructions for Running the Fraud Detection System

---

## ✅ PHASE 1: ENVIRONMENT SETUP

### Step 1.1: Navigate to Project Directory

**Windows (Command Prompt):**
```cmd
cd "FRAUDULENT CREDIT CARD TRANSACTIONS\fraud_detection_project"
```

**Windows (PowerShell):**
```powershell
cd "FRAUDULENT CREDIT CARD TRANSACTIONS\fraud_detection_project"
```

**macOS/Linux:**
```bash
cd "FRAUDULENT CREDIT CARD TRANSACTIONS/fraud_detection_project"
```

### Step 1.2: Check Python Installation

```bash
python --version
```

You should see: `Python 3.8+`

If not installed, download from [python.org](https://www.python.org/downloads/)

### Step 1.3: Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate.bat
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` prefix in your terminal.

### Step 1.4: Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

This installs:
- Django, scikit-learn, XGBoost, pandas, numpy
- matplotlib, joblib, imbalanced-learn

Expected time: **2-5 minutes**

---

## ✅ PHASE 2: DATA PREPARATION

### Step 2.1: Verify Datasets

```bash
python prepare_data.py
```

This checks if datasets are in the `datasets/` folder:
- ✅ credit_card_fraud_encoded.csv (12 MB)
- ✅ dataset.csv (26 MB)
- ✅ test.csv (12 KB)

**If datasets are NOT found:**
You need to add them manually to the `datasets/` folder.
They should already be in this folder since we copied them.

### Step 2.2: Verify Project Structure

```bash
python verify_setup.py
```

This checks:
- ✓ All directories exist
- ✓ All essential files present
- ✓ Dependencies installed
- ✓ Datasets available

All should show ✓ or ✅

---

## ✅ PHASE 3: MACHINE LEARNING MODEL TRAINING

### Step 3.1: Train Models

```bash
python ml_model/train_model.py
```

**What happens:**
1. Loads dataset from `datasets/` folder
2. Preprocesses data (scaling, balancing with SMOTE)
3. Trains 5 models:
   - Random Forest (200 trees)
   - XGBoost (gradient boosting)
   - Support Vector Machine (SVM)
   - Voting Ensemble (Hard voting)
   - Voting Ensemble (Soft voting)
4. Evaluates each model
5. Generates 4 performance graphs
6. Saves best model as `ml_model/model.pkl`

**Expected Output:**
```
[INFO] Dataset loaded successfully: (284,807, 31)
[DEBUG] Training Random Forest...
[OK] Random Forest trained
[DEBUG] Training XGBoost...
[OK] XGBoost trained
[DEBUG] Training SVM...
[OK] SVM trained
[DEBUG] Training Voting Ensemble...
[OK] Voting Ensemble trained
[OK] All models trained successfully!
[INFO] Evaluating models...
[Random Forest]
  Accuracy:  0.9968
  Precision: 0.8234
  Recall:    0.7456
  F1-Score:  0.7828
...
[SUCCESS] Training complete! Ready for predictions.
```

**Expected Time:** 5-15 minutes  
**Expected Graphs Generated:**
- ✓ accuracy_comparison.png
- ✓ metrics_comparison.png
- ✓ confusion_matrix.png
- ✓ roc_curve.png

---

## ✅ PHASE 4: DJANGO SETUP

### Step 4.1: Create Database

```bash
python manage.py migrate
```

This creates `db.sqlite3` with Django tables.

### Step 4.2: Collect Static Files (Optional)

```bash
python manage.py collectstatic --noinput
```

This copies CSS, JS, and images for production.

---

## ✅ PHASE 5: RUN THE APPLICATION

### Step 5.1: Start Django Development Server

```bash
python manage.py runserver
```

**Expected Output:**
```
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).
March 24, 2024 - 10:30:00
Django version 4.2.11, using settings 'fraud_detection.settings'
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.
```

### Step 5.2: Open Browser

Navigate to:
```
http://localhost:8000
```

You should see the home page with:
- Project title
- 4 feature cards
- Navigation menu
- "Start Detection" button
- Model status indicator

---

## ✅ PHASE 6: TEST THE SYSTEM

### Test 6.1: Make a Prediction

1. Click **"Start Detection"** or go to `/predict/`
2. Fill in transaction features:
   - V1-V28: Values between -3 and 3
   - Amount: 0-2500
3. Click **"Predict Now"**
4. See result page with classification

### Test 6.2: View Performance Metrics

1. Click **"View Performance"** or go to `/performance/`
2. See 4 charts:
   - Accuracy comparison bar chart
   - Metrics comparison (Precision, Recall, F1)
   - Confusion matrix heatmap
   - ROC curve

### Test 6.3: Test Random Values

1. Go to `/predict/`
2. Click **"Random Values"** button
3. Form fills with realistic test data
4. Click **"Predict Now"**
5. See prediction result

---

## 🔧 TROUBLESHOOTING

### Problem: "ModuleNotFoundError: No module named 'django'"

**Solution:**
```bash
pip install -r requirements.txt
```

### Problem: "dataset.csv not found"

**Solution:**
1. Check `datasets/` folder exists
2. Verify CSV files are there:
   ```bash
   dir datasets
   ```
3. If missing, copy files manually

### Problem: "Port 8000 is already in use"

**Solution:**
```bash
python manage.py runserver 8001
# or any other port number
```

### Problem: "model.pkl not found"

**Solution:**
```bash
python ml_model/train_model.py
```

### Problem: Graphs not showing on performance page

**Solution:**
1. Ensure images folder exists:
   ```
   detector/static/images/
   ```
2. Train models again to generate graphs
3. Clear browser cache (Ctrl+Shift+Delete)
4. Restart Django server

### Problem: Feature count mismatch

**Should have 29 fields:**
- V1-V28 (28 fields)
- Amount (1 field)

---

## ✅ COMPLETE CHECKLIST

Before you're done, verify:

- [ ] Virtual environment created and activated
- [ ] All dependencies installed (`pip install -r requirements.txt`)
- [ ] Datasets in `datasets/` folder
- [ ] `verify_setup.py` shows all ✓
- [ ] Models trained (`python ml_model/train_model.py`)
- [ ] Graphs generated in `detector/static/images/`
- [ ] Database migrated (`python manage.py migrate`)
- [ ] Django server running (`python manage.py runserver`)
- [ ] Prediction page accessible at `/predict/`
- [ ] Can make predictions
- [ ] Performance page shows graphs
- [ ] All navigation links work

---

## 📊 EXPECTED RESULTS

After successful setup, you should see:

### Home Page
- Green animated gradient background
- 4 feature cards (Models, Real-time, Analytics, Secure)
- Navigation bar
- "Start Detection" button
- Model loaded indicator

### Predict Page
- 29 input fields (V1-V28 + Amount)
- Quick action buttons (Reset, Random)
- "Predict Now" button
- Model status indicator

### Result Page
- Large ✅/❌ indicator
- Confidence percentage
- Classification result
- Next action buttons

### Performance Page
- 4 performance graphs
- Model information
- Metrics table
- System explanation

---

## 🎓 YOUR FINAL YEAR PROJECT IS READY!

This system demonstrates:
✅ **Machine Learning**: 5 ensemble models with full training pipeline  
✅ **Web Development**: Django full-stack application  
✅ **UI/UX Design**: Modern responsive design with animations  
✅ **Data Science**: Preprocessing, balancing, and evaluation  
✅ **Software Engineering**: Clean code, error handling, documentation  

---

## ⏱️ TIME ESTIMATE

| Task | Time |
|------|------|
| Installation | 5-10 min |
| Model Training | 5-15 min |
| Django Setup | 1-2 min |
| Testing | 3-5 min |
| **TOTAL** | **15-35 min** |

---

## 📞 QUICK REFERENCE

```bash
# Activate environment
venv\Scripts\activate.bat           # Windows
source venv/bin/activate            # Mac/Linux

# Verify setup
python verify_setup.py

# Train models
python ml_model/train_model.py

# Run server
python manage.py runserver

# Stop server
Ctrl + C
```

---

## 🚀 YOU'RE READY!

Once server is running at `http://localhost:8000`, you have:
- ✅ Full fraud detection system
- ✅ Real-time predictions
- ✅ Performance analytics
- ✅ Beautiful modern UI
- ✅ Production-ready code

**Now go make some predictions!** 🎉

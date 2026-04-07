# QUICK START GUIDE

## 🚀 Get Running in 5 Minutes

### Step 1: Navigate to Project Directory
```bash
cd "FRAUDULENT CREDIT CARD TRANSACTIONS\fraud_detection_project"
```

### Step 2: Run Setup Script (Windows)
```bash
setup.bat
```

**For macOS/Linux:**
```bash
bash setup.sh
```

This will:
- ✅ Create Python virtual environment
- ✅ Install all dependencies
- ✅ Train machine learning models
- ✅ Generate performance graphs

### Step 3: Start the Server
```bash
run.bat
```

**For macOS/Linux:**
```bash
bash run.sh
```

### Step 4: Open in Browser
```
http://localhost:8000
```

---

## 📋 What Was Created

### Project Structure
```
fraud_detection_project/
├── fraud_detection/          # Django configuration
├── detector/                 # Main app (views, templates, static files)
├── ml_model/                 # Machine learning code
│   └── train_model.py        # Training script
├── datasets/                 # ✅ Your datasets go here
│   ├── credit_card_fraud_encoded.csv ✅ (Copied)
│   ├── dataset.csv           ✅ (Copied)
│   └── test.csv              ✅ (Copied)
├── requirements.txt          # Python dependencies
├── manage.py                 # Django management
└── README.md                 # Full documentation
```

### Key Files

**Django Files:**
- `fraud_detection/settings.py` - Configuration
- `fraud_detection/urls.py` - URL routing
- `detector/views.py` - Request handlers
- `detector/urls.py` - App routes

**Templates:**
- `home.html` - Landing page
- `predict.html` - Fraud detection form
- `result.html` - Prediction results
- `performance.html` - Model metrics

**Styling:**
- `css/styles.css` - Complete modern UI with:
  - Animated gradient background (green)
  - Glassmorphism effects
  - Responsive design
  - Smooth animations

**ML Model:**
- `train_model.py` - Trains 5 different models:
  1. Random Forest
  2. XGBoost
  3. Support Vector Machine (SVM)
  4. Voting Ensemble (Hard)
  5. Voting Ensemble (Soft)

---

## 🎯 Features Implemented

### ✅ Machine Learning
- Random Forest Classifier (200 trees)
- XGBoost Gradient Boosting
- Support Vector Machine (RBF kernel)
- Voting Ensembles (Hard & Soft voting)
- SMOTE for class imbalance
- RobustScaler for feature normalization

### ✅ Performance Metrics
- Accuracy comparison chart
- Precision, Recall, F1-Score comparison
- Confusion matrix visualization
- ROC curve (when available)

### ✅ Web Interface
- Modern animated gradient background
- Responsive design (mobile + desktop)
- Real-time fraud prediction
- Beautiful result display
- Comprehensive error handling

### ✅ Data Processing
- Automatic feature scaling
- Class imbalance handling
- Train/test splitting with stratification
- Robust missing value handling

---

## 📊 Model Training Process

The `train_model.py` script:

1. **Loads Dataset** from `datasets/` folder
2. **Preprocesses Data**:
   - Handles missing values
   - Scales features using RobustScaler
   - Balances classes with SMOTE
   - Splits 80/20 with stratification

3. **Trains 5 Models** simultaneously
4. **Evaluates** each model on test set
5. **Generates Graphs**:
   - `accuracy_comparison.png`
   - `metrics_comparison.png`
   - `confusion_matrix.png`
   - `roc_curve.png` (optional)

6. **Saves Models**:
   - `model.pkl` - Best model
   - `scaler.pkl` - Feature scaler
   - `ml_model/` - All individual models

---

## 🌐 Website Pages

### Home Page (`/`)
- Project overview
- Feature highlights (4 cards)
- Quick action buttons
- Model status indicator

### Prediction Page (`/predict/`)
- Input form for 29 features
- Quick action buttons (Reset, Random Values)
- Supports manual value entry
- Form validation

### Result Page (`/result/`)
- Large fraud/legitimate indicator
- Confidence percentage bar
- Model information
- Actionable recommendations
- Next action buttons

### Performance Page (`/performance/`)
- 4 performance graphs
- Model information cards
- Detailed metrics table
- System explanation

### Error Page
- User-friendly error messages
- Troubleshooting guide
- Technical details (if needed)
- Quick recovery links

---

## 🎨 UI/UX Highlights

### Modern Design
- **Gradient Background**: Animated green gradient that shifts smoothly
- **Glassmorphism**: Transparent white cards with backdrop blur
- **Color Scheme**: Professional greens, blues, and grays
- **Typography**: Clean, readable San-serif font

### Interactive Elements
- Smooth button hover animations
- Icon animations (pulse, rotate)
- Confidence bar fill animation
- Page transitions and fades

### Responsive Design
- ✅ Desktop (1200px+) - Full layout
- ✅ Tablet (768-1199px) - Adjusted spacing
- ✅ Mobile (<768px) - Stacked layout

---

## 🔧 Customization Options

### Change Theme Colors
Edit `detector/static/css/styles.css`:
```css
:root {
    --color-primary: #2ecc71;           /* Green */
    --gradient-light: #52c896;          /* Light green */
    --gradient-dark: #1a5f3f;           /* Dark green */
}
```

### Adjust Model Parameters
Edit `ml_model/train_model.py`:
```python
# Change number of trees
n_estimators=200  # Try 100, 300, 500

# Change tree depth
max_depth=20      # Try 15, 25, 30

# Change learning rate
learning_rate=0.1 # Try 0.05, 0.15
```

### Add More Features
Edit form in `detector/templates/predict.html` to add new input fields.

---

## ⚠️ Troubleshooting

### "Model not loaded" Error
```bash
python ml_model/train_model.py
```
Make sure datasets are in the `datasets/` folder.

### Port 8000 Already in Use
```bash
python manage.py runserver 8001
```
Or change the port number.

### Dataset Not Found
1. Check file is in `datasets/` folder
2. Verify filename: `dataset.csv`, `credit_card_fraud_encoded.csv`, or `creditcard.csv`
3. Check file has `is_fraud` or `Class` column

### Graphs Not Showing
1. Train models again: `python ml_model/train_model.py`
2. Clear browser cache
3. Restart Django server

---

## 📈 Expected Performance

After training on typical credit card fraud dataset:
- **Accuracy**: 95-99%
- **Precision**: 90-98% (low false positives)
- **Recall**: 75-90% (catches most fraud)
- **F1-Score**: 82-94%

*Performance depends on dataset size and quality*

---

## 🚢 Deployment Notes

For production:
1. Edit `fraud_detection/settings.py`:
   - Set `DEBUG = False`
   - Change `SECRET_KEY` to random string
   - Update `ALLOWED_HOSTS`

2. Use production server (Gunicorn, uWSGI)
3. Use PostgreSQL instead of SQLite
4. Enable HTTPS/SSL
5. Set up environment variables

---

## 📝 File Checklist

Essential Files Created:
- ✅ Django project config
- ✅ ML training script with 5 models
- ✅ Django views with prediction logic
- ✅ Complete HTML templates
- ✅ Modern CSS with animations
- ✅ Dataset handling and preprocessing
- ✅ Error handling and validation
- ✅ README with full documentation
- ✅ Setup scripts (Windows, macOS/Linux)
- ✅ Server startup scripts

---

## 🤝 Need Help?

1. **Check the error page** - Shows helpful messages
2. **Read README.md** - Comprehensive documentation
3. **Review troubleshooting** section above
4. **Check logs** - Django logs show errors
5. **Verify datasets** - Run `python prepare_data.py`

---

## 🎓 For Your Final Year Project

This system is ready for:
- ✅ Project submission
- ✅ Final presentation
- ✅ Live demonstration
- ✅ Academic evaluation
- ✅ Professional portfolio

All code is:
- ✅ Well-commented
- ✅ Properly structured
- ✅ Following best practices
- ✅ Production-quality standards
- ✅ Fully documented

---

## 📞 Key Commands Summary

| Task | Command |
|------|---------|
| Setup | `setup.bat` (or `bash setup.sh`) |
| Start Server | `run.bat` (or `bash run.sh`) |
| Train Models | `python ml_model/train_model.py` |
| Check Data | `python prepare_data.py` |
| Makemigrations | `python manage.py makemigrations` |
| Migrate | `python manage.py migrate` |

---

**You're all set!** 🎉

Your fraud detection system is ready to use. Open http://localhost:8000 and start making predictions!

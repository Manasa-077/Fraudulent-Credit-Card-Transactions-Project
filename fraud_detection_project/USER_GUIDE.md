# Getting Started - Step-by-Step Guide

## Prerequisites
- Python 3.8+ installed
- All dependencies from `requirements.txt` installed

## Step 1: Start the Application

Open a terminal/command prompt and run:

```bash
cd fraud_detection_project
python manage.py runserver
```

You should see:
```
Performing system checks...
[OK] Loaded feature names: 7 features
[OK] Model loaded successfully
Starting development server at http://127.0.0.1:8000/
```

## Step 2: Access the Web Interface

Open your browser and go to:
```
http://localhost:8000
```

You should see the home page with login option.

## Step 3: Create Your Account (First Time Only)

1. Click "Register" link
2. Enter:
   - **Username**: (choose any username)
   - **Password**: (choose any password)
   - Confirm password
3. Click "Create Account"
4. You'll be redirected to login page

## Step 4: Login

1. Enter your username and password
2. Click "Login"
3. You should see the home dashboard

## Step 5: Test Single Transaction Prediction

1. Click "Check Transaction" or navigate to `/predict/`
2. Fill in test data:
   ```
   Amount: 100.50
   ZIP Code: 12345
   Latitude: 40.5
   Longitude: -74.0
   City Population: 50000
   Merchant Latitude: 40.7
   Merchant Longitude: -73.9
   ```
3. Click "Check Transaction"
4. View the result page showing:
   - Fraud/Legitimate classification
   - Confidence percentage
   - Which algorithm detected it

## Step 6: Test Batch Upload

### Option A: Using Sample Data
1. A sample file exists at: `datasets/sample_test.csv`
2. Go to prediction page
3. Click "Upload CSV"
4. Select `datasets/sample_test.csv`
5. Click "Upload"
6. View batch results page with all predictions

### Option B: Create Your Own CSV
1. Create a CSV file with these columns:
   ```
   amt,zip,lat,long,city_pop,merch_lat,merch_long
   100.50,12345,40.5,-74.0,50000,40.7,-73.9
   25.00,54321,39.0,-75.0,100000,39.2,-74.9
   150.75,11111,41.0,-73.5,75000,41.1,-73.4
   500.00,22222,38.5,-76.5,200000,38.6,-76.4
   10.99,33333,37.0,-77.0,30000,37.1,-76.9
   ```
2. Save as `my_transactions.csv`
3. Upload file on prediction page
4. View results

## Step 7: Check Performance Metrics

1. Click "View Performance" or navigate to `/performance/`
2. See dashboard with:
   - Individual algorithm accuracies
   - Total predictions made
   - False positive/negative rates
   - Recommended model
   - Login history

## Step 8: View Admin Panel (Optional)

1. Click "Admin Panel" in navigation
2. Access features:
   - User management
   - Login history
   - Performance metrics
   - Model recommendations

## Understanding the Results

### Prediction Result Page
```
Result: FRAUDULENT ❌  or  LEGITIMATE ✅
Confidence: 94.92%
Model: Voting Ensemble
```

- **Confidence**: How sure the model is (higher = more confident)
- **Model**: Which algorithm made the prediction

### Batch Results Page
```
Total Transactions: 5
Fraudulent: 2 (40.0%)
Legitimate: 3 (60.0%)

Individual Results:
Row 1: LEGITIMATE ✅ (94.92%)
Row 2: FRAUDULENT ❌ (87.34%)
...
```

## Feature Explanation

The model uses 7 features about each transaction:

| Feature | Example | Meaning |
|---------|---------|---------|
| **amt** | 100.50 | Transaction amount in dollars |
| **zip** | 12345 | Cardholder's ZIP code |
| **lat** | 40.5 | Cardholder's latitude |
| **long** | -74.0 | Cardholder's longitude |
| **city_pop** | 50000 | Population of cardholder's city |
| **merch_lat** | 40.7 | Merchant's latitude |
| **merch_long** | -73.9 | Merchant's longitude |

## Troubleshooting

### Problem: "Model not loaded"
- Make sure server is running
- Check that `ml_model/model.pkl` exists
- Restart the server

### Problem: "Invalid input" error
- Make sure all fields are filled
- Make sure values are numeric (not text)
- For coordinates, use format: 40.5, -74.0

### Problem: "CSV must contain..." error
- Check CSV has exact column names: `amt, zip, lat, long, city_pop, merch_lat, merch_long`
- Make sure it's saved as CSV (not Excel)
- Check there are no extra spaces in column names

### Problem: Page not found (404)
- Make sure you're logged in
- Check URL is correct (use port 8000, not other ports)
- Try going to http://localhost:8000/

### Problem: Login not working
- Make sure you created an account first (Register)
- Check username and password are correct
- Clear browser cache and try again

## Model Accuracy

The fraud detection model achieves:
- **94.72% accuracy** overall
- Detects **~95% of actual fraudulent transactions**
- Has **~5% false alarm rate**

This means:
- Out of 100 real frauds, it catches ~95
- Out of 100 legitimate transactions, ~5 are flagged as fraud

## Performance Tips

1. **For accurate predictions**: Provide all 7 features
2. **For batch processing**: Use CSV format from sample file
3. **For best results**: Keep data realistic (real coordinates, amounts, etc.)

## Important Files

- `manage.py` - Django management script
- `detector/views.py` - Prediction logic
- `detector/templates/predict.html` - Prediction form
- `ml_model/model.pkl` - Trained model
- `ml_model/scaler.pkl` - Feature scaler
- `datasets/sample_test.csv` - Sample test data

## Keyboard Shortcuts

| Action | Shortcut |
|--------|----------|
| Stop server | Ctrl+C |
| Pause/resume | Ctrl+Z |
| Exit | Ctrl+D |

---

**You're all set!** The fraud detection system is ready to use. Start with Step 1 above.

For more technical details, see `SYSTEM_FIX_SUMMARY.md`.

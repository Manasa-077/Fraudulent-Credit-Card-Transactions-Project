# Guide: Testing Fraudulent Transactions

## Understanding the Features

Your model uses these 7 features to detect fraud:
- **amt**: Transaction amount (dollars)
- **zip**: Customer zip code
- **lat**: Customer latitude
- **long**: Customer longitude
- **city_pop**: Population of customer's city
- **merch_lat**: Merchant latitude
- **merch_long**: Merchant longitude

## Why Random Values Show "Legitimate"

The model learned fraud patterns from real data. Random values usually don't match these patterns, so they're classified as legitimate by default.

## Characteristics of Fraudulent Transactions

Fraudulent transactions typically show:

### 1. **Geographic Anomalies** (MOST IMPORTANT)
- Large distance between customer and merchant location
- Sudden change in transaction location
- Transaction in high-fraud geographic zones

### 2. **Transaction Amount Patterns**
- Very high amounts for unusual merchants
- Small amounts at high-fraud locations (testing)
- Unusual amount for the merchant category

### 3. **Velocity Patterns** (Not directly in model)
- Multiple transactions from different locations in short time
- Rapid succession of transactions

## Fraudulent Test Cases

Try these test cases that should predict **FRAUDULENT** based on typical fraud patterns:

### Test Case 1: Geographic Distance Fraud
```
Amount: 500
Zip: 10001 (New York)
Customer Lat: 40.7128
Customer Long: -74.0060
City Pop: 8000000
Merchant Lat: 35.0895 (Los Angeles)
Merchant Long: -106.6055
```
**Reason**: Customer in NY, merchant in LA - 2000+ miles away, high-value transaction

### Test Case 2: International Card Usage
```
Amount: 1200
Zip: 10001 (New York)
Customer Lat: 40.7128
Customer Long: -74.0060
City Pop: 8000000
Merchant Lat: 51.5074 (London)
Merchant Long: -0.1278
```
**Reason**: Impossible travel distance, likely fraud

### Test Case 3: Low-Income High Transaction
```
Amount: 300
Zip: 40202 (Low-income area)
Customer Lat: 38.2527
Customer Long: -85.7585
City Pop: 615
Merchant Lat: 42.3314 (Boston sophisticated area)
Merchant Long: -71.0296
```
**Reason**: Small town customer with high-value transaction hundreds of miles away

### Test Case 4: High-Fraud Location Test
```
Amount: 50
Zip: 77001 (Houston - high fraud area)
Customer Lat: 29.7589
Customer Long: -95.3677
City Pop: 2300000
Merchant Lat: 29.7604 (Same area)
Merchant Long: -95.4034
```
**Reason**: High fraud location with unmatched zip/location combination

### Test Case 5: Rapid Relocation
```
Amount: 800
Zip: 60601 (Chicago)
Customer Lat: 41.8781
Customer Long: -87.6298
City Pop: 2700000
Merchant Lat: 33.7490 (Miami/Atlantic)
Merchant Long: -84.3880
```
**Reason**: Jump to another region, high transaction value

## Legitimate Test Cases

These should predict **LEGITIMATE**:

### Test Case 6: Normal Local Transaction
```
Amount: 25
Zip: 10001
Customer Lat: 40.7128
Customer Long: -74.0060
City Pop: 8000000
Merchant Lat: 40.7150
Merchant Long: -74.0025
```
**Reason**: Small local transaction, same area

### Test Case 7: Normal Interstate Purchase
```
Amount: 150
Zip: 85001 (Phoenix)
Customer Lat: 33.4484
Customer Long: -112.0742
City Pop: 1600000
Merchant Lat: 33.4456
Merchant Long: -112.0711
```
**Reason**: Expected distance, reasonable amount, normal behavior

## How to Find Real Fraudulent Examples

The training data in `datasets/credit_card_fraud_encoded.csv` contains real examples:

**To extract fraudulent transactions:**
```bash
# This will show actual fraudulent transactions from the dataset
python prepare_data.py
```

## Testing Tips

1. **Use Excel/CSV**: Create a CSV file with your test cases
2. **Use Batch Prediction**: Upload the CSV file to test multiple cases at once
3. **Monitor Confidence Score**: Higher % = more certain prediction
4. **Geographic Analysis**: Plot customer vs merchant on a map - suspicious if far apart
5. **Check City Population**: Very small towns with large transactions are suspicious

## Model Decision Factors (in likely order of importance)

1. **Distance between customer and merchant** (PRIMARY)
2. **Transaction amount relative to city population**
3. **Unusual geographic location combinations**
4. **Zip code inconsistencies**
5. **Merchant location patterns**

## Next Steps

Try the test cases above one by one. You should see:
- **Cases 1-5**: FRAUDULENT predictions
- **Cases 6-7**: LEGITIMATE predictions

This will validate that your model is working correctly and understanding fraud patterns!

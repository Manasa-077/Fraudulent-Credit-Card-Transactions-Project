import pandas as pd

print("=" * 120)
print("FRAUDULENT CREDIT CARD TRANSACTIONS ANALYSIS")
print("=" * 120)

# Read the CSV file
df = pd.read_csv('datasets/dataset.csv')

# Count total fraudulent transactions
total_fraud = (df['is_fraud'] == 1).sum()
total_transactions = len(df)

print(f"\nDataset Summary:")
print(f"  Total transactions: {total_transactions:,}")
print(f"  Fraudulent transactions: {total_fraud}")
print(f"  Fraud percentage: {(total_fraud/total_transactions)*100:.2f}%")

# Filter for fraudulent transactions
fraud_df = df[df['is_fraud'] == 1]

# Select first 10 fraudulent examples
fraud_sample = fraud_df.head(10)

# Select specific columns
columns_to_show = ['amt', 'zip', 'lat', 'long', 'city_pop', 'merch_lat', 'merch_long']
result = fraud_sample[columns_to_show]

# Display in clear table format
print(f"\nFirst 10 Fraudulent Transactions (for testing):")
print("=" * 120)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
pd.set_option('display.max_colwidth', None)
pd.set_option('display.float_format', lambda x: f'{x:.2f}' if abs(x) >= 1 else f'{x:.4f}')
print(result.to_string())
print("=" * 120)
print(f"\nTotal fraudulent examples shown: {len(result)}")
print(f"Total fraudulent transactions available: {len(fraud_df)}")
print("\nThese examples can be used for testing the fraud detection model.")

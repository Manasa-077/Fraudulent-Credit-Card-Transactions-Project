import pandas as pd

# Read the CSV file
df = pd.read_csv('datasets/credit_card_fraud_encoded.csv')

# Count total fraudulent transactions
total_fraud = (df['is_fraud'] == 1).sum()
print(f'Total fraudulent transactions in dataset: {total_fraud}')

# Filter for fraudulent transactions
fraud_df = df[df['is_fraud'] == 1]

# Select first 10 fraudulent examples
fraud_sample = fraud_df.head(10)

# Select specific columns
columns_to_show = ['amt', 'zip', 'lat', 'long', 'city_pop', 'merch_lat', 'merch_long']
result = fraud_sample[columns_to_show]

# Display in clear table format
print('\nFirst 10 Fraudulent Transactions:')
print('=' * 110)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
pd.set_option('display.max_colwidth', None)
print(result.to_string())
print('=' * 110)
print(f'\nTotal fraudulent examples shown: {len(result)}')

import pandas as pd

# Read the other CSV file
df = pd.read_csv('datasets/dataset.csv')

print('Dataset Info:')
print(f'Total rows: {len(df)}')
print(f'Columns: {df.columns.tolist()}')

print('\nis_fraud column analysis:')
print(f'Data type: {df["is_fraud"].dtype}')
print(f'Unique values: {sorted(df["is_fraud"].unique())}')
print(f'Value counts:\n{df["is_fraud"].value_counts()}')

# Count fraudulent transactions
fraud_count = (df['is_fraud'] == 1).sum()
print(f'\nTotal fraudulent transactions: {fraud_count}')

if fraud_count > 0:
    # Filter for fraudulent transactions
    fraud_df = df[df['is_fraud'] == 1]
    print(f'\nFraudulent transactions found: {len(fraud_df)}')
    
    # Select first 10 fraudulent examples
    fraud_sample = fraud_df.head(10)
    
    # Select specific columns
    columns_to_show = ['amt', 'zip', 'lat', 'long', 'city_pop', 'merch_lat', 'merch_long']
    result = fraud_sample[columns_to_show]
    
    # Display in clear table format
    print(f'\nFirst 10 Fraudulent Transactions:')
    print('=' * 110)
    pd.set_option('display.max_columns', None)
    pd.set_option('display.width', None)
    pd.set_option('display.max_colwidth', None)
    print(result.to_string())
    print('=' * 110)
